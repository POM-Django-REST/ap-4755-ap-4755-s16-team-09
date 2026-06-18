from django.urls import path
from . import views

urlpatterns = [
    path("", views.AuthorListCreateAPIView.as_view(), name="author-list-api"),
    
    path("<int:id>/", views.AuthorDetailAPIView.as_view(), name="author-detail-api"),
]