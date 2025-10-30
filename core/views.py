from django.shortcuts import render
from donor.models import DonorReview
from patient.models import PatientReview

# Create your views here.
def About_Us(request):
    reviews = DonorReview.objects.all()
    patient_reviews = PatientReview.objects.all()
    
    for review in reviews:
        review.stars = ['★'] * review.rating 

     # Add stars to patient reviews
    for review in patient_reviews:
        review.stars = ['★'] * review.rating    
    return render(request,'about_us.html',{'reviews': reviews,'patient_reviews': patient_reviews})



def Contact_Us(request):
    
    return render(request,'contact_us.html')