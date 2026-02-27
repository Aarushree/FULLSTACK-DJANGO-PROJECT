from django.urls import path
from .views import CreateReviewView, MyReviewsView

urlpatterns = [
    path('add/', CreateReviewView.as_view()),
    path('my/', MyReviewsView.as_view()),
]