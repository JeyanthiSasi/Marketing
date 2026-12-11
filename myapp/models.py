from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('seller','Seller'),
        ('customer','Customer'),
        ('admin','Admin')
    )
    role = models.CharField(max_length=20,choices=ROLE_CHOICES)




class Seller(models.Model):
    user = models.OneToOneField(CustomUser,related_name="sellers",on_delete=models.CASCADE)
    shop_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    description = models.TextField()
    
    

class Customer(models.Model): 
    user = models.OneToOneField(CustomUser,related_name="customers",on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=100)
    
    
    
class Product(models.Model):
    seller = models.ForeignKey(Seller,related_name="products",on_delete=models.CASCADE)  
    # customer = models.ForeignKey(Customer,related_name="products",on_delete=models.CASCADE)
    product_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    stock = models.IntegerField()
    image = models.ImageField(upload_to="products/",blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    
    
class Order(models.Model):
    customer = models.ForeignKey(Customer,related_name="orders",on_delete=models.CASCADE,null=True, blank=True)
    seller = models.ForeignKey(Seller,related_name="orders",on_delete=models.CASCADE,null=True,blank=True)
    product = models.ForeignKey(Product,related_name="orders",on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=10,decimal_places=2)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=30,default="Pending")
    
    

class MarketingCampaign(models.Model):
    seller = models.ForeignKey(Seller,related_name="campaigns",on_delete=models.CASCADE)
    campaign_name = models.CharField(max_length=100)
    platform = models.CharField(max_length=50,choices=[
        ('Instagram','Instagram'),
        ('Facebook','Facebook'),
        ('Pinterest','Pinterest')
    ])
    caption = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=30,default="Scheduled")
    created_at = models.DateTimeField(auto_now_add=True)
    
    
class SocialMediaPost(models.Model):
    campaign = models.ForeignKey(MarketingCampaign,related_name="post",on_delete=models.CASCADE)
    post_content = models.TextField()
    platform = models.CharField(max_length=50)
    scheduled_date = models.DateTimeField()
    post_status = models.CharField(max_length=50,default="Scheduled")
    likes = models.IntegerField(default=0)
    comments = models.IntegerField(default=0)     
    
    