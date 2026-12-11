from django.contrib import admin

from .models import *

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ["id","username","role"]
    search_fields = ["username","email"]


@admin.register(Seller)
class CustomSellerAdmin(admin.ModelAdmin):
    list_display = ["id","user","shop_name","phone","address","description"]


@admin.register(Customer)
class CustomCustomerAdmin(admin.ModelAdmin):
    list_display = ["id","user","phone","address","city"]


@admin.register(Product)
class CustomProductAdmin(admin.ModelAdmin):
    list_display = ["id","seller","product_name","category","description","price","stock","created_at"]       
    
    
    
@admin.register(Order)
class CustomOrderAdmin(admin.ModelAdmin):
    list_display = ["id","customer","product","quantity","total_price","order_date","status"]
    
    
@admin.register(MarketingCampaign)
class CustomMarketingCampaign(admin.ModelAdmin):
    list_display = ["id","seller","campaign_name","platform","caption","start_date","end_date","status","created_at"]    
        
        
@admin.register(SocialMediaPost)  
class CustomSocialMediaPost(admin.ModelAdmin):
    list_display = ["id","campaign","post_content","platform","scheduled_date","post_status","likes","comments"]      