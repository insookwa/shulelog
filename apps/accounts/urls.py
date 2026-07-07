from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    path("login/", views.ShuleLoginView.as_view(), name="login"),
    path("logout/", views.ShuleLogoutView.as_view(), name="logout"),
    path("password/change/", views.force_password_change, name="force_password_change"),
]
