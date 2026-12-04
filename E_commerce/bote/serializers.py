from rest_framework import serializers
from .models import Category, Product, Order, OrderItem
from django.db import transaction
from django.contrib.auth.models import User


class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['username', 'password', 'email']
        extra_kwargs = {'password':{'write_only':True}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = '__all__'
        read_only_fields = ['id', 'created_at']

class ProductSerializer(serializers.ModelSerializer):
    category_detail = CategorySerializer(source = 'category', read_only = True)

    class Meta:
        model = Product
        fields = ('id', 'category', 'category_detail', 'name', 'description', 'price', 'stock', 'is_active', 'image')

    def validate_price(self, value):
        if value <=0:
            raise serializers.ValidationError("price is low plize check this")
        return value 
        

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.ReadOnlyField(source = 'product.name')

    class Meta:
        model = OrderItem
        fields = ('id', 'product', 'product_name', 'quantity', 'price')
        read_only_fields = ['id', 'price']

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError
        return value

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = ('id', 'user', 'total_amount', 'status', 'created_at', 'items')
        read_only_fields = ['id', 'user', 'total_amount', 'status', 'created_at']


    def create(self, validated_data):
        items_data = validated_data.pop('items')
        if len(items_data) == 0:
            raise serializers.ValidationError("Order Must have at least one item")

        with transaction.atomic():
          order = Order.objects.create(**validated_data)
          total = 0
          for item in items_data:
             product = Product.objects.select_for_update().get (id=item['product'].id)
             quantity = item['quantity']
             if product.stock < quantity:
                 raise serializers.ValidationError(f"Not enough stock for {product.name}")
             product.stock -= quantity
             product.save()

             OrderItem.objects.create(order=order, product=product, quantity=quantity, price=product.price)
             total += product.price * quantity
          order.total_amount = total
          order.save()
          return order 
        
         
 


