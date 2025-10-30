from django.urls import path
from . import views

urlpatterns = [
    path('donate-blood/', views.blood_donation, name='blooddonation'),
    path('donor_dashboard/', views.donor_dashboard, name='donor_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('approve-donation/<int:donation_id>/', views.approve_donation, name='approve_donation'),
    path('reject-donation/<int:donation_id>/', views.reject_donation, name='reject_donation'),
    path('blood-stock/', views.blood_stock, name='blood_stock'),

    path('all_donations/', views.all_donations, name='all_donations'),
    #  path('request_blood/', views.request_blood, name='request_blood'),

    path('request_blood/', views.request_blood_from_stock, name='request_blood'),
     path('get_blood_group/<int:user_id>/', views.get_blood_group, name='get_blood_group'),
    path('approve_request/<int:request_id>/', views.approve_blood_request, name='approve_blood_request'),
    #path('blood_request', views.blood_request_admin, name='blood_request'),
    path('reject_blood_request/<int:request_id>/', views.reject_blood_request, name='reject_blood_request'),
   
    path('requested_blood', views.request_blood, name='requested_blood'),
       path('donor_requests/', views.donor_requests_admin, name='donor_requests_admin'),
    path('donor-requests/', views.donor_requests, name='donor_requests'),
    path('handle-request/<int:request_id>/<str:action>/', views.handle_request, name='handle_request'),
    path('profile/', views.DonorProfileView.as_view(), name='profile'),
    path('profile/edit/', views.EditUserProfileView.as_view(), name='edit_profile'),
    path('pass_edit', views.EditPasswordView.as_view(), name='pass_edit'),
    path('submit-review/', views.submit_review, name='submit_review'),
]

