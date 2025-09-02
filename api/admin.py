# api/admin.py
from django.contrib import admin
from .models import SubscriptionPlan, Testimonial, Blog, BlogSection

@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ['plan_name', 'base_monthly_price', 'base_annual_price', 'discount_percent']
    search_fields = ['plan_name']
    list_filter = ['discount_percent']

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['person_name', 'type', 'star_rating', 'person_designation']
    list_filter = ['type', 'star_rating']
    search_fields = ['person_name', 'description']

class BlogSectionInline(admin.TabularInline):
    model = BlogSection
    extra = 1

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['title', 'type', 'created_at']
    list_filter = ['type', 'created_at']
    search_fields = ['title', 'description', 'tags']
    inlines = [BlogSectionInline]
