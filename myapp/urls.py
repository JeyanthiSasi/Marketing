from django.urls import path
from django.contrib import admin
from .views import *
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

urlpatterns = [
    # SELLER
    path('seller/', SellerView.as_view()),
    path('seller/<int:seller_id>/', SellerSingleView.as_view()),

    # CUSTOMER
    path('customer/', CustomerView.as_view()),
    path('customer/<int:customer_id>/', CustomerSingleView.as_view()),

    # PRODUCT
    path('product/', ProductView.as_view()),
    path('product/<int:product_id>/', ProductSingleView.as_view()),

    # ORDER
    path('order/', OrderView.as_view()),
    path('order/<int:order_id>/', OrderSingleView.as_view()),

    # CAMPAIGN
     path('marketingcampaign/', MarketingCampaignView.as_view(), name='campaign'),
      path('marketingcampaign/<int:marketingcampaign_id>/', MarketingCampaignSingleView.as_view(), name='campaign_single'),
    

    # SOCIAL MEDIA
    path('socialmediapost/', SocialMediaPostView.as_view(), name='socialmedia'),
    path('socialmediapost/<int:socialmediapost_id>/', SocialMediaPostSingleView.as_view(), name='socialmedia_single'),
    
    path('signup/', SignupView.as_view()),
    path('login/', LoginView.as_view()),
    
     path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    
     path("sellerorder/<int:seller_id>/", SellerOrderView.as_view()),

    path("customerorder/<int:customer_id>/", CustomerOrderView.as_view()),

]
