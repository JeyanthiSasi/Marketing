from rest_framework import serializers
from .models import *

class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'password', 'role'] 
        extra_kwargs = {
            'password': {'write_only': True}
        }

class SellerPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seller
        fields = "__all__"
        
        
class SellerGetSerializer(serializers.ModelSerializer):

    class Meta:
        model = Seller
        fields = "__all__"
        depth=1
        
        
                
class CustomerPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = "__all__"
        
class CustomerGetSerializer(serializers.ModelSerializer):

    class Meta:
        model = Customer
        fields = "__all__"  
        depth=1 
        
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"
        depth = 1        
        

class ProductPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product   
        fields = "__all__"

class ProductGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"
        depth = 1
        
class OrderSerializer(serializers.ModelSerializer):

    class Meta:
        model = Order
        fields = "__all__"
        depth = 1 
 
class OrderPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"
        
class OrderGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"
        depth = 1
        
        
class MarketingCampaignPostSerializer(serializers.ModelSerializer):
    class Meta:
        model =  MarketingCampaign
        fields = "__all__"
                                                          
class MarketingCampaignGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = MarketingCampaign
        fields = "__all__"
        depth = 1
 
class SocialMediaPostPostSerializer(serializers.ModelSerializer):
    class Meta:
        model  = SocialMediaPost
        fields = "__all__"

class SocialMediaPostGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialMediaPost
        fields = "__all__"
        depth = 1                              
        
from rest_framework import serializers
from .models import CustomUser
from django.contrib.auth import authenticate

class SignupSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'password', 'role']

    def create(self, validated_data):

        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            role=validated_data['role']
        )

        return user

class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):

        user = authenticate(
            username=data['username'],
            password=data['password']
        )

        if user is None:
            raise serializers.ValidationError("Invalid username or password")

        data['user'] = user

        return data