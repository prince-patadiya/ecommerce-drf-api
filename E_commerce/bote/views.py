from django.shortcuts import render
from .models import Category, Product, Order, OrderItem
from .serializers import CategorySerializer, ProductSerializer, OrderSerializer, RegisterSerializer
from rest_framework import viewsets, filters
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from .permissions import IsAdminOrReadOnly
from django.db.models import Sum, Count

class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message" : "User is Created"}, status=201)
        return Response(serializer.errors, status=400)

class CategoryView(viewsets.ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        return Category.objects.all()

class ProductView(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = filters.SearchFilter, filters.OrderingFilter
    search_fields = ['name', 'description', 'category__name']
    ordering_fields = ['price', 'stock']

    def get_queryset(self):
        return Product.objects.select_related('category').filter(is_active=True)


class OrderView(viewsets.ModelViewSet):
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items__product').order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)



class OrderSummaryView(APIView):

    def get(self, request):
        summary = Order.objects.filter(user=request.user).aggregate(total_orders=Count('id'), total_spent= Sum('total_amount'))
        total_orders = summary['total_orders'] or 0
        total_spent = summary['total_spent'] or 0
        return Response({'total_orders':total_orders, 'total_spent':total_spent})
    
            
