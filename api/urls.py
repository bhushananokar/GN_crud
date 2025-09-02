from django.urls import path
from . import views

urlpatterns = [
    path('subscription-plans/', views.SubscriptionPlanListCreateView.as_view(), name='subscription-plan-list'),
    path('subscription-plans/<int:pk>/', views.SubscriptionPlanDetailView.as_view(), name='subscription-plan-detail'),
    path('testimonials/', views.TestimonialListCreateView.as_view(), name='testimonial-list'),
    path('testimonials/<int:pk>/', views.TestimonialDetailView.as_view(), name='testimonial-detail'),
    path('blogs/', views.BlogListCreateView.as_view(), name='blog-list'),
    path('blogs/<int:pk>/', views.BlogDetailView.as_view(), name='blog-detail'),
]
