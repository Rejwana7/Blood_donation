from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import BloodDonation,BloodStock,BloodRequest
from .forms import BloodDonationForm,BloodStockRequestForm,BloodRequestForm,EditUserProfileForm,DonorReviewForm
from account.models import UserAccount
from django.contrib import messages
from datetime import timedelta
from account.models import UserAccount
from patient.models import PatientBloodRequest
from django.utils import timezone
from django.contrib.auth.decorators import user_passes_test
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from django.views.generic import DetailView, UpdateView
from django.contrib.auth.views import PasswordChangeView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import PasswordChangeForm
from django.utils.decorators import method_decorator 
from django.http import JsonResponse
# Create your views here.

# @login_required
# def blood_donation(request):
#     # Fetch the donor's account (UserAccount) related to the logged-in user
#     donor_account = UserAccount.objects.get(user=request.user)

#     # Check if the donor has already donated and if they can donate again
#     try:
#         last_donation = BloodDonation.objects.filter(donor=donor_account).latest('donation_date')
#         if last_donation.donation_date + timedelta(days=90) > timezone.now().date():
#             messages.warning(request, "You must wait at least 3 months before donating again.")
#             return redirect('donor_dashboard')  # Redirect to homepage if they can't donate yet
#     except BloodDonation.DoesNotExist:
#         # If no donation record exists for the user, they are eligible to donate
#         pass

#     if request.method == 'POST':
#         form = BloodDonationForm(request.POST)
#         if form.is_valid():
#             # Save the new donation entry
#             blood_donation = form.save(commit=False)
#             blood_donation.donor = donor_account  # Ensure donor is set
#             blood_donation.blood_group = donor_account.blood_group
#             blood_donation.status = 'Pending'  # Default status for new donation
#             blood_donation.save()

            


#             messages.warning(request, "Your blood donation request has been submitted and is pending approval.")
#             return redirect('donor_dashboard')  # Redirect to homepage after successful form submission
#         else:
#             # If form is not valid, display the error messages
#             messages.error(request, "There was an error with your submission. Please try again.")
#     else:
#         form = BloodDonationForm(initial={'name': donor_account.user.username, 'address': donor_account.address,'blood_group': donor_account.blood_group})

#     return render(request, 'donor/blood_donation_form.html', {'form': form})



@login_required
def blood_donation(request):
    # Fetch the donor's account (UserAccount) related to the logged-in user
    donor_account = UserAccount.objects.get(user=request.user)

    # Check if the donor has any approved donations and if they can donate again
    try:
        last_donation = BloodDonation.objects.filter(donor=donor_account).latest('donation_date')
        if last_donation.status == 'Approved' and last_donation.donation_date + timedelta(days=90) > timezone.now().date():
            messages.warning(request, "You must wait at least 3 months after your last approved donation before donating again.")
            return redirect('donor_dashboard')  # Redirect to the dashboard if they can't donate yet
    except BloodDonation.DoesNotExist:
        pass  # No donation record, so the donor is eligible to donate

    if request.method == 'POST':
        form = BloodDonationForm(request.POST)
        if form.is_valid():
            # Save the new donation entry
            blood_donation = form.save(commit=False)
            blood_donation.donor = donor_account  # Ensure donor is set
            blood_donation.blood_group = donor_account.blood_group
            blood_donation.status = 'Pending'  # Default status for new donation
            blood_donation.save()

            messages.success(request, "Your blood donation request has been submitted and is pending approval.")
            return redirect('donor_dashboard')  # Redirect to homepage after successful form submission
        else:
            messages.error(request, "There was an error with your submission. Please try again.")
    else:
        form = BloodDonationForm(initial={'name': donor_account.user.username, 'address': donor_account.address, 'blood_group': donor_account.blood_group})

    return render(request, 'donor/blood_donation_form.html', {'form': form})

# @login_required
# def donor_dashboard(request):
#     # Fetch any necessary data (e.g., recent donations, pending requests)
#     donations = BloodDonation.objects.filter(donor=request.user.account) 
#      # Adjust the query based on your model setup
#     blood_requests = BloodRequest.objects.filter(donor=request.user.account)
#     context = {
#         'donations': donations,
#         'blood_requests': blood_requests,
#     }
#     return render(request, 'donor/donor_dashboard_3.html', context)



# @login_required
# def donor_dashboard(request):
#     # Get donors who are eligible to donate
#     eligible_donors = UserAccount.objects.filter(is_available=True, user_type='Donor')
#     donors = [donor for donor in eligible_donors if donor.can_donate()]
    
#     # Fetch the logged-in user's donation and blood request history
#     donations = BloodDonation.objects.filter(donor=request.user.account)
#     blood_requests = BloodRequest.objects.filter(donor=request.user.account)
   
#     # Fetch the logged-in user's blood group
#     blood_group = request.user.account.blood_group
#     # Context for rendering the dashboard
#     context = {
#         'donors': donors,
#         'donations': donations,
#         'blood_requests': blood_requests,
#         'blood_group': blood_group,
#     }
    
#     return render(request, 'donor/donor_dashboard_4.html', context)

# @login_required
# def donor_dashboard(request):
#     # # Fetch all donors regardless of availability
#     # donors = UserAccount.objects.filter(user_type='Donor',is_available=True)

#     # eligible_donors = []
#     # for donor in donors:
#     #     if donor.can_donate():  # Check if the donor can donate again
#     #         eligible_donors.append(donor)

#      # Fetch all donors regardless of availability
#     donors = UserAccount.objects.filter(user_type='Donor')

    
    
#     # Fetch the logged-in user's donation and blood request history
#     donations = BloodDonation.objects.filter(donor=request.user.account)
#     blood_requests = BloodRequest.objects.filter(donor=request.user.account)

#     # Fetch the logged-in user's blood group
#     blood_group = request.user.account.blood_group
#      # Create a list to hold the request data, including the donor name or "Stock"
#     for request_blood in blood_requests:
#         if request_blood.is_from_stock():
#             request_blood.requested_donor_name = "Stock"
#         else:
#             request_blood.requested_donor_name = request_blood.requested_donor.user.username
#     # Context for rendering the dashboard
#     context = {
#         'donors': donors,  # All donors
#         'donations': donations,
#         'blood_requests': blood_requests,
#         'blood_group': blood_group,
#     }
    
#     return render(request, 'donor/donor_dashboard_4.html', context)



@login_required
def donor_dashboard(request):
    user_account = request.user.account
    user_blood = user_account.blood_group

    # --- Blood compatibility chart ---
    compatibility = {
        'A+': ['A+', 'A-', 'O+', 'O-'],
        'A-': ['A-', 'O-'],
        'B+': ['B+', 'B-', 'O+', 'O-'],
        'B-': ['B-', 'O-'],
        'AB+': ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'],
        'AB-': ['A-', 'B-', 'AB-', 'O-'],
        'O+': ['O+', 'O-'],
        'O-': ['O-']
    }

    # Get which blood groups are compatible with the user
    allowed_blood_groups = compatibility.get(user_blood, [])

    # --- Filter eligible donors ---
    donors = UserAccount.objects.filter(
        user_type='Donor',
        is_available=True,
        blood_group__in=allowed_blood_groups
    ).exclude(id=user_account.id)

    # Optional: only show donors who can donate right now
    donors = [donor for donor in donors if donor.can_donate()]

    # Fetch donation & request history
    donations = BloodDonation.objects.filter(donor=user_account)
    blood_requests = BloodRequest.objects.filter(donor=user_account)

    # Label requests (Stock vs Donor)
    for req in blood_requests:
        req.requested_donor_name = "Stock" if req.is_from_stock() else req.requested_donor.user.username

    context = {
        'donors': donors,
        'donations': donations,
        'blood_requests': blood_requests,
        'blood_group': user_blood,
    }
    return render(request, 'donor/donor_dashboard_4.html', context)


@login_required
def admin_dashboard(request):
    donations=BloodDonation.objects.all()
    blood_stocks = BloodStock.objects.all()
    blood_requests = BloodRequest.objects.all() 
    return render(request,'admin/admin_dashboard_3.html',{
     'donations': donations, 
     'blood_stocks': blood_stocks ,
     'blood_requests': blood_requests,  
    })
    
@login_required
def approve_donation(request, donation_id):
    donation = get_object_or_404(BloodDonation, id=donation_id)
    if donation.status == 'Pending':
        donation.status = 'Approved'
        donation.save()
        donation.Update_stock_on_approval()
        messages.success(request, "Donation approved and blood stock updated.")
    else:
        messages.warning(request, "This donation has already been processed.")
    return redirect('admin_dashboard')

@login_required
def reject_donation(request, donation_id):
    donation = get_object_or_404(BloodDonation, id=donation_id)
    if donation.status == 'Pending':
        donation.status = 'Rejected'
        donation.save()
        messages.success(request, "Donation rejected.")
    else:
        messages.warning(request, "This donation has already been processed.")
    return redirect('admin_dashboard')    

@login_required
def blood_stock(request):
    # Fetch all blood stock entries
    blood_stocks = BloodStock.objects.all()
    total_units = sum(stock.units for stock in blood_stocks)  # Calculate the total units
    return render(request, 'admin/blood_stock_page.html', {
        'blood_stocks': blood_stocks,
        'total_units': total_units
    })

@login_required
def all_donations(request):
    print(f"User: {request.user}, is_staff: {request.user.is_staff}")
    if not request.user.is_staff:
        return HttpResponse("Unauthorized", status=401)
    donations = BloodDonation.objects.all()
    return render(request, 'admin/all_donations_2.html', {'donations': donations})
# def all_donations(request):
#     donations = BloodDonation.objects.all()  # Example data
#     if request.headers.get('x-requested-with') == 'XMLHttpRequest':
#         return render(request, 'admin/all_donations_2.html', {'donations': donations})
  
# def all_donations(request):
#     if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
#         return render(request, 'partials/all_donations.html')
#     return render(request, 'admin/all_donations.html')

# def blood_stock(request):
#     if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
#         return render(request, 'partials/blood_stock.html')
#     return render(request, 'admin/blood_stock_page.html')

#  Check if the user is an admin





# @login_required
# def request_blood(request):
#     available_stock = BloodStock.objects.all()  # Fetch all available stock
#     blood_group = None  # Default blood group
#     eligible_donors = []  # Empty list for eligible donors
#     error_message = None  # Initialize the error message to None

#     if request.method == 'POST':
#         # Initialize the form with POST data
#         form = BloodRequestForm(request.POST)

#         if form.is_valid():
#             # Get the blood group and units from the form
#             blood_group = form.cleaned_data['blood_group']
#             units = form.cleaned_data['units']
#             request_from_stock = form.cleaned_data['request_from_stock']
#             requested_donor = form.cleaned_data['requested_donor']

#             # Handle requesting from stock
#             if request_from_stock:
#                 stock_item = BloodStock.objects.filter(blood_group=blood_group).first()

#                 if stock_item is None:
#                     error_message = f"No available stock found for {blood_group}."
#                 elif stock_item.units >= units:
#                     # If enough stock, create the blood request
#                     BloodRequest.objects.create(
#                         donor=request.user.account,  # Use the UserAccount model for the donor
#                         blood_group=blood_group,
#                         units=units,
#                         stock_requested=True,
#                         requested_donor=None  # Set requested_donor to None when requesting from stock
#                     )
#                     return redirect('request_blood')  # Redirect after successful form submission
#                 else:
#                     # If not enough stock, set an error message
#                     error_message = f"Not enough units available for {blood_group}. Only {stock_item.units} units are available."

#             # Handle requesting from another donor
#             elif requested_donor:
#                 BloodRequest.objects.create(
#                     donor=request.user.account,
#                     requested_donor=requested_donor,
#                     blood_group=blood_group,
#                     units=units,
#                     stock_requested=False
#                 )
#                 return redirect('request_blood')  # Redirect after successful form submission

#             # If no valid request is made, show an error message
#             else:
#                 error_message = "Please choose a valid option for requesting blood."

#     else:
#         # Handle the GET request, initialize an empty form
#         form = BloodRequestForm()

#     # Fetch eligible donors based on the selected blood group
#     if blood_group:
#         eligible_donors = UserAccount.objects.filter(
#             user_type='Donor',
#             blood_group=blood_group
#         ).exclude(
#             blooddonation__donation_date__gte=timezone.now() - timedelta(days=90)  # Donors who have donated in the last 3 months
#         ).distinct()  # Ensure unique donors in case they have multiple donations

#     context = {
#         'form': form,
#         'available_stock': available_stock,
#         'eligible_donors': eligible_donors,
#         'blood_group': blood_group,  # Include blood group in context
#         'error_message': error_message,  # Pass the error message to the template
#     }

#     return render(request, 'donor/request_blood.html', context)

# # views.py

# def request_blood_from_stock(request):
#     if request.method == 'POST':
#         form = BloodStockRequestForm(request.POST, user=request.user)
#         if form.is_valid():
#             blood_group = form.cleaned_data['blood_group']
#             units = form.cleaned_data['units']
            
#             try:
#                 stock = BloodStock.objects.get(blood_group=blood_group)
#                 if stock.units < units:
#                     messages.error(request, f"Not enough units of {blood_group} available in stock.")
#                 else:
#                     blood_request = form.save(commit=False)
#                     blood_request.donor = request.user.account
#                     blood_request.stock_requested = True
#                     # Assign a default donor for stock requests
#                     system_donor = UserAccount.objects.get(username='system')  # Replace with your actual default donor
#                     blood_request.requested_donor = system_donor
#                     blood_request.save()
                    
#                     # Update stock
#                     stock.units -= units
#                     stock.save()

#                     messages.success(request, f"Blood request for {units} units of {blood_group} submitted successfully.")
#                     return redirect('donor_dashboard')  # Replace with the actual status page
#             except BloodStock.DoesNotExist:
#                 messages.error(request, f"{blood_group} is not available in stock.")
#     else:
#         form = BloodStockRequestForm(user=request.user)
#     return render(request, 'donor/blood_request_stock.html', {'form': form})



# def request_blood_from_stock(request):
#     if request.method == 'POST':
#         form = BloodStockRequestForm(request.POST, user=request.user)
#         if form.is_valid():
#             blood_group = form.cleaned_data['blood_group']
#             units = form.cleaned_data['units']
            
#             try:
#                 stock = BloodStock.objects.get(blood_group=blood_group)
#                 if stock.units < units:
#                     messages.error(request, f"Not enough units of {blood_group} available in stock.")
#                 else:
#                     blood_request = form.save(commit=False)
#                     blood_request.donor = request.user.account
#                     blood_request.stock_requested = True  # Mark as a stock request
#                     blood_request.requested_donor = None  # Explicitly set to None for stock requests
#                     blood_request.save()
                    
                   

#                     messages.success(request, f"Blood request for {units} units of {blood_group} submitted successfully.")
#                     return redirect('donor_dashboard')
#             except BloodStock.DoesNotExist:
#                 messages.error(request, f"{blood_group} is not available in stock.")
#     else:
#         form = BloodStockRequestForm(user=request.user)
#     return render(request, 'donor/blood_request_stock.html', {'form': form})

# @login_required
# def request_blood_from_stock(request):
#     if request.method == 'POST':
#         form = BloodStockRequestForm(request.POST, user=request.user)
        
#         if form.is_valid():
#             blood_group = form.cleaned_data['blood_group']
#             units = form.cleaned_data['units']
#             requested_for = form.cleaned_data['requested_for']

#             # Step 1: Check requested_for blood group
#             if requested_for and requested_for.blood_group != blood_group:
#                 messages.error(
#                     request,
#                     f"Cannot request for {requested_for.user.username}: blood group mismatch "
#                     f"({blood_group} vs {requested_for.blood_group})."
#                 )
#             else:
#                 # Step 2: Check stock availability
#                 stock = BloodStock.objects.filter(blood_group=blood_group).first()
#                 if not stock:
#                     messages.error(request, f"No stock available for {blood_group}.")
#                 elif stock.units < units:
#                     messages.error(request, f"Not enough units of {blood_group} in stock.")
#                 else:
#                     # Step 3: Save request and update stock
#                     blood_request = form.save(commit=False)
#                     blood_request.donor = request.user.account
#                     blood_request.stock_requested = True
#                     blood_request.requested_donor = None
#                     blood_request.requested_for = requested_for
#                     blood_request.save()

#                     # Deduct stock
#                     stock.units -= units
#                     stock.save()

#                     if requested_for:
#                         messages.success(
#                             request,
#                             f"Blood request for {units} units of {blood_group} submitted for "
#                             f"{requested_for.user.username}."
#                         )
#                     else:
#                         messages.success(
#                             request,
#                             f"Blood request for {units} units of {blood_group} submitted for yourself."
#                         )
#                     return redirect('donor_dashboard')
#         else:
#             # Show form validation errors
#             for error in form.non_field_errors():
#                 messages.error(request, error)
#     else:
#         form = BloodStockRequestForm(user=request.user)

#     return render(request, 'donor/blood_request_stock.html', {'form': form})



# @login_required
# def request_blood_from_stock(request):
#     if request.method == 'POST':
#         form = BloodStockRequestForm(request.POST, user=request.user)
        
#         if form.is_valid():
#             requested_for = form.cleaned_data.get('requested_for')
#             requested_name = form.cleaned_data.get('requested_for_name')
#             manual_bg = form.cleaned_data.get('blood_group_manual')
#             units = form.cleaned_data['units']

#             # Determine blood_group to request
#             if requested_for:
#                 blood_group = requested_for.blood_group
#             elif requested_name:
#                 blood_group = manual_bg
#             else:
#                 blood_group = request.user.account.blood_group

#             # Check stock
#             stock = BloodStock.objects.filter(blood_group=blood_group).first()
#             if not stock:
#                 messages.error(request, f"No stock available for {blood_group}.")
#             elif stock.units < units:
#                 messages.error(request, f"Not enough units of {blood_group} in stock.")
#             else:
#                 # Save request
#                 blood_request = form.save(commit=False)
#                 blood_request.donor = request.user.account
#                 blood_request.stock_requested = True
#                 blood_request.requested_donor = None
#                 blood_request.requested_for = requested_for
#                 if requested_name and not requested_for:
#                     blood_request.unregistered_patient_name = requested_name
#                 blood_request.blood_group = blood_group
#                 blood_request.save()

#                 # Deduct stock
#                 stock.units -= units
#                 stock.save()

#                 # Success message
#                 if requested_for:
#                     messages.success(request, f"Blood request for {units} units of {blood_group} submitted for {requested_for.user.username}.")
#                 elif requested_name:
#                     messages.success(request, f"Blood request for {units} units of {blood_group} submitted for {requested_name}.")
#                 else:
#                     messages.success(request, f"Blood request for {units} units of {blood_group} submitted for yourself.")

#                 return redirect('donor_dashboard')
#         else:
#             for error in form.non_field_errors():
#                 messages.error(request, error)
#     else:
#         form = BloodStockRequestForm(user=request.user)

#     return render(request, 'donor/blood_request_stock.html', {'form': form})


@login_required
def get_blood_group(request, user_id):
    """AJAX endpoint => return blood group for a registered patient"""
    try:
        account = UserAccount.objects.get(pk=user_id, user_type='Patient')
        return JsonResponse({'blood_group': account.blood_group})
    except UserAccount.DoesNotExist:
        return JsonResponse({'blood_group': None})

@login_required
def request_blood_from_stock(request):
    if request.method == 'POST':
        form = BloodStockRequestForm(request.POST, user=request.user)
        print("Form valid:", form.is_valid())       # ✅ add this
        print("Form errors:", form.errors)          # ✅ add this

        if form.is_valid():
            # get cleaned values
            requested_for = form.cleaned_data.get('requested_for')
            requested_name = form.cleaned_data.get('requested_for_name')
            units = form.cleaned_data['units']
            blood_group = form.cleaned_data['blood_group']

            # check stock availability before saving
            stock = BloodStock.objects.filter(blood_group=blood_group).first()
            if not stock:
                messages.error(request, f"No stock available for {blood_group}.")
            elif stock.units < units:
                messages.error(request, f"Not enough units of {blood_group} in stock.")
            else:
                # save request
                blood_request = form.save(commit=False)
                blood_request.donor = request.user.account
                blood_request.stock_requested = True
                # if selected a registered patient, set requested_for already handled in form.save
                if requested_for:
                    blood_request.requested_for = requested_for
                if requested_name and not requested_for:
                    blood_request.unregistered_patient_name = requested_name
                blood_request.blood_group = blood_group    
                blood_request.save()

                # deduct stock
                # stock.units -= units
                # stock.save()

                # success message
                target = requested_for.user.username if requested_for else (requested_name or "yourself")
                messages.success(request, f"Blood request for {units} units of {blood_group} submitted for {target}.")
                return redirect('donor_dashboard')
        else:
            # show form errors
            for error in form.non_field_errors():
                messages.error(request, error)
    else:
        form = BloodStockRequestForm(user=request.user)

    return render(request, 'donor/blood_request_stock.html', {'form': form})










# @login_required
# def request_blood_from_stock(request):
#     if request.method == 'POST':
#         form = BloodStockRequestForm(request.POST, user=request.user)
#         if form.is_valid():
#             blood_request = form.save(commit=False)
#             blood_request.donor = request.user.account
#             blood_request.stock_requested = True
#             blood_request.requested_donor = None
#             blood_request.save()

#             # Deduct stock
#             stock = BloodStock.objects.filter(blood_group=blood_request.blood_group).first()
#             if stock:
#                 if stock.units >= blood_request.units:
#                     stock.units -= blood_request.units
#                     stock.save()
#                 else:
#                     messages.error(request, f"Not enough units of {blood_request.blood_group} in stock.")
#                     return redirect('request_blood_from_stock')
#             else:
#                 messages.error(request, f"No stock available for {blood_request.blood_group}.")
#                 return redirect('request_blood_from_stock')

#             # Success message
#             if blood_request.requested_for:
#                 messages.success(request, f"Blood request for {blood_request.units} units of {blood_request.blood_group} submitted for {blood_request.requested_for.user.username}.")
#             elif blood_request.unregistered_patient_name:
#                 messages.success(request, f"Blood request for {blood_request.units} units of {blood_request.blood_group} submitted for {blood_request.unregistered_patient_name}.")
#             else:
#                 messages.success(request, f"Blood request for {blood_request.units} units of {blood_request.blood_group} submitted for yourself.")

#             return redirect('donor_dashboard')
#         else:
#             for error in form.non_field_errors():
#                 messages.error(request, error)
#     else:
#         form = BloodStockRequestForm(user=request.user)

#     return render(request, 'donor/blood_request_stock.html', {'form': form})
# def approve_blood_request(request,request_id):
#     if request.user.is_staff:
#         blood_request= get_object_or_404(BloodRequest,id=request_id)
#         if blood_request.status !='Pending':
#             messages.error(request, "This request has already been processed.")
#             return redirect('admin_dashboard')
#         if blood_request.approve_request():
#             messages.success(request,f"Blood request approved and stock updated.")

#         else:
#             if not BloodStock.objects.filter(blood_group=blood_request.blood_group).exists():
#               messages.error(request, f"No stock available for {blood_request.blood_group}.")
#             else:
#                 messages.error(request, f"Not enough units in stock to approve the request.")
#         return redirect('admin_dashboard')    
    
#     else:
#         messages.error(request, "Unauthorized access.")
#         return redirect('homepage')
    

# def blood_request(request):
#     blood_requests = BloodRequest.objects.filter(status='Pending')  # Assuming you want pending requests
#     stock_data={}
#     for blood_request in blood_requests:
#         try:
#             stock = BloodStock.objects.get(blood_group=blood_request.blood_group)
#             stock_data[blood_request.id] = stock.units  # Store stock for each request based on its ID
#         except BloodStock.DoesNotExist:
#             stock_data[blood_request.id] = 0  # If no stock is found, set stock to 0
#   # Debugging the request object and META
#     print(request.META) 
#     return render(request, 'admin/blood_request.html', {'blood_requests': blood_requests,'stock_data': stock_data})  


# def approve_blood_request(request, request_id):
#     if request.user.is_staff:
#         blood_request = get_object_or_404(BloodRequest, id=request_id)
        
#         # Check if request is already processed
#         if blood_request.status != 'Pending':
#             messages.error(request, "This request has already been processed.")
#             return redirect('admin_dashboard')
        
#         # Try to approve the blood request
#         approval_result = blood_request.approve_request()
        
#         if approval_result:  # If approval is successful
#             messages.success(request, "Blood request approved and stock updated.")
#         else:
#             # If approval failed due to no stock or insufficient stock, show the appropriate error message
#             if not BloodStock.objects.filter(blood_group=blood_request.blood_group).exists():
#                 messages.error(request, f"No stock available for {blood_request.blood_group}.")
#             else:
#                 messages.error(request, f"Not enough units in stock to approve the request.")
        
#         return redirect('blood_request')
#     else:
#         messages.error(request, "Unauthorized access.")
#         return redirect('blood_request')


# def reject_blood_request(request, request_id):
#     if request.user.is_staff:  # Ensure only admins can access this
#         blood_request = get_object_or_404(BloodRequest, id=request_id)
#         if blood_request.status != 'Pending':
#             messages.error(request, "This request has already been processed.")
#             return redirect('admin_dashboard')

#         blood_request.status = 'Rejected'
#         blood_request.save()
#         messages.success(request, "Blood request rejected.")
#         return redirect('admin_dashboard')
#     else:
#         messages.error(request, "Unauthorized access.")
#         return redirect('home')
    

# @login_required
# def blood_request_admin(request):
#     if not request.user.is_staff:
#         messages.error(request, "Unauthorized access.")
#         return redirect('home')

#     # Split requests into Pending and Processed (Approved/Rejected)
#     pending_requests = BloodRequest.objects.filter(status='Pending').order_by('-request_date')
#     processed_requests = BloodRequest.objects.exclude(status='Pending').order_by('-request_date')

#     # Get current stock for each blood request
#     stock_data = {}
#     for br in BloodRequest.objects.all():
#         try:
#             stock = BloodStock.objects.get(blood_group=br.blood_group)
#             stock_data[br.id] = stock.units
#         except BloodStock.DoesNotExist:
#             stock_data[br.id] = 0

#     return render(request, 'admin/blood_request.html', {
#         'pending_requests': pending_requests,
#         'processed_requests': processed_requests,
#         'stock_data': stock_data
#     })
@login_required
def donor_requests_admin(request):
    if not request.user.is_staff:
        messages.error(request, "Unauthorized access.")
        return redirect('home')

    # শুধুমাত্র stock request (Donor → Stock)
    pending_requests = BloodRequest.objects.filter(
        donor__isnull=False,
        stock_requested=True,
        status='Pending'
    ).order_by('-request_date')

    processed_requests = BloodRequest.objects.filter(
        donor__isnull=False,
        stock_requested=True
    ).exclude(status='Pending').order_by('-request_date')

    stock_data = {}
    for br in BloodRequest.objects.filter(donor__isnull=False, stock_requested=True):
        try:
            stock = BloodStock.objects.get(blood_group=br.blood_group)
            stock_data[br.id] = stock.units
        except BloodStock.DoesNotExist:
            stock_data[br.id] = 0

    return render(request, 'admin/donor_requests_admin.html', {
        'pending_requests': pending_requests,
        'processed_requests': processed_requests,
        'stock_data': stock_data,
    })


@login_required
def approve_blood_request(request, request_id):
    if not request.user.is_staff:
        messages.error(request, "Unauthorized access.")
        return redirect('home')

    blood_request = get_object_or_404(BloodRequest, id=request_id)

    if blood_request.status != 'Pending':
        messages.error(request, "This request has already been processed.")
        return redirect('donor_requests_admin')

    if blood_request.approve_request():  # assuming this method deducts stock & updates status
        messages.success(request, "Blood request approved and stock updated.")
    else:
        stock_exists = BloodStock.objects.filter(blood_group=blood_request.blood_group).exists()
        if not stock_exists:
            messages.error(request, f"No stock available for {blood_request.blood_group}.")
        else:
            messages.error(request, f"Not enough units in stock to approve the request.")

    return redirect('donor_requests_admin')


@login_required
def reject_blood_request(request, request_id):
    if not request.user.is_staff:
        messages.error(request, "Unauthorized access.")
        return redirect('home')

    blood_request = get_object_or_404(BloodRequest, id=request_id)
    if blood_request.status != 'Pending':
        messages.error(request, "This request has already been processed.")
        return redirect('donor_requests_admin')

    blood_request.status = 'Rejected'
    blood_request.save()
    messages.success(request, "Blood request rejected.")
    return redirect('donor_requests_admin')


@login_required
def request_blood(request):
    if request.method == 'POST':
        form = BloodRequestForm(request.POST, user=request.user)
        if form.is_valid():
            blood_request = form.save(commit=False)
            blood_request.donor = request.user.account
            blood_request.requested_donor = form.cleaned_data.get('requested_donor')  # Assign the selected donor
            blood_request.status = 'Pending'
            blood_request.save()

            messages.success(request, f"Blood request for {blood_request.units} units of {blood_request.blood_group} submitted successfully.")
            return redirect('donor_dashboard')
        else:
            print("Form errors:", form.errors)  # Debugging form errors
    else:
        form = BloodRequestForm(user=request.user)

    return render(request, 'donor/request_blood_donor.html', {'form': form})




# @login_required
# def request_blood(request):
#     if request.method == 'POST':
#         form = BloodRequestForm(request.POST, user=request.user)
#         if form.is_valid():
#             blood_request = form.save(commit=False)
#             blood_request.donor = request.user.account  # Correct reference to user account
#             blood_request.status = 'Pending'
#             blood_request.save()

#             messages.success(request, f"Blood request for {blood_request.units} units of {blood_request.blood_group} submitted successfully.")
#             return redirect('donor_dashboard')
#     else:
#         form = BloodRequestForm(user=request.user)

#     # Fetch available donors who are either newly available or never donated
#     available_donors = UserAccount.objects.filter(is_available=True)
#     available_donors = [donor for donor in available_donors if donor.can_donate()]

#     return render(request, 'donor/request_blood_donor.html', {'form': form, 'available_donors': available_donors})


# @login_required
# def donor_requests(request):
#     # Fetch all blood requests where the logged-in user is the requested donor
#     requests = BloodRequest.objects.filter(requested_donor=request.user.account, status='Pending')

#     return render(request, 'donor/donor_requests.html', {'requests': requests})

@login_required
def donor_requests(request):
    donor_account = request.user.account

    # 1️⃣ Donor থেকে Donor request (BloodRequest model)
    donor_to_donor_requests = BloodRequest.objects.filter(
        requested_donor=donor_account,
        status='Pending'
    )

    # 2️⃣ Patient থেকে Donor request (PatientBloodRequest model)
    patient_to_donor_requests = PatientBloodRequest.objects.filter(
        donor=donor_account,
        status='Pending'
    )

    return render(request, 'donor/donor_requests.html', {
        'donor_to_donor_requests': donor_to_donor_requests,
        'patient_to_donor_requests': patient_to_donor_requests,
    })



# @login_required
# def handle_request(request, request_id, action):
#     # Get the blood request instance
#     blood_request = BloodRequest.objects.get(id=request_id, requested_donor=request.user.account)

#     if action == 'accept':
#         blood_request.status = 'Approved'
#         blood_request.save()
#         messages.success(request, f"You have approved the blood request from {blood_request.donor.user.username}.")
#     elif action == 'reject':
#         blood_request.status = 'Rejected'
#         blood_request.save()
#         messages.error(request, f"You have rejected the blood request from {blood_request.donor.user.username}.")

#     return redirect('donor_requests')


@login_required
def handle_request(request, request_id, action):
    user_account = request.user.account

    # প্রথমে BloodRequest (donor → donor) চেক করো
    blood_request = None
    patient_request = None

    try:
        blood_request = BloodRequest.objects.get(id=request_id, requested_donor=user_account)
    except BloodRequest.DoesNotExist:
        # না পেলে patient → donor request এ খোঁজো
        try:
            patient_request = PatientBloodRequest.objects.get(id=request_id, donor=user_account)
        except PatientBloodRequest.DoesNotExist:
            messages.error(request, "Invalid request or not authorized.")
            return redirect('donor_requests')

    # Handle action logic
    if action == 'accept':
        if blood_request:
            blood_request.status = 'Approved'
            blood_request.save()
            messages.success(request, f"You have approved the donor request from {blood_request.donor.user.username}.")
        elif patient_request:
            patient_request.status = 'Approved'
            patient_request.save()
            messages.success(request, f"You have approved the patient request from {patient_request.patient.user.username}.")
    
    elif action == 'reject':
        if blood_request:
            blood_request.status = 'Rejected'
            blood_request.save()
            messages.error(request, f"You have rejected the donor request from {blood_request.donor.user.username}.")
        elif patient_request:
            patient_request.status = 'Rejected'
            patient_request.save()
            messages.error(request, f"You have rejected the patient request from {patient_request.patient.user.username}.")

    return redirect('donor_requests')

# # Donor Profile Detail View

class DonorProfileView(DetailView):
    model=UserAccount
    template_name='donor/profile_view.html'
    context_object_name = 'user_account'

    def get_object(self):
        return self.request.user.account  # Get the current logged-in user's account
    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        context['hide_sidebar'] = True  # Pass the condition here
        return context
    

    #  allows you to add extra context to the template when rendering it,prepares the context dictionary passed to the template.

class EditUserProfileView(LoginRequiredMixin, UpdateView):
    model = UserAccount  # The model to update (UserAccount)
    form_class = EditUserProfileForm  # The form to use
    template_name = 'donor/edit_profile.html'  # The template for the form
    success_url = reverse_lazy('profile')  # Redirect after successful update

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
class EditPasswordView(PasswordChangeView):
    template_name='donor/edit_pass.html'
   
    def get_success_url(self):
        return reverse_lazy('profile')

    def get_object(self):
        return self.request.user
    def get_context_data(self,**kwargs):
        context=super().get_context_data(**kwargs)
        context['hide_sidebar'] = True  # Pass the condition here
        return context 
    def form_valid(self, form):
        messages.success(self.request, "Password Change Successful")
        return super().form_valid(form)
@login_required
def submit_review(request):
    if request.method == 'POST':
        form = DonorReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.donor = request.user.account  # Associate with the logged-in donor
            review.save()
            messages.success(request, 'Your review has been submitted successfully.')
            return redirect('donor_dashboard')  
        else:
            messages.error(request, 'There was an error in your submission. Please correct the form and try again.')
    else:
        form = DonorReviewForm()
    return render(request, 'donor/submit_review.html', {'form': form})
