from django.urls import path

from . import views

urlpatterns = [
    path('', views.enrollment_list, name='enrollment_list'),
    path('add/', views.enrollment_add, name='enrollment_add'),
    path('<int:pk>/', views.enrollment_detail, name='enrollment_detail'),
    path("delete/<int:pk>/", views.enrollment_delete, name="enrollment_delete"),
]