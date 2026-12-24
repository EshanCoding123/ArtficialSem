from django.urls import path
from . import views

app_name = "tutor"  # Optional namespace

urlpatterns = [
    path("responses/", views.analyze_step, name="responses"),
]