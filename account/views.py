# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login,logout
from django.views.generic.edit import FormView
from .forms import CustomUserCreationForm
from django.views import View
from .models import UserAccount
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib.messages import get_messages
from django.contrib import messages
from django.core.mail import EmailMessage, EmailMultiAlternatives
from django.template.loader import render_to_string

# class RegisterView(FormView):
#     template_name = 'accounts/register.html'  # Template that will render the form
#     form_class = RegistrationForm  # The form class used for registration
#     success_url = 'home'  # Redirect to the homepage (or any page) after successful registration

#     def form_valid(self, form):
#         # If the form is valid, create the user and user_account
#         print(form.cleaned_data)
#         user = User.objects.create_user(
#             username=form.cleaned_data['username'],
#             email=form.cleaned_data['email'],
#             password=form.cleaned_data['password'],
#         )
        
#         # Create a UserAccount instance to store additional user info
#         user_account = UserAccount.objects.create(
#             user=user,
#             user_type=form.cleaned_data['user_type'],
#             blood_group=form.cleaned_data.get('blood_group'),
#             age=form.cleaned_data['age'],
#             gender=form.cleaned_data['gender'],
#             birthdate=form.cleaned_data['birthdate'],
#             profile_image=form.cleaned_data.get('profile_image'),
#             is_available=form.cleaned_data.get('is_available', False),  # Use checkbox value for availability
#         )
        
#         # Log the user in after registration
#         login(self.request, user)
        
#         # Redirect to the success URL after successful registration
#         return redirect(self.success_url)

def send_registration_email( user, subject, template,request):
        """
        Sends a registration confirmation email.
        :param user: The registered user object.
        :param subject: Subject of the email.
        :param template: Path to the email HTML template.
        """
        # Build the full URL for login page
        login_url = request.build_absolute_uri('/account/login/') 
        # Render the email template with user-specific data
        message = render_to_string(template, {'user': user,'login_url': login_url})

        # Create and send the email
        send_email = EmailMultiAlternatives(
            subject=subject,
            body='',  # Plain text body (optional)
            to=[user.email]
        )
        send_email.attach_alternative(message, "text/html")  # Attach the HTML version
        send_email.send()
class RegisterView(View):
    def get(self, request):
        form = CustomUserCreationForm()
        return render(request, 'accounts/registration_2.html', {'form': form})

    def post(self, request):
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            print(form.cleaned_data)
            user=form.save()
            subject = "Welcome to Our Platform!"  # Dynamic subject
            template = 'accounts/registration_confirmation_email.html'  # Dynamic template path
            send_registration_email(user, subject, template,request)
            messages.success(request, "Registration successful! You can now log in.")
            return redirect('login')
        return render(request, 'accounts/registration_2.html', {'form': form})
    

# class UserLoginView(LoginView):
#     template_name='accounts/user_login.html'
#     def get_success_url(self):
#         return reverse_lazy('homepage')
# class UserLoginView(LoginView):
#     template_name = 'accounts/user_login.html'

#     def get_success_url(self):
#         # Check if the user is authenticated and is staff/admin
#         if self.request.user.is_staff:
#             return reverse_lazy('login')  # Redirect to admin dashboard
#         else:
#             return reverse_lazy('login')  # Redirect to donor dashboard
# class UserLoginView(LoginView):
#     template_name = 'accounts/user_login.html'

#     def get_success_url(self):
#         if self.request.user.is_staff:
#             return reverse_lazy('admin_dashboard')  # Admin dashboard URL
#         else:
#             return reverse_lazy('homepage')  # User home URL

#     def form_invalid(self, form):
#         # Optionally show an error message
#         # messages.error(self.request, 'Invalid login credentials. Please try again.')
#         return super().form_invalid(form)
# class UserLoginView(LoginView):
#     template_name = 'accounts/user_login.html'

#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         storage = get_messages(self.request)
#         # Explicitly clear the messages from session
#         list(storage)  # This consumes the messages
#         self.request.session.modified = True  # Force session update to clear consumed messages
#         return context

#     def form_invalid(self, form):
#         # Add an error message for invalid form submissions
#         # from django.contrib import messages
#         # messages.error(self.request, "Invalid login credentials. Please try again.")
#         return super().form_invalid(form)

class UserLoginView(LoginView):
    template_name = 'accounts/user_login.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # storage = get_messages(self.request)
        # list(storage)  # Consume messages
        # self.request.session['messages'] = None  # Explicitly clear messages in session
        # self.request.session.modified = True  # Force session update
        return context

    def form_invalid(self, form):
        # from django.contrib import messages
        # messages.error(self.request, "Invalid login credentials. Please try again.")
        return super().form_invalid(form)
    
    # def get_success_url(self):
    #     # Redirect to 'homepage' or use the `next` parameter if provided
    #     return self.request.GET.get('next') or reverse_lazy('homepage')

    def get_success_url(self):
        # Check if a 'next' parameter is provided
        next_url = self.request.GET.get('next')
        if next_url:
            return next_url

        # Redirect based on user type
        user = self.request.user
        if user.is_staff:
            return reverse_lazy('admin_dashboard')
        elif user.account.user_type == 'Donor':
            return reverse_lazy('donor_dashboard')
        elif user.account.user_type == 'Patient':
            return reverse_lazy('patient_dashboard')

        # Fallback to homepage
        return reverse_lazy('homepage')
def user_logout(request):
    # Clear messages manually by flushing the session
    request.session.flush()
    if request.user.is_authenticated:
            logout(request)
    return redirect('homepage') 