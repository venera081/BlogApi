from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.PostListCreateAPIView.as_view()),
    path('posts/<int:id>/', views.PostRetrieveUpdatedestroyAPIView.as_view()),
    path('posts/<int:id>/comments/', views.CommentListCreateAPIView.as_view())
]