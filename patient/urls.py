from django.urls import path
from . import views


urlpatterns = [
    path('request/', views.request_blood, name='request_blood_patient'),
    path('dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('blood_stock/', views.Blood_Stock, name='blood_stock_patient'),
    path('blood_stock_admin/', views.Blood_Stock_Admin, name='blood_stock_admin'),
    path('admin/approve-request/<int:request_id>/', views.approve_request, name='approve_request'),
    path('admin/reject-request/<int:request_id>/', views.reject_request, name='reject_request'),

    # path('admin/revert_request_to_pending/<int:request_id>/', views.revert_request_to_pending, name='revert_request_to_pending'),
    path('patient/request_from_donor/', views.request_from_patient, name='request_from_donor'),
    path('revert_to_pending/<int:request_id>/', views.revert_request_to_pending, name='revert_request_to_pending'),
     path('request_history', views.approve_reject_history, name='request_history'),

    path('review_submit/', views.review_submit, name='review_submit'),
    path('profile/', views.PatientProfileView.as_view(), name='Patient_profile'),
    path('profile/edit/', views.PatientEditUserProfileView.as_view(), name='profile_edit'),
    path('patient/edit_pass', views.PatientEditPasswordView.as_view(), name='edit_pass'),
]


    
    
   


