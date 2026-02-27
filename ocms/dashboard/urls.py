from django.urls import path
from .views import AdminDashboardView

urlpatterns = [
    path('stats/', AdminDashboardView.as_view()),
]