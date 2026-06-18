from django.urls import path
from . import views

urlpatterns = [
    path("", views.UserListCreateAPIView.as_view(), name="user-list-api"),
    
    path("<int:id>/", views.UserDetailAPIView.as_view(), name="user-detail-api"),
]