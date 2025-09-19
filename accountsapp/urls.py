from django.urls import path

from accountsapp.views import SignupPageView

urlpatterns = [
    path("singup/", SignupPageView.as_view(), name="signup"),
]
