from django.urls import path

from . import views

app_name = "schools"

urlpatterns = [
    path("switch/<int:pk>/", views.switch_school, name="switch"),
    path("switch/clear/", views.clear_school, name="switch_clear"),
]
