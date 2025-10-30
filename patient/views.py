from django.shortcuts import render
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import BloodStock,PatientBloodRequest
from .forms import PatientBloodRequestForm,PatientDonorRequestForm,PatientReviewForm,PatientEditUserProfileForm
from account.models import UserAccount
from django.contrib import messages
from datetime import timedelta
from account.models import UserAccount
from django.utils import timezone
from django.contrib.auth.decorators import user_passes_test
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from django.views.generic import DetailView, UpdateView
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.decorators import method_decorator 
# Create your views here.
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Sum
from django.urls import reverse_lazy
from django.views.generic import DetailView, UpdateView
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.mixins import LoginRequiredMixin
# from django.contrib.auth.forms import PasswordChangeForm






@login_required
def request_blood(request):
    if request.method == 'POST':
        form = PatientBloodRequestForm(request.POST)
        if form.is_valid():
            blood_request = form.save(commit=False)
            blood_request.patient = request.user.account  # Associate with the logged-in patient
            blood_request.blood_group = request.user.account.blood_group  # Set blood group from patient profile

            # Check blood stock availability
            try:
                stock = BloodStock.objects.get(blood_group=blood_request.blood_group)
                if stock.units >= blood_request.units:
                    # Process the request as pending
                    blood_request.status = 'Pending'
                    blood_request.save()
                    messages.success(request, "Blood request submitted successfully and is now pending approval.")
                else:
                    messages.error(request, "Not enough units available in stock for your request.")
            except BloodStock.DoesNotExist:
                messages.error(request, "The requested blood group is not available in stock.")
                return redirect('request_blood')

            return redirect('patient_dashboard')
    else:
        form = PatientBloodRequestForm()
    
    return render(request, 'patient/request_blood.html', {'form': form})

COMPATIBLE_BLOOD = {
    'A+': ['A+', 'A-', 'O+', 'O-'],
    'A-': ['A-', 'O-'],
    'B+': ['B+', 'B-', 'O+', 'O-'],
    'B-': ['B-', 'O-'],
    'AB+': ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'],
    'AB-': ['A-', 'B-', 'AB-', 'O-'],
    'O+': ['O+', 'O-'],
    'O-': ['O-'],
}
@login_required
def request_from_patient(request):
    patient = request.user.account
    patient_blood_group = patient.blood_group

    # Check patient's current stock
    stock = BloodStock.objects.filter(blood_group=patient_blood_group).first()
    patient_units = stock.units if stock else 0
    can_request = True  # default

    # You can remove the block that blocks request due to stock
    # if you want patient to request anytime
    # can_request = patient_units < 250  # if you want limit, else True

    # Fetch compatible donors
    compatible_groups = COMPATIBLE_BLOOD.get(patient_blood_group, [])
    available_donors = UserAccount.objects.filter(
        user_type='Donor',
        blood_group__in=compatible_groups
    )

    if request.method == 'POST':
        units = int(request.POST.get('units'))
        donor_id = int(request.POST.get('donor_id'))
        donor = UserAccount.objects.get(id=donor_id)

        # Save request
        PatientBloodRequest.objects.create(
            patient=patient,
            donor=donor,
            blood_group=donor.blood_group,  # requested blood group
            units=units,
            status='Pending',
            original_stock_units=patient_units
        )
        messages.success(request, f"Request sent to {donor.user.username} for {units} unit(s).")
        return redirect('request_from_donor')

    return render(request, 'patient/request_from_donor.html', {
        'can_request': can_request,
        'available_donors': available_donors,
        'patient_units': patient_units,
    })
# @login_required
# def patient_requests(request):
#     donor_account = request.user.account

#     # Fetch all pending patient requests for this donor
#     requests = PatientBloodRequest.objects.filter(donor=donor_account, status='Pending')

#     return render(request, 'donor/patient_requests_to_donor.html', {'requests': requests})

# @login_required
# def handle_request(request, request_id, action):
#     blood_request = PatientBloodRequest.objects.get(id=request_id, donor=request.user.account)

#     if action == 'accept':
#         blood_request.status = 'Approved'
#         blood_request.save()
#         # Update stock
#         stock = BloodStock.objects.get(blood_group=blood_request.blood_group)
#         stock.units -= blood_request.units
#         stock.save()
#         messages.success(request, f"You have approved the request from {blood_request.patient.user.username}.")
#     elif action == 'reject':
#         blood_request.status = 'Rejected'
#         blood_request.save()
#         messages.error(request, f"You have rejected the request from {blood_request.patient.user.username}.")

#     return redirect('donor_requests')

def patient_dashboard(request):
    # Get the UserAccount instance for the logged-in user
    try:
        user_account = request.user.account  # Access the related UserAccount instance
    except AttributeError:
        # Handle the case where the user does not have a UserAccount
        messages.error(request, "User account not found.")
        return redirect('homepage') 
    # Filter blood requests for the patient
    blood_requests = PatientBloodRequest.objects.filter(patient=user_account)
    
    context = {
        'blood_requests': blood_requests,
       
        'user': request.user,  # Include user details for personalized greetings
    }
    return render(request, 'patient/patient_dashboard.html', context)

def Blood_Stock(request):
    blood_stocks = BloodStock.objects.all()
     # Calculate total blood units
    total_units = sum(stock.units for stock in blood_stocks)


    
    context = {
    'blood_stocks': blood_stocks,
    'total_units': total_units,
     }
    return render(request, 'patient/blood_stock.html', context)


def Blood_Stock_Admin(request):
    blood_stocks = BloodStock.objects.all()
     # Calculate total blood units
    total_units = sum(stock.units for stock in blood_stocks)


    
    context = {
    'blood_stocks': blood_stocks,
    'total_units': total_units,
     }
    return render(request, 'admin/blood_stock.html', context)

# @staff_member_required
# def approve_request(request, request_id):
#     blood_request = get_object_or_404(PatientBloodRequest, id=request_id)
    
#     if blood_request.status != 'Pending':
#         messages.warning(request, "This request has already been processed.")
#     elif blood_request.approve_request():
#         messages.success(request, f"Request approved and stock updated for {blood_request.blood_group}.")
#     else:
#         messages.error(request, f"Insufficient stock for {blood_request.blood_group}.")
    
#     return redirect('admin_dashboard')


# @staff_member_required
# def approve_request(request,request_id):
#     blood_request = get_object_or_404(PatientBloodRequest, id=request_id)
#     if blood_request.status == 'Pending':
#         # Fetch the stock for the requested blood group
#         stock = BloodStock.objects.get(blood_group=blood_request.blood_group)
        
#         # Deduct the requested units from the stock
#         if stock.units >= blood_request.units:
#             stock.units -= blood_request.units
#             stock.save()
#             blood_request.status = 'Approved'
#             blood_request.save()
#         else:
#             messages.error(request, 'Not enough stock available to approve the request.')
#     return redirect('approve_reject_history')

@staff_member_required
def approve_request(request, request_id):
    blood_request = get_object_or_404(PatientBloodRequest, id=request_id)

    if blood_request.status != 'Pending':
        messages.warning(request, "This request has already been processed.")
        return redirect('request_history')

    # Reduce the stock for the requested blood group
    try:
        stock = BloodStock.objects.get(blood_group=blood_request.blood_group)
    except BloodStock.DoesNotExist:
        messages.error(request, "No stock record found for this blood group.")
        return redirect('request_history')

    # Deduct units from stock
    if stock.units >= blood_request.units:
        stock.units -= blood_request.units
        stock.save()
        blood_request.status = 'Approved'
        blood_request.save()

        messages.success(request, f"Request for {blood_request.blood_group} has been approved.")
    else:
        messages.error(request, "Not enough stock available to approve the request.")

    return redirect('request_history')

@staff_member_required
def reject_request(request, request_id):
    """
    Reject a blood request without updating stock.
    """
    blood_request = get_object_or_404(PatientBloodRequest, id=request_id)
    
    if blood_request.status != 'Pending':
        messages.warning(request, "This request has already been processed.")
        return redirect('admin_dashboard')  # Replace with your admin dashboard view

    blood_request.reject_request()
    messages.success(request, f"Request rejected for {blood_request.blood_group}.")
    
    return redirect('admin_dashboard')

# @staff_member_required
# def revert_request_to_pending(request, request_id):
#     blood_request = get_object_or_404(PatientBloodRequest, id=request_id)

#     if blood_request.status != 'Approved':
#         messages.warning(request, "Only approved requests can be reverted.")
#     else:
#         blood_request.revert_to_pending()
#         messages.success(request, f"Request reverted for {blood_request.blood_group}. Stock restored.")
    
#     return redirect('admin_dashboard')

# @staff_member_required
# def revert_request_to_pending(request_id):
#     blood_request = get_object_or_404(PatientBloodRequest, id=request_id)
#     if blood_request.status == 'Approved':
#         # Fetch the stock for the requested blood group
#         stock = BloodStock.objects.get(blood_group=blood_request.blood_group)
        
#         # Add back the previously deducted units to the stock
#         stock.units += blood_request.units
#         stock.save()
#         blood_request.status = 'Pending'
#         blood_request.save()
#     return redirect('approve_reject_history')


@staff_member_required
def revert_request_to_pending(request, request_id):
    blood_request = get_object_or_404(PatientBloodRequest, id=request_id)

    if blood_request.status != 'Approved':
        messages.warning(request, "Only approved requests can be reverted.")
        return redirect('request_history')

    try:
        # Fetch stock for the requested blood group
        stock = BloodStock.objects.get(blood_group=blood_request.blood_group)
    except BloodStock.DoesNotExist:
        messages.error(request, "No stock record found for this blood group.")
        return redirect('request_history')

    # Add back the previously deducted units
    stock.units += blood_request.units
    stock.save()

    # Update the request status
    blood_request.status = 'Pending'
    blood_request.save()

    messages.success(request, f"Request reverted for {blood_request.blood_group}. Stock updated.")
    return redirect('request_history')

# @staff_member_required
# def approve_reject_history(request):
#     """
#     Admin dashboard to view and manage blood requests.
#     """
#     pending_requests = PatientBloodRequest.objects.filter(status='Pending').order_by('-request_date')
#     processed_requests = PatientBloodRequest.objects.exclude(status='Pending').order_by('-request_date')
   
#     # blood_stocks = {stock.blood_group: stock.units for stock in BloodStock.objects.all()}
#      # Fetch BloodStock
#     blood_stocks = {stock.blood_group: stock.units for stock in BloodStock.objects.all()}

#     # Add current stock units for each pending request
#     for blood_request in pending_requests:
#         blood_request.current_stock_units = blood_stocks.get(blood_request.blood_group, 0)


#     context = {
#         'pending_requests': pending_requests,
#         'processed_requests': processed_requests,
       
        
#     }
#     return render(request, 'admin/patient_history_request.html', context)


# @staff_member_required
# def approve_reject_history(request):
#     """
#     Admin dashboard to view and manage blood requests.
#     """
#     pending_requests = PatientBloodRequest.objects.filter(status='Pending').order_by('-request_date')
#     processed_requests = PatientBloodRequest.objects.exclude(status='Pending').order_by('-request_date')
   
#     # Fetch BloodStock
#     blood_stocks = BloodStock.objects.all()

#     # Calculate total units
#     total_units = sum(stock.units for stock in blood_stocks)

#     # Add current stock units for each pending request
#     blood_stock_dict = {stock.blood_group: stock.units for stock in blood_stocks}
#     for blood_request in pending_requests:
#         blood_request.current_stock_units = blood_stock_dict.get(blood_request.blood_group, 0)

#     context = {
#         'pending_requests': pending_requests,
#         'processed_requests': processed_requests,
#         'blood_stocks': blood_stocks,  # Pass blood stocks
#         'total_units': total_units,    # Pass total units
#     }
#     return render(request, 'admin/patient_history_request.html', context)
@staff_member_required
def approve_reject_history(request):
    """
    Admin dashboard to view and manage blood requests.
    """
    # Get all pending requests
    pending_requests = PatientBloodRequest.objects.filter(status='Pending').order_by('-request_date')

    # Get all processed requests (those that are not pending)
    processed_requests = PatientBloodRequest.objects.exclude(status='Pending').order_by('-request_date')

    # Fetch BloodStock
    blood_stocks = BloodStock.objects.all()

    # Calculate total units
    total_units = sum(stock.units for stock in blood_stocks)

    # Add current stock units for each pending request
    blood_stock_dict = {stock.blood_group: stock.units for stock in blood_stocks}
    for blood_request in pending_requests:
        blood_request.current_stock_units = blood_stock_dict.get(blood_request.blood_group, 0)

    context = {
        'pending_requests': pending_requests,
        'processed_requests': processed_requests,
        'blood_stocks': blood_stocks,  # Pass blood stocks
        'total_units': total_units,    # Pass total units
    }
    return render(request, 'admin/patient_history_request.html', context)


@login_required
def review_submit(request):
    if request.method == 'POST':
        form = PatientReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.patient = request.user.account  # Associate with the logged-in donor
            review.save()
            messages.success(request, 'Your review has been submitted successfully.')
            return redirect('patient_dashboard')  
        else:
            messages.error(request, 'There was an error in your submission. Please correct the form and try again.')
    else:
        form = PatientReviewForm()
    return render(request, 'patient/submit_review.html', {'form': form})


class PatientProfileView(DetailView):
    model=UserAccount
    template_name='patient/view_profile.html'
    context_object_name = 'user_account'

    def get_object(self):
        return self.request.user.account  # Get the current logged-in user's account
    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        context['hide_sidebar'] = True  # Pass the condition here
        return context

class PatientEditUserProfileView(LoginRequiredMixin, UpdateView):
    model = UserAccount  # The model to update (UserAccount)
    form_class =PatientEditUserProfileForm 
    template_name = 'patient/profile_edit.html'  # The template for the form
    success_url = reverse_lazy('Patient_profile')  # Redirect after successful update

    def get_object(self, queryset=None):
        """
        Retrieves the current user's account (UserAccount).
        """
        user_account = self.request.user.account
        print(f"Fetching UserAccount for user: {self.request.user.username}")
        return user_account
    def get_form_kwargs(self):
        """
        Pass additional arguments to the form to set initial values.
        """
        kwargs = super().get_form_kwargs()
        # Fetch the UserAccount to pass as initial data
        user_account = self.get_object()
        kwargs['initial'] = {
            'username': self.request.user.username,  # Add username from User model
            'first_name': self.request.user.first_name,  # Add first_name from User model
            'last_name': self.request.user.last_name,  # Add last_name from User model
            'email': self.request.user.email,  # Add email from User model
            'age': user_account.age,
            'address': user_account.address,
            'profile_image': user_account.profile_image,
            'user_type': user_account.user_type,
        }
        return kwargs
    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        context['hide_sidebar'] = True  # Pass the condition here
        return context
    def form_valid(self, form):
        """
        Handles saving the form and updating the related User model.
        """
        # Save the User model fields (username, email, etc.)
        user = form.save(commit=False)
        user.first_name = form.cleaned_data['first_name']
        user.last_name = form.cleaned_data['last_name']
        user.email = form.cleaned_data['email']
        user.save()

        # Save the UserAccount model fields (birth_date, address, etc.)
        account = self.request.user.account
        account.user_type = form.cleaned_data['user_type']
        account.age = form.cleaned_data['age']
        account.address = form.cleaned_data['address']
        account.profile_image = form.cleaned_data['profile_image']
        account.save()

        # Add success message
        messages.success(self.request, "Your profile has been successfully updated.")

        return super().form_valid(form) 
    def form_invalid(self, form):
        """
        Handles the case when the form is invalid.
        """
        # Add error message
        messages.error(self.request, "There was an error updating your profile. Please try again.")
        return super().form_invalid(form)   
    

@method_decorator(login_required,name='dispatch')
class PatientEditPasswordView(PasswordChangeView):
    template_name='patient/pass_edit.html'
   
    # def get_success_url(self):
    #     return reverse_lazy('Patient_profile')
    def get_success_url(self):
     if self.request.user.account.user_type == 'Donor':
        return reverse_lazy('donor_dashboard')
     elif self.request.user.account.user_type == 'Patient':
        return reverse_lazy('patient_dashboard')
     else:
        return reverse_lazy('Patient_profile')
    def get_object(self):
        return self.request.user
    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        context['hide_sidebar'] = True  # Pass the condition here
        return context 
    def form_valid(self, form):
        messages.success(self.request, "Password Change Successful")
        return super().form_valid(form)