from django import forms
from django.contrib.auth.models import User
from django import forms

from django.contrib.auth.forms import UserCreationForm
from .models import UserAccount

#

# forms.py



# class RegistrationForm(forms.Form):
#     USER_TYPES = [
#         ('Donor', 'Donor'),
#         ('Patient', 'Patient'),
#         ('Admin', 'Admin'),
#     ]
    
#     BLOOD_GROUPS = [
#         ('A+', 'A+'), ('A-', 'A-'),
#         ('B+', 'B+'), ('B-', 'B-'),
#         ('AB+', 'AB+'), ('AB-', 'AB-'),
#         ('O+', 'O+'), ('O-', 'O-')
#     ]
    
#     GENDER_CHOICES = [
#         ('Male', 'Male'),
#         ('Female', 'Female'),
#         ('Other', 'Other'),
#     ]

#     username = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-input'}))
#     email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-input'}))
#     password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-input'}))
#     user_type = forms.ChoiceField(choices=USER_TYPES, widget=forms.Select(attrs={'class': 'form-input'}))
#     blood_group = forms.ChoiceField(choices=BLOOD_GROUPS, required=False, widget=forms.Select(attrs={'class': 'form-input'}))
#     age = forms.IntegerField(widget=forms.NumberInput(attrs={'class': 'form-input'}))
#     gender = forms.ChoiceField(choices=GENDER_CHOICES, widget=forms.Select(attrs={'class': 'form-input'}))
#     birthdate = forms.DateField(widget=forms.DateInput(attrs={'class': 'form-input'}))
#     profile_image = forms.ImageField(required=False, widget=forms.ClearableFileInput(attrs={'class': 'form-input'}))
    
#     # Adding a checkbox to mark the donor as available
#     is_available = forms.BooleanField(required=False, widget=forms.CheckboxInput(attrs={'class': 'form-checkbox'}), label="Available for donation")

#     def clean(self):
#         cleaned_data = super().clean()
#         user_type = cleaned_data.get('user_type')
        
#         # If the user is a donor, we ensure blood group is set
#         if user_type == 'Donor' and not cleaned_data.get('blood_group'):
#             self.add_error('blood_group', 'Blood group is required for Donor.')

#         return cleaned_data

#     def save(self):
#         user = User.objects.create_user(
#             username=self.cleaned_data['username'],
#             email=self.cleaned_data['email'],
#             password=self.cleaned_data['password'],
#         )
        
#         user_account = UserAccount.objects.create(
#             user=user,
#             user_type=self.cleaned_data['user_type'],
#             blood_group=self.cleaned_data.get('blood_group'),
#             age=self.cleaned_data['age'],
#             gender=self.cleaned_data['gender'],
#             birthdate=self.cleaned_data['birthdate'],
#             profile_image=self.cleaned_data.get('profile_image'),
#             is_available=self.cleaned_data.get('is_available', False),  # Use checkbox value for availability
#         )
        
#         return user_account
# class UserRegistrationForm(UserCreationForm):
    
#     user_type= forms.ChoiceField(choices= USER_TYPES)
#     age = forms.IntegerField(widget=forms.NumberInput(attrs={'class': 'form-input'}))
#     gender = forms.ChoiceField(choices=GENDER_CHOICES, widget=forms.Select(attrs={'class': 'form-input'}))
#     birth_date = forms.DateField(widget=forms.DateInput(attrs={'class': 'form-input'}))
#     profile_image = forms.ImageField(required=False, widget=forms.ClearableFileInput(attrs={'class': 'form-input'}))
#     blood_group = forms.ChoiceField(choices=BLOOD_GROUPS, required=False, widget=forms.Select(attrs={'class': 'form-input'}))
#     # Adding a checkbox to mark the donor as available
#     # is_available = forms.BooleanField(required=False, widget=forms.CheckboxInput(attrs={'class': 'form-checkbox'}), label="Available for donation")
class CustomUserCreationForm(UserCreationForm):
    USER_TYPES = [
        ('Donor', 'Donor'),
        ('Patient', 'Patient'),
        ('Admin', 'Admin'),
    ]

    user_type = forms.ChoiceField(choices=USER_TYPES, label="Account Type", widget=forms.Select(attrs={'class': 'input-select'}))
    age = forms.IntegerField(label="Age", widget=forms.NumberInput(attrs={'class': 'input'}))
    blood_group = forms.ChoiceField(choices=UserAccount.BLOOD_GROUPS, required=False, label="Blood Group")
    address=forms.CharField(max_length=100)
    is_available = forms.BooleanField(required=False, label="Available for Donation", widget=forms.CheckboxInput(attrs={'class': 'input-checkbox'}))
    gender = forms.ChoiceField(choices=UserAccount.GENDER_CHOICES, label="Gender", widget=forms.Select(attrs={'class': 'input-select'}))
    birth_date = forms.DateField(label="Birth Date", widget=forms.DateInput(attrs={'type': 'date', 'class': 'input'}))
    profile_image = forms.ImageField(required=False, label="Profile Image")

    class Meta:
        model = User
        fields = ['username','first_name','last_name' ,'email', 'password1', 'password2',]
        # widgets = {
        #     'username': forms.TextInput(attrs={'class': 'input'}),
        #     'first_name': forms.TextInput(attrs={'class': 'input'}),
        #     'last_name': forms.TextInput(attrs={'class': 'input'}),
        #     'email': forms.EmailInput(attrs={'class': 'input'}),
        #     'password1': forms.PasswordInput(attrs={'class': 'input'}),
        #     'password2': forms.PasswordInput(attrs={'class': 'input'}),
        # }
    def clean_username(self):
     username = self.cleaned_data.get('username')
     if User.objects.filter(username__iexact=username, is_active=True).exists():
        raise forms.ValidationError(f"The username '{username}' is already taken. Please choose another.")
     return username
    def clean(self):
      cleaned_data = super().clean()
      user_type = cleaned_data.get('user_type')
      blood_group = cleaned_data.get('blood_group')

      # Require a blood group for all users except Admin
      if user_type != 'Admin' and not blood_group:
        raise forms.ValidationError("Blood Group is required for all users except Admin.")
    
      return cleaned_data 

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
            user_account = UserAccount.objects.create(
                user=user,
                user_type=self.cleaned_data['user_type'],
                age=self.cleaned_data['age'],
                blood_group=self.cleaned_data.get('blood_group', None),
                is_available=self.cleaned_data.get('is_available', True),
                gender=self.cleaned_data['gender'],
                address=self.cleaned_data['address'],
                birth_date=self.cleaned_data['birth_date'],
                profile_image=self.cleaned_data.get('profile_image', None)
            )

             # If the user is a donor, update their availability
            if user_account.user_type == 'Donor':
                user_account.update_availability()
        return user    