from django import forms
from .models import PatientBloodRequest,PatientReview
from account.models import UserAccount
from django.contrib.auth.forms import UserChangeForm
from django.contrib.auth.models import User

class PatientBloodRequestForm(forms.ModelForm):
    class Meta:
        model = PatientBloodRequest
        fields = ['units']  # Exclude the blood_group field
        widgets = {
            'units': forms.NumberInput(attrs={'class': 'form-control'}),
        }
class PatientDonorRequestForm(forms.ModelForm):
    class Meta:
        model = PatientBloodRequest
        fields = ['units']  # patient will choose how many units to request
        widgets = {
            'units': forms.NumberInput(attrs={'class': 'input input-bordered', 'min': 1})
        }        

class PatientReviewForm(forms.ModelForm):
    class Meta:
        model = PatientReview
        fields = ['review_text', 'rating']
        widgets = {
            'review_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'rating': forms.Select(attrs={'class': 'form-control'}),
        }   


class PatientEditUserProfileForm(UserChangeForm):
    password = None  # Do not allow password change via this form

    age = forms.IntegerField(label="Age", widget=forms.NumberInput(attrs={'class': 'input'}), required=False)
    address = forms.CharField(max_length=200, required=False, widget=forms.TextInput(attrs={'class': 'input'}))
    profile_image = forms.ImageField(required=False, widget=forms.ClearableFileInput(attrs={'class': 'input'}))
    user_type = forms.ChoiceField(choices=UserAccount.USER_TYPES, required=False, widget=forms.Select(attrs={'class': 'input'}))

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Check if the instance has the associated account
        if self.instance and hasattr(self.instance, 'account'):
          account = self.instance.account
          print(f"Account data exists: {account}")
        
          # Set initial values from UserAccount
          self.fields['age'].initial = account.age if account.age else ''
          self.fields['address'].initial = account.address if account.address else ''
          self.fields['profile_image'].initial = account.profile_image if account.profile_image else ''
          self.fields['user_type'].initial = account.user_type if account.user_type else ''
        else:
          print("No associated UserAccount found.")

