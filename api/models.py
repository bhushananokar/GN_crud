from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class SubscriptionPlan(models.Model):
    plan_name = models.CharField(max_length=255, unique=True)
    features = models.JSONField(default=list)
    base_monthly_price = models.DecimalField(max_digits=10, decimal_places=2)
    base_annual_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percent = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        null=True, 
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def base_annual_monthly_price(self):
        return round(self.base_annual_price / 12, 2)

    @property
    def discounted_monthly_price(self):
        if self.discount_percent and self.discount_percent > 0:
            return round(self.base_monthly_price * (1 - self.discount_percent / 100), 2)
        return None

    @property
    def discounted_annual_price(self):
        if self.discount_percent and self.discount_percent > 0:
            return round(self.base_annual_price * (1 - self.discount_percent / 100), 2)
        return None

    @property
    def discounted_annual_monthly_price(self):
        if self.discounted_annual_price:
            return round(self.discounted_annual_price / 12, 2)
        return None

    def __str__(self):
        return self.plan_name

class Testimonial(models.Model):
    TYPE_CHOICES = [
        ('company', 'Company'),
        ('product', 'Product'),
    ]
    
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    person_name = models.CharField(max_length=255)
    person_image = models.URLField()
    star_rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    description = models.TextField()
    person_designation = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.person_name} - {self.type} ({self.star_rating}★)"

class Blog(models.Model):
    TYPE_CHOICES = [
        ('company', 'Company'),
        ('product', 'Product'),
    ]
    
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    title = models.CharField(max_length=255)
    description = models.TextField()
    hero_image = models.URLField()
    tags = models.JSONField(default=list)
    meta_title = models.CharField(max_length=255)
    meta_description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.type}"

class BlogSection(models.Model):
    blog = models.ForeignKey(Blog, related_name='sections', on_delete=models.CASCADE)
    heading = models.CharField(max_length=255)
    description = models.TextField()
    images = models.JSONField(default=list)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.blog.title} - {self.heading}"
