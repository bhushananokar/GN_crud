# api/serializers.py
from rest_framework import serializers
from .models import SubscriptionPlan, Testimonial, Blog, BlogSection

class SubscriptionPlanSerializer(serializers.ModelSerializer):
    base_annual_monthly_price = serializers.ReadOnlyField()
    discounted_monthly_price = serializers.ReadOnlyField()
    discounted_annual_price = serializers.ReadOnlyField()
    discounted_annual_monthly_price = serializers.ReadOnlyField()

    class Meta:
        model = SubscriptionPlan
        fields = [
            'id', 'plan_name', 'features', 'base_monthly_price', 
            'base_annual_price', 'base_annual_monthly_price', 
            'discount_percent', 'discounted_monthly_price', 
            'discounted_annual_price', 'discounted_annual_monthly_price',
            'created_at', 'updated_at'
        ]

class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = [
            'id', 'type', 'person_name', 'person_image', 
            'star_rating', 'description', 'person_designation',
            'created_at', 'updated_at'
        ]

class BlogSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogSection
        fields = ['id', 'heading', 'description', 'images', 'order']

class BlogSerializer(serializers.ModelSerializer):
    sections = BlogSectionSerializer(many=True, read_only=True)

    class Meta:
        model = Blog
        fields = [
            'id', 'type', 'title', 'description', 'hero_image', 
            'tags', 'meta_title', 'meta_description', 'sections',
            'created_at', 'updated_at'
        ]

class BlogCreateUpdateSerializer(serializers.ModelSerializer):
    sections = BlogSectionSerializer(many=True, required=False)

    class Meta:
        model = Blog
        fields = [
            'id', 'type', 'title', 'description', 'hero_image', 
            'tags', 'meta_title', 'meta_description', 'sections'
        ]

    def create(self, validated_data):
        sections_data = validated_data.pop('sections', [])
        blog = Blog.objects.create(**validated_data)
        
        for section_data in sections_data:
            BlogSection.objects.create(blog=blog, **section_data)
        
        return blog

    def update(self, instance, validated_data):
        sections_data = validated_data.pop('sections', [])
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if sections_data:
            instance.sections.all().delete()
            for section_data in sections_data:
                BlogSection.objects.create(blog=instance, **section_data)

        return instance