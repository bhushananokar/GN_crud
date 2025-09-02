from rest_framework import generics, permissions, status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db.models import Q
from .models import SubscriptionPlan, Testimonial, Blog
from .serializers import (
    SubscriptionPlanSerializer, TestimonialSerializer, 
    BlogSerializer, BlogCreateUpdateSerializer
)
from .pagination import CustomPagination
from .utils import success_response, error_response

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.is_staff

class SubscriptionPlanListCreateView(generics.ListCreateAPIView):
    queryset = SubscriptionPlan.objects.all()
    serializer_class = SubscriptionPlanSerializer
    permission_classes = [IsAdminOrReadOnly]
    pagination_class = CustomPagination
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['plan_name', 'features']
    ordering_fields = ['plan_name', 'created_at', 'base_monthly_price']
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.query_params.get('search', '')
        if search:
            queryset = queryset.filter(
                Q(plan_name__icontains=search) | 
                Q(features__icontains=search)
            )
        return queryset

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            paginated_response = self.get_paginated_response(serializer.data)
            
            # Add filters and sorting info
            paginated_response.data['data']['filters'] = {
                'search': request.query_params.get('search', ''),
                'sortBy': request.query_params.get('ordering', 'created_at'),
            }
            paginated_response.data['data']['sorting'] = {
                'sortBy': request.query_params.get('ordering', 'created_at'),
                'availableOptions': {
                    'plan_name': 'Plan Name',
                    'created_at': 'Created Date',
                    'base_monthly_price': 'Monthly Price'
                }
            }
            return paginated_response
        
        serializer = self.get_serializer(queryset, many=True)
        return success_response(serializer.data)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(
                None, 
                "Subscription plan created successfully", 
                status.HTTP_201_CREATED
            )
        return error_response("Validation failed", serializer.errors)

class SubscriptionPlanDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SubscriptionPlan.objects.all()
    serializer_class = SubscriptionPlanSerializer
    permission_classes = [IsAdminOrReadOnly]

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return success_response(serializer.data)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return success_response(
                None, 
                "Subscription plan updated successfully"
            )
        return error_response("Validation failed", serializer.errors)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return success_response(None, "Subscription plan deleted successfully", status.HTTP_204_NO_CONTENT)

class TestimonialListCreateView(generics.ListCreateAPIView):
    serializer_class = TestimonialSerializer
    permission_classes = [IsAdminOrReadOnly]
    pagination_class = CustomPagination
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['type']
    search_fields = ['person_name', 'description', 'person_designation']
    ordering_fields = ['person_name', 'created_at', 'star_rating']
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = Testimonial.objects.all()
        testimonial_type = self.request.query_params.get('type')
        search = self.request.query_params.get('search', '')
        
        if testimonial_type:
            queryset = queryset.filter(type=testimonial_type)
        if search:
            queryset = queryset.filter(
                Q(person_name__icontains=search) |
                Q(description__icontains=search) |
                Q(person_designation__icontains=search)
            )
        return queryset

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            paginated_response = self.get_paginated_response(serializer.data)
            
            # Add filters and sorting info
            paginated_response.data['data']['filters'] = {
                'search': request.query_params.get('search', ''),
                'type': request.query_params.get('type', ''),
                'sortBy': request.query_params.get('ordering', 'created_at'),
            }
            paginated_response.data['data']['sorting'] = {
                'sortBy': request.query_params.get('ordering', 'created_at'),
                'availableOptions': {
                    'person_name': 'Person Name',
                    'created_at': 'Created Date',
                    'star_rating': 'Star Rating'
                }
            }
            return paginated_response
        
        serializer = self.get_serializer(queryset, many=True)
        return success_response(serializer.data)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(
                None, 
                "Testimonial created successfully", 
                status.HTTP_201_CREATED
            )
        return error_response("Validation failed", serializer.errors)

class TestimonialDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer
    permission_classes = [IsAdminOrReadOnly]

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return success_response(serializer.data)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return success_response(
                None, 
                "Testimonial updated successfully"
            )
        return error_response("Validation failed", serializer.errors)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return success_response(None, "Testimonial deleted successfully", status.HTTP_204_NO_CONTENT)

class BlogListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAdminOrReadOnly]
    pagination_class = CustomPagination
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['type']
    search_fields = ['title', 'description', 'tags']
    ordering_fields = ['title', 'created_at']
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = Blog.objects.all()
        blog_type = self.request.query_params.get('type')
        search = self.request.query_params.get('search', '')
        limit = self.request.query_params.get('blogs_limit')
        
        if blog_type:
            queryset = queryset.filter(type=blog_type)
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(tags__icontains=search)
            )
        if limit:
            try:
                limit = int(limit)
                queryset = queryset[:limit]
            except ValueError:
                pass
                
        return queryset

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BlogCreateUpdateSerializer
        return BlogSerializer

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        
        # Handle blogs_limit parameter separately (no pagination)
        if request.query_params.get('blogs_limit'):
            serializer = self.get_serializer(queryset, many=True)
            return success_response({
                'results': serializer.data,
                'totalItems': len(serializer.data)
            })
        
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            paginated_response = self.get_paginated_response(serializer.data)
            
            # Add filters and sorting info
            paginated_response.data['data']['filters'] = {
                'search': request.query_params.get('search', ''),
                'type': request.query_params.get('type', ''),
                'sortBy': request.query_params.get('ordering', 'created_at'),
            }
            paginated_response.data['data']['sorting'] = {
                'sortBy': request.query_params.get('ordering', 'created_at'),
                'availableOptions': {
                    'title': 'Title',
                    'created_at': 'Created Date'
                }
            }
            return paginated_response
        
        serializer = self.get_serializer(queryset, many=True)
        return success_response(serializer.data)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(
                None, 
                "Blog created successfully", 
                status.HTTP_201_CREATED
            )
        return error_response("Validation failed", serializer.errors)

class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Blog.objects.all()
    permission_classes = [IsAdminOrReadOnly]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return BlogCreateUpdateSerializer
        return BlogSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return success_response(serializer.data)

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return success_response(
                None, 
                "Blog updated successfully"
            )
        return error_response("Validation failed", serializer.errors)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return success_response(None, "Blog deleted successfully", status.HTTP_204_NO_CONTENT)