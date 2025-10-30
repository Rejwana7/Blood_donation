from django.urls import path,include
from .import views
from .views import RegisterView,UserLoginView
# from .views import UserRegistrationView

# urlpatterns = [
   
#     path('register/',UserRegistrationView.as_view(), name='register'),
#     # path('register/',views.register, name='register'),
# ]


# urls.py



urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    # Add other URL patterns as needed (e.g., login, dashboard)
    path('login/',UserLoginView.as_view(),name="login"),
    # path('logout/',UserLogoutView.as_view(),name="logout"),
    path('logout/',views.user_logout,name="logout"),
]

