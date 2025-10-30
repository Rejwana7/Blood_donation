from django import forms
from django.core.exceptions import ValidationError
from .models import BloodDonation,BloodRequest
from account.models import UserAccount
from django.contrib.auth.forms import UserChangeForm
from django.contrib.auth.models import User
from .models import DonorReview
# class BloodDonationForm(forms.ModelForm):
#     name = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'readonly': 'readonly'}))
#     address = forms.CharField(max_length=255, required=False, widget=forms.TextInput(attrs={'readonly': 'readonly'}))
#     donor_blood_group = forms.CharField(
#         max_length=3,
#         required=False,
#         widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
#         label="Blood Group"
#     )


#     class Meta:
#         model = BloodDonation
#         fields = ['donor_blood_group', 'units', 'name', 'address']

#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         # Set the initial values for name and address from the donor's account in the view, not here
#         if self.instance and hasattr(self.instance, 'donor') and self.instance.donor:
#             self.fields['name'].initial = self.instance.donor.user.username
#             self.fields['address'].initial = self.instance.donor.address
#             self.fields['donor_blood_group'].initial = self.instance.donor.blood_group

#     def clean(self):
#         # No donor validation here anymore, as it's handled in the view
#         cleaned_data = super().clean()
#         return cleaned_data

class BloodDonationForm(forms.ModelForm):
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
        label="Donor Name"
    )
    address = forms.CharField(
        max_length=255,
        widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
        label="Address"
    )
    blood_group = forms.CharField(
        max_length=3,
        widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
        label="Blood Group"
    )

    class Meta:
        model = BloodDonation
        fields = ['units', 'name', 'address', 'blood_group']

    def __init__(self, *args, **kwargs):
        donor_account = kwargs.pop('donor_account', None)  # Get donor_account from kwargs
        super().__init__(*args, **kwargs)
        if donor_account:
            # Set the initial values for the fields from donor_account
            self.fields['name'].initial = donor_account.user.username
            self.fields['address'].initial = donor_account.address
            self.fields['blood_group'].initial = donor_account.blood_group  # Set blood group


#    Key Points on Blood Donation Compatibility:
# O+ donors can donate to O+, A+, B+, and AB+ recipients.
# A+ donors can donate to A+, AB+ recipients.
# O- donors are universal donors and can donate to anyone (O+, A+, B+, AB+).
# A- donors can donate to A+, A-, AB+, AB-.   


# class BloodDonationForm(forms.ModelForm):
#     name = forms.CharField(
#         max_length=100,
#         widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
#         label="Donor Name"
#     )
#     address = forms.CharField(
#         max_length=255,
#         widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
#         label="Address"
#     )
#     blood_group = forms.CharField(
#         max_length=3,
#         widget=forms.TextInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
#         label="Blood Group"
#     )

#     class Meta:
#         model = BloodDonation
#         fields = ['units', 'name', 'address', 'blood_group']

#     def __init__(self, *args, **kwargs):
#         donor_account = kwargs.pop('donor_account', None)  # Get donor_account from kwargs
#         super().__init__(*args, **kwargs)
#         if donor_account:
#             # Set the initial values for the fields from donor_account
#             self.fields['name'].initial = donor_account.user.username
#             self.fields['address'].initial = donor_account.address
#             self.fields['blood_group'].initial = donor_account.blood_group

#     def clean_blood_group(self):
#         donor_blood_group = self.initial.get('blood_group')  # Get the donor's blood group
#         recipient_blood_group = self.cleaned_data.get('blood_group')  # Get the blood group the donor is donating to

#         # Add compatibility check logic here:
#         if not self.is_blood_compatible(donor_blood_group, recipient_blood_group):
#             raise forms.ValidationError(f"You cannot donate {donor_blood_group} blood to someone with {recipient_blood_group} blood.")
        
#         return recipient_blood_group

#     def is_blood_compatible(self, donor_blood_group, recipient_blood_group):
#         # Define blood compatibility logic
#         compatible = {
#             'O+': ['O+', 'A+', 'B+', 'AB+'],
#             'A+': ['A+', 'AB+'],
#             'B+': ['B+', 'AB+'],
#             'AB+': ['AB+'],
#             'O-': ['A+', 'B+', 'AB+', 'O+', 'A-', 'B-', 'AB-', 'O-'],
#             'A-': ['A+', 'A-', 'AB+', 'AB-'],
#             'B-': ['B+', 'B-', 'AB+', 'AB-'],
#             'AB-': ['AB+', 'AB-'],
#         }

#         # Check if the recipient's blood group is compatible with the donor's blood group
#         if recipient_blood_group not in compatible.get(donor_blood_group, []):
#             return False
#         return True

# class BloodRequestForm(forms.ModelForm):
#     class Meta:
#         model=BloodRequest
#         fields=['blood_group','units']
#     # Display the username of the donor (non-editable)
#     username = forms.CharField(max_length=100, required=False, disabled=True)

#     # Whether to request from another donor
#     fulfill_from_donor = forms.BooleanField(initial=False, required=False, label="Request from Other Donor")   

#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#     # Safely check for `donor` existence
#         if self.instance and hasattr(self.instance, 'donor') and self.instance.donor:
#            self.fields['username'].initial = self.instance.donor.user.username
#         else:
#            self.fields['username'].initial = ''  # Default to empty string if no donor
#     def save(self,commit=True):
#         blood_request=super().save(commit=False)
#         blood_request.donor = self.instance.donor  # Assign donor (this will be the logged-in user)
#         if commit:
#             blood_request.save()
#         return blood_request


# class BloodRequestForm(forms.ModelForm):
#     class Meta:
#         model = BloodRequest
#         fields = ['blood_group', 'units', 'request_from_stock', 'requested_donor']

#     # Add additional fields not in the model
#     request_from_stock = forms.BooleanField(initial=False, required=False, label="Request from Stock")
#     requested_donor = forms.ModelChoiceField(queryset=UserAccount.objects.filter(user_type='Donor'), required=False)

#     def save(self, commit=True):
#         blood_request = super().save(commit=False)

#         # Add the current logged-in user as the donor
#         blood_request.donor = self.instance.donor  # Use the logged-in user as the donor
#         if commit:
#             blood_request.save()
#         return blood_request
# class BloodRequestForm(forms.ModelForm):
#     class Meta:
#         model = BloodRequest
#         fields = ['blood_group', 'units', 'request_from_stock', 'requested_donor']

#     # Add additional fields not in the model
#     request_from_stock = forms.BooleanField(initial=False, required=False, label="Request from Stock")
#     requested_donor = forms.ModelChoiceField(queryset=UserAccount.objects.filter(user_type='Donor'), required=False)

#     def save(self, commit=True):
#         blood_request = super().save(commit=False)

#         # If requesting from stock, set requested_donor to None
#         if blood_request.request_from_stock:
#             blood_request.requested_donor = None

#         # Add the current logged-in user as the donor
#         blood_request.donor = self.instance.donor  # Use the logged-in user as the donor
#         if commit:
#             blood_request.save()
#         return blood_request


# class BloodStockRequestForm(forms.ModelForm):
#     username = forms.CharField(label='Username', max_length=150, required=False)
#     address = forms.CharField(label='Address', max_length=200, required=False)

#     class Meta:
#         model = BloodRequest
#         fields = ['blood_group', 'units']

#     def __init__(self, *args, **kwargs):
#         user = kwargs.pop('user', None)  # Accept the current user as a parameter
#         super().__init__(*args, **kwargs)
        
#         # Populate the username and address fields from the related UserAccount model
#         if user and hasattr(user, 'account'):
#             self.fields['username'].initial = user.username
#             self.fields['address'].initial = user.account.address

#     def save(self, commit=True):
#         blood_request = super().save(commit=False)
#         if blood_request.stock_requested:
#             blood_request.requested_donor = None  # Explicitly set None
#         if commit:
#             blood_request.save()
#         return blood_request


# class BloodStockRequestForm(forms.ModelForm):
#     username = forms.CharField(label='Username', max_length=150, required=False)
#     address = forms.CharField(label='Address', max_length=200, required=False)
#     requested_for = forms.ModelChoiceField(
#         queryset=None,
#         label="Request For (Optional)",
#         required=False,
#         empty_label="Self"
#     )

#     class Meta:
#         model = BloodRequest
#         fields = ['blood_group', 'units', 'requested_for']

#     def __init__(self, *args, **kwargs):
#         user = kwargs.pop('user', None)
#         super().__init__(*args, **kwargs)
        
#         # Populate username and address
#         if user and hasattr(user, 'account'):
#             self.fields['username'].initial = user.username
#             self.fields['address'].initial = user.account.address

#         # শুধুমাত্র অন্যান্য donors কে select করার জন্য
#         if user:
#             self.fields['requested_for'].queryset = UserAccount.objects.exclude(pk=user.account.pk)
#     def clean(self):
#         cleaned_data = super().clean()
#         requested_for = cleaned_data.get('requested_for')
#         blood_group = cleaned_data.get('blood_group')

#         if requested_for:
#             real_blood_group = requested_for.blood_group  # Assuming UserAccount model has blood_group field
#             if blood_group != real_blood_group:
#                 raise forms.ValidationError(
#                     f"The selected blood group ({blood_group}) does not match {requested_for.user.username}'s blood group ({real_blood_group})."
#                 )
#         return cleaned_data
#     def save(self, commit=True):
#         blood_request = super().save(commit=False)
#         if blood_request.stock_requested:
#             blood_request.requested_donor = None
#         if commit:
#             blood_request.save()
#         return blood_request



BLOOD_GROUP_CHOICES = [
    ('A+', 'A+'), ('B+', 'B+'), ('O+', 'O+'), ('AB+', 'AB+'),
    ('A-', 'A-'), ('B-', 'B-'), ('O-', 'O-'), ('AB-', 'AB-')
]


# class BloodStockRequestForm(forms.ModelForm):
#     username = forms.CharField(label='Username', max_length=150, required=False)
#     address = forms.CharField(label='Address', max_length=200, required=False)
#     requested_for = forms.ModelChoiceField(
#         queryset=None,
#         label="Request For (Optional)",
#         required=False,
#         empty_label="Self"
#     )

#     # For unregistered patient
#     requested_for_name = forms.CharField(label="Patient Name (Optional)", max_length=150, required=False)
#     blood_group_manual = forms.ChoiceField(label="Blood Group (Optional)", choices=BLOOD_GROUP_CHOICES, required=False)

#     class Meta:
#         model = BloodRequest
#         fields = ['blood_group', 'units', 'requested_for']

#     def __init__(self, *args, **kwargs):
#         user = kwargs.pop('user', None)
#         super().__init__(*args, **kwargs)

#         # Populate username and address
#         if user and hasattr(user, 'account'):
#             self.fields['username'].initial = user.username
#             self.fields['address'].initial = user.account.address

#         # Populate queryset for other donors
#         if user:
#             self.fields['requested_for'].queryset = UserAccount.objects.exclude(pk=user.account.pk)

#         requested_for_id = self.data.get('requested_for') or getattr(self.instance, 'requested_for_id', None)
#         if requested_for_id:
#             try:
#                 requested_user = UserAccount.objects.get(pk=requested_for_id)
#                 self.fields['blood_group_manual'].initial = requested_user.blood_group
#                 # DO NOT auto-correct blood_group
#                 # self.fields['blood_group'].initial = requested_user.blood_group  <-- remove this
#             except UserAccount.DoesNotExist:
#                 self.fields['blood_group_manual'].initial = user.account.blood_group if user else ''
#         else:
#             self.fields['blood_group_manual'].initial = user.account.blood_group if user else ''

#     def clean(self):
#         cleaned_data = super().clean()
#         requested_for = cleaned_data.get('requested_for')
#         manual_bg = cleaned_data.get('blood_group_manual')

#         if requested_for:
#             # Check if user selected wrong blood group
#             if manual_bg and manual_bg != requested_for.blood_group:
#                 raise forms.ValidationError(
#                     f"The selected blood group ({manual_bg}) does not match {requested_for.user.username}'s blood group ({requested_for.blood_group})."
#                 )
#             # Do not auto-correct, just set the correct blood group
#             cleaned_data['blood_group'] = requested_for.blood_group
#         elif cleaned_data.get('requested_for_name'):
#             if not manual_bg:
#                 raise forms.ValidationError("Please select a blood group for the unregistered patient.")
#             cleaned_data['blood_group'] = manual_bg
#         else:
#             if not manual_bg:
#                 raise forms.ValidationError("Blood group is required.")
#             cleaned_data['blood_group'] = manual_bg

#         return cleaned_data

#     def save(self, commit=True):
#         blood_request = super().save(commit=False)
#         # If stock requested, requested_donor is None
#         if blood_request.stock_requested:
#             blood_request.requested_donor = None
#         # Handle unregistered patient
#         if self.cleaned_data.get('requested_for_name') and not self.cleaned_data.get('requested_for'):
#             blood_request.requested_for = None
#             blood_request.unregistered_patient_name = self.cleaned_data.get('requested_for_name')
#         blood_request.blood_group = self.cleaned_data.get('blood_group')
#         if commit:
#             blood_request.save()
#         return blood_request


# class BloodStockRequestForm(forms.ModelForm):
#     username = forms.CharField(label='Username', max_length=150, required=False)
#     address = forms.CharField(label='Address', max_length=200, required=False)
#     requested_for = forms.ModelChoiceField(
#         queryset=None,
#         label="Request For (Optional)",
#         required=False,
#         empty_label="Self"
#     )

#     # For unregistered patient
#     requested_for_name = forms.CharField(label="Patient Name (Optional)", max_length=150, required=False)
#     blood_group_manual = forms.ChoiceField(label="Blood Group", choices=BLOOD_GROUP_CHOICES, required=True)

#     class Meta:
#         model = BloodRequest
#         fields = ['blood_group', 'units', 'requested_for']

#     def __init__(self, *args, **kwargs):
#         user = kwargs.pop('user', None)
#         super().__init__(*args, **kwargs)

#         # Populate username and address
#         if user and hasattr(user, 'account'):
#             self.fields['username'].initial = user.username
#             self.fields['address'].initial = user.account.address

#         # Populate queryset for other donors
#         if user:
#             self.fields['requested_for'].queryset = UserAccount.objects.exclude(pk=user.account.pk)

#         # Auto-fill manual blood group if requested_for selected
#         requested_for_id = self.data.get('requested_for') or getattr(self.instance, 'requested_for_id', None)
#         if requested_for_id:
#             try:
#                 requested_user = UserAccount.objects.get(pk=requested_for_id)
#                 self.fields['blood_group_manual'].initial = requested_user.blood_group
#             except UserAccount.DoesNotExist:
#                 self.fields['blood_group_manual'].initial = user.account.blood_group if user else ''
#         else:
#             self.fields['blood_group_manual'].initial = user.account.blood_group if user else ''

#     def clean(self):
#         cleaned_data = super().clean()
#         requested_for = cleaned_data.get('requested_for')
#         manual_bg = cleaned_data.get('blood_group_manual')
#         requested_name = cleaned_data.get('requested_for_name')

#         # Registered donor: check blood group match
#         if requested_for:
#             if manual_bg != requested_for.blood_group:
#                 raise forms.ValidationError(
#                     f"The selected blood group ({manual_bg}) does not match {requested_for.user.username}'s blood group ({requested_for.blood_group})."
#                 )
#             cleaned_data['blood_group'] = requested_for.blood_group
#         # Unregistered patient: manual_bg required
#         elif requested_name:
#             if not manual_bg:
#                 raise forms.ValidationError("Please select a blood group for the unregistered patient.")
#             cleaned_data['blood_group'] = manual_bg
#         # Self request: manual_bg required
#         else:
#             if not manual_bg:
#                 raise forms.ValidationError("Blood group is required.")
#             cleaned_data['blood_group'] = manual_bg

#         return cleaned_data

#     def save(self, commit=True):
#         blood_request = super().save(commit=False)
#         # If stock requested, requested_donor is None
#         if blood_request.stock_requested:
#             blood_request.requested_donor = None
#         # Handle unregistered patient
#         if self.cleaned_data.get('requested_for_name') and not self.cleaned_data.get('requested_for'):
#             blood_request.requested_for = None
#             blood_request.unregistered_patient_name = self.cleaned_data.get('requested_for_name')
#         blood_request.blood_group = self.cleaned_data.get('blood_group')
#         if commit:
#             blood_request.save()
#         return blood_request




BLOOD_GROUP_CHOICES = [
    ('A+', 'A+'), ('A-', 'A-'),
    ('B+', 'B+'), ('B-', 'B-'),
    ('O+', 'O+'), ('O-', 'O-'),
    ('AB+', 'AB+'), ('AB-', 'AB-')
]

class BloodStockRequestForm(forms.ModelForm):
    username = forms.CharField(label='Username', max_length=150, required=False)
    address = forms.CharField(label='Address', max_length=200, required=False)
    # Only show Patients here
    requested_for = forms.ModelChoiceField(queryset=UserAccount.objects.none(), label="Request For (Optional)", required=False, empty_label="Self (You)")
    requested_for_name = forms.CharField(label="Unregistered Patient Name (Optional)", max_length=150, required=False)
    blood_group_manual = forms.ChoiceField(label="Blood Group", choices=BLOOD_GROUP_CHOICES, required=True)

    class Meta:
        model = BloodRequest
        fields = ['units', 'requested_for']  # blood_group is set from cleaned data

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        if user and hasattr(user, 'account'):
            self.fields['username'].initial = user.username
            self.fields['address'].initial = user.account.address

        # show only Patients in dropdown
        if user:
            self.fields['requested_for'].queryset = UserAccount.objects.filter(user_type='Patient')

        # initial blood_group_manual default to current user's BG (helpful for self-request)
        if user and hasattr(user, 'account') and user.account.blood_group:
            self.fields['blood_group_manual'].initial = user.account.blood_group

    def clean(self):
        cleaned_data = super().clean()
        requested_for = cleaned_data.get('requested_for')
        requested_name = cleaned_data.get('requested_for_name')
        manual_bg = cleaned_data.get('blood_group_manual')

        # If requesting for a registered patient:
        if requested_for:
            # Check mismatch: user might have manually changed the BG dropdown (we want to block wrong)
            if manual_bg and manual_bg != requested_for.blood_group:
                raise forms.ValidationError(
                    f"The selected blood group ({manual_bg}) does not match {requested_for.user.username}'s blood group ({requested_for.blood_group})."
                )
            # set final blood_group = patient's stored blood group (server side truth)
            cleaned_data['blood_group'] = requested_for.blood_group

        # If unregistered patient provided:
        elif requested_name:
            if not manual_bg:
                raise forms.ValidationError("Please select a blood group for the unregistered patient.")
            cleaned_data['blood_group'] = manual_bg

        # Self-request (no requested_for, no requested_name)
        else:
            if not manual_bg:
                raise forms.ValidationError("Blood group is required.")
            cleaned_data['blood_group'] = manual_bg

        return cleaned_data

    def save(self, commit=True):
        br = super().save(commit=False)
        # mark as stock request (controller code sets it, but safe here)
        br.stock_requested = True
        br.requested_donor = None
        # handle unregistered name
        if self.cleaned_data.get('requested_for_name') and not self.cleaned_data.get('requested_for'):
            br.unregistered_patient_name = self.cleaned_data.get('requested_for_name')
            br.requested_for = None
        br.blood_group = self.cleaned_data.get('blood_group')
        if commit:
            br.save()
        return br
















# class BloodStockRequestForm(forms.ModelForm):
#     username = forms.CharField(label='Username', max_length=150, required=False)
#     address = forms.CharField(label='Address', max_length=200, required=False)
#     requested_for = forms.ModelChoiceField(
#         queryset=None,
#         label="Request For (Optional)",
#         required=False,
#         empty_label="Self"
#     )
    
#     requested_for_name = forms.CharField(label="Patient Name (Optional)", max_length=150, required=False)
#     blood_group_manual = forms.ChoiceField(label="Blood Group (Optional)", choices=BLOOD_GROUP_CHOICES, required=False)

#     class Meta:
#         model = BloodRequest
#         fields = ['blood_group', 'units', 'requested_for']

#     def __init__(self, *args, **kwargs):
#         user = kwargs.pop('user', None)
#         super().__init__(*args, **kwargs)

#         # Auto-fill username and address
#         if user and hasattr(user, 'account'):
#             self.fields['username'].initial = user.username
#             self.fields['address'].initial = user.account.address

#         if user:
#             self.fields['requested_for'].queryset = UserAccount.objects.exclude(pk=user.account.pk)

#         # Auto-fill blood_group_manual for registered donor
#         requested_for_id = self.data.get('requested_for') or getattr(self.instance, 'requested_for_id', None)
#         if requested_for_id:
#             try:
#                 requested_user = UserAccount.objects.get(pk=requested_for_id)
#                 self.fields['blood_group_manual'].initial = requested_user.blood_group
#                 self.fields['blood_group_manual'].disabled = True   # readonly
#             except UserAccount.DoesNotExist:
#                 self.fields['blood_group_manual'].initial = user.account.blood_group
#                 self.fields['blood_group_manual'].disabled = False
#         else:
#             # self or unregistered patient
#             self.fields['blood_group_manual'].initial = user.account.blood_group if user else ''
#             self.fields['blood_group_manual'].disabled = False

#     def clean(self):
#         cleaned_data = super().clean()
#         requested_for = cleaned_data.get('requested_for')
#         requested_name = cleaned_data.get('requested_for_name')
#         manual_bg = cleaned_data.get('blood_group_manual')

#         # Registered donor blood group check
#         if requested_for:
#              # manual_bg দেওয়া আছে এবং match না হলে error
#                  if manual_bg and manual_bg != requested_for.blood_group:
#                       raise forms.ValidationError(
#                        f"The selected blood group ({manual_bg}) does not match {requested_for.user.username}'s blood group ({requested_for.blood_group})"
#                       )
#                  cleaned_data['blood_group'] = requested_for.blood_group
#         elif requested_name:
#             if not manual_bg:
#                 raise forms.ValidationError("Please select a blood group for the unregistered patient.")
#             cleaned_data['blood_group'] = manual_bg
#         else:
#             if not manual_bg:
#                 raise forms.ValidationError("Blood group is required.")
#             cleaned_data['blood_group'] = manual_bg

#         return cleaned_data

#     def save(self, commit=True):
#         blood_request = super().save(commit=False)
#         if blood_request.stock_requested:
#             blood_request.requested_donor = None
#         if self.cleaned_data.get('requested_for_name') and not self.cleaned_data.get('requested_for'):
#             blood_request.requested_for = None
#             blood_request.unregistered_patient_name = self.cleaned_data.get('requested_for_name')
#         blood_request.blood_group = self.cleaned_data.get('blood_group')
#         if commit:
#             blood_request.save()
#         return blood_request

# class BloodRequestForm(forms.ModelForm):
#     class Meta:
#         model = BloodRequest
#         fields = ['blood_group', 'units', 'requested_donor']

#     def __init__(self, *args, **kwargs):
#         # Pop the user from kwargs to access the logged-in user
#         user = kwargs.pop('user', None)
#         super().__init__(*args, **kwargs)

#         # Prepopulate the form with user's details
#         if user:
#             # Set the initial value for the blood_group from the user's account
#             self.fields['blood_group'].initial = user.account.blood_group

#              # Filter and show only eligible donors who are available
#             eligible_donors = UserAccount.objects.filter(is_available=True)
#             eligible_donors = [donor for donor in eligible_donors if donor.can_donate()]

#             # Debugging: Log eligible donors to check
#             print(f"Eligible Donors: {[donor.user.username for donor in eligible_donors]}")

#             # Assign the eligible donors to the requested_donor field
#             self.fields['requested_donor'].queryset = UserAccount.objects.filter(id__in=[donor.id for donor in eligible_donors])

#             # Add the name and address fields, set them as disabled (readonly)
#             self.fields['name'] = forms.CharField(initial=user.username, disabled=True)
#             self.fields['address'] = forms.CharField(initial=user.account.address, disabled=True)



COMPATIBLE_BLOOD = {
    'A+': ['A+', 'A-', 'O+', 'O-'],
    'A-': ['A-', 'O-'],
    'B+': ['B+', 'B-', 'O+', 'O-'],
    'B-': ['B-', 'O-'],
    'AB+': ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'],
    'AB-': ['A-', 'B-', 'AB-', 'O-'],
    'O+': ['O+', 'O-'],
    'O-': ['O-']
}









# class BloodRequestForm(forms.ModelForm):
#     name = forms.CharField(disabled=True)
#     address = forms.CharField(disabled=True)

#     class Meta:
#         model = BloodRequest
#         fields = ['blood_group', 'units', 'requested_donor']

#     def __init__(self, *args, **kwargs):
#         user = kwargs.pop('user', None)
#         super().__init__(*args, **kwargs)

#         if user:
#             # Prepopulate blood group from the user's account
            
#            # Prepopulate blood group from the user's account
#             self.fields['blood_group'].initial = user.account.blood_group

#             # Make blood_group read-only instead of disabled
#             self.fields['blood_group'].widget.attrs['readonly'] = True
#              # Filter eligible donors based on availability and donation rules
#             # eligible_donors = UserAccount.objects.filter(is_available=True, user_type='Donor')
#             eligible_donors = UserAccount.objects.filter(is_available=True, user_type='Donor').exclude(id=user.account.id)
#             eligible_donors = [donor for donor in eligible_donors if donor.can_donate()]

#             # Debugging: Log eligible donors
#             print(f"Eligible Donors: {[donor.user.username for donor in eligible_donors]}")

#             # Set eligible donors as queryset for requested_donor field
#             self.fields['requested_donor'].queryset = UserAccount.objects.filter(
#             id__in=[donor.id for donor in eligible_donors]
#             )
#             # Prepopulate name and address fields
#             self.fields['name'].initial = user.username
#             self.fields['address'].initial = user.account.address




class BloodRequestForm(forms.ModelForm):
    name = forms.CharField(disabled=True)
    address = forms.CharField(disabled=True)

    class Meta:
        model = BloodRequest
        fields = ['blood_group', 'units', 'requested_donor']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        if user:
            user_blood = user.account.blood_group

            # Prepopulate blood group
            self.fields['blood_group'].initial = user_blood
            self.fields['blood_group'].widget.attrs['readonly'] = True

            # --- Step 1: Blood compatibility logic ---
            compatibility = {
                'A+': ['A+', 'A-', 'O+', 'O-'],
                'A-': ['A-', 'O-'],
                'B+': ['B+', 'B-', 'O+', 'O-'],
                'B-': ['B-', 'O-'],
                'AB+': ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-'],  # universal receiver
                'AB-': ['A-', 'B-', 'AB-', 'O-'],
                'O+': ['O+', 'O-'],
                'O-': ['O-']
            }

            allowed_blood_groups = compatibility.get(user_blood, [])

            # --- Step 2: Filter eligible donors ---
            eligible_donors = UserAccount.objects.filter(
                is_available=True,
                user_type='Donor',
                blood_group__in=allowed_blood_groups  
            ).exclude(id=user.account.id)

            # Optional: further check can_donate()
            eligible_donors = [donor for donor in eligible_donors if donor.can_donate()]

            # --- Step 3: Apply queryset ---
            self.fields['requested_donor'].queryset = UserAccount.objects.filter(
                id__in=[donor.id for donor in eligible_donors]
            )

            # --- Step 4: Prepopulate name & address ---
            self.fields['name'].initial = user.username
            self.fields['address'].initial = user.account.address

            # Debugging
            print(f"User blood group: {user_blood}")
            print(f"Allowed donor groups: {allowed_blood_groups}")
            print(f"Eligible donors: {[d.user.username for d in eligible_donors]}")




















# class EditUserProfileForm(UserChangeForm):
#     password = None  # Do not allow password change via this form

#     # birth_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))
#     age = forms.IntegerField(label="Age", widget=forms.NumberInput(attrs={'class': 'input'}))
#     address = forms.CharField(max_length=200, required=False)
#     profile_image = forms.ImageField(required=False)
#     user_type = forms.ChoiceField(choices=UserAccount.USER_TYPES, required=False)

#     class Meta:
#         model = User  # This handles the User model fields
#         fields = ['username', 'first_name', 'last_name', 'email']

#     def __init__(self, *args, **kwargs):
#         super().__init__(*args, **kwargs)
#         if self.instance and hasattr(self.instance, 'account'):
#             # Prepopulate fields from UserAccount model if they exist
#             self.fields['age'].initial = self.instance.account.age
#             self.fields['address'].initial = self.instance.account.address
#             self.fields['profile_image'].initial = self.instance.account.profile_image
#             self.fields['user_type'].initial = self.instance.account.user_type


class EditUserProfileForm(UserChangeForm):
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



class DonorReviewForm(forms.ModelForm):
    class Meta:
        model = DonorReview
        fields = ['review_text', 'rating']
        widgets = {
            'review_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'rating': forms.Select(attrs={'class': 'form-control'}),
        }