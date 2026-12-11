from django.shortcuts import render
from django.http import HttpResponse

from rest_framework.views import APIView
from .serializers import *
from .models import *
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny

class CustomUserView(APIView):

    def get(self, request):
        users = CustomUser.objects.all()
        serializer = CustomUserSerializer(users, many=True)

        return Response({
            'data': serializer.data
        })

    def post(self, request):
        serializer = CustomUserSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({
                'message': 'User Registered Successfully',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)






class SellerView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        query_set = Seller.objects.all()
        serializer = SellerGetSerializer(query_set,many = True)
        return Response({
            "data": serializer.data
        })
    def post(self,request):
        serializer = SellerPostSerializer(data=request.data)   
        if serializer.is_valid():
            serializer.save() 
            return Response({
                "data":serializer.data,
                "msg":"Seller created successfully"
            },status=status.HTTP_201_CREATED)
        return Response({
                "error":serializer.errors,
                
            },status=status.HTTP_400_BAD_REQUEST)
        
class SellerSingleView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request,seller_id):
        try:
            seller = Seller.objects.get(user = seller_id)    
            serializer = SellerGetSerializer(seller)
            return Response({
                "data":serializer.data
            })
        except Seller.DoesNotExist:
            return Response({
                "error":"Seller not exist"
            },status=status.HTTP_404_NOT_FOUND)
    def put(self,request,seller_id):
        try:
            seller = Seller.objects.get(id=seller_id)
            serializer = SellerPostSerializer(data=request.data,instance=seller)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    "msg":"Seller Updated Successfully",
                    "data":serializer.data
                })
            return Response({
                    "error":serializer.errors
                },status=status.HTTP_400_BAD_REQUEST)        
        except Seller.DoesNotExist:
            return Response({
                "error":"Seller not Exist"
            },status=status.HTTP_404_NOT_FOUND)
    def delete(self,request,seller_id):
        try:
            seller = Seller.objects.get(id=seller_id)
            seller.delete()
            return Response({
                "msg":"Seller deleted successfully"
            })   
        except Seller.DoesNotExist:
            return Response({
                "error":"Seller Not Exist"
            },status=status.HTTP_404_NOT_FOUND)  
            
class CustomerView(APIView):
    # permission_classes = [IsAuthenticated]
    def get(self,request):
        query_set = Customer.objects.all()
        serializer = CustomerGetSerializer(query_set,many = True)   
        return Response({
            "data":serializer.data
        })   
    def post(self,request):
        serializer = CustomerPostSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "data":serializer.data,
                "msg":"Customer created Successfully"
            },status=status.HTTP_201_CREATED) 
        return Response({
            "error":serializer.errors
        },status=status.HTTP_400_BAD_REQUEST)    
        
class CustomerSingleView(APIView):
    permission_classes = [IsAuthenticated]   
    def get(self,request,customer_id):
        try:
            customer =  Customer.objects.get(user= customer_id)
            serializer = CustomerGetSerializer(customer)   
            return Response({
                "data":serializer.data
            })
        except Customer.DoesNotExist:
           return Response({
               "error":"Customer Not Exist"
           },status=status.HTTP_404_NOT_FOUND)
    def put(self,request,customer_id):
        try:
            customer = Customer.objects.get(id = customer_id)  
            serializer = CustomerPostSerializer(data=request.data,instance=customer)  
            if serializer.is_valid():
                serializer.save()
                return Response({
                    "msg":"Customer Updated Successfully",
                    "data":serializer.data
                })
            return Response({
                "error":serializer.errors
            },status=status.HTTP_400_BAD_REQUEST)  
        except Customer.DoesNotExist:
            return Response({
                "error":"Customer Not Exist"
            },status=status.HTTP_404_NOT_FOUND)
    def delete(self,request,customer_id):
        try:
            customer = Customer.objects.get(id = customer_id) 
            customer.delete()
            return Response({
                "msg":"Customer Deleted Successfully"
            })  
        except Customer.DoesNotExist:
            return Response({
                "error":"Customer Not Exist"
            },status=status.HTTP_404_NOT_FOUND)   



class ProductView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        query_set = Product.objects.all()
        if request.user.role == "seller":
            query_set = Product.objects.filter(
                seller__user=request.user
            )
        serializer =ProductGetSerializer(query_set,many = True,context={"request":request})
        return Response({
            "data":serializer.data
        })  
    def post(self,request):
        serializer = ProductPostSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "data":serializer.data,
                "msg":"Product added Successfully"
            },status=status.HTTP_201_CREATED)
        return Response({
            "error":serializer.errors
        },status=status.HTTP_400_BAD_REQUEST) 
         
        
class ProductSingleView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request,product_id): 
        try:
            product = Product.objects.get(id = product_id)  
            serializer = ProductGetSerializer(product)
            return Response({
                "data":serializer.data
            }) 
        except Product.DoesNotExist:
            return Response({
                "error":"Product not Exist"
            },status=status.HTTP_404_NOT_FOUND)  
    def put(self,request,product_id):
        try:
            product = Product.objects.get(id = product_id)
            serializer = ProductPostSerializer(data=request.data,instance=product)
            if serializer.is_valid():
              serializer.save()
              return Response({
                "msg":"Product Updated Successfully",
                "data":serializer.data
            })  
            return Response({
                "error":serializer.errors
            },status=status.HTTP_400_BAD_REQUEST)
        except Product.DoesNotExist:
            return Response({
                "error":"Product not exist"
            },status=status.HTTP_404_NOT_FOUND)
    def delete(self,request,product_id):
        try:
            product = Product.objects.get(id = product_id)
            product.delete()
            return Response({
                "msg":"Product Deleted Successfully"
            })
        except Product.DoesNotExist:
            return Response({
                "error":"Product not exist"
            },status=status.HTTP_404_NOT_FOUND)    
            
            
class OrderView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        query_set = Order.objects.all()   
        serializer = OrderGetSerializer(query_set,many = True)
        return Response({
            "data":serializer.data
        })    
    def post(self,request):
        serializer = OrderPostSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "data": serializer.data,
                "msg": "Order placed successfully"
            },status=status.HTTP_201_CREATED)  
        return Response({
            "error":serializer.errors
        },status=status.HTTP_400_BAD_REQUEST)
               
class OrderSingleView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request,order_id):
        try:
            order = Order.objects.get(id = order_id)
            serializer = OrderGetSerializer(order)
            return Response({
                "data":serializer.data
            })
        except Order.DoesNotExist:
            return Response({
                "error":"Order Not Exist"
            },status=status.HTTP_404_NOT_FOUND)
    def put(self,request,order_id):
        try:
            order = Order.objects.get(id=order_id)
            serializer = OrderPostSerializer(data=request.data,instance=order) 
            if serializer.is_valid():
                serializer.save()
                return Response({
                    "msg":"Order Updated Successfully",
                    "data":serializer.data
                })
            return Response({
                "error":serializer.errors
            },status=status.HTTP_400_BAD_REQUEST)
        except Order.DoesNotExist:
            return Response({
                "error":"Order Not Exist"
            },status=status.HTTP_404_NOT_FOUND)
    def delete(self,request,order_id):
        try:
            order = Order.objects.get(id=order_id)
            order.delete()
            return Response({
                "msg":"Order Deleted Successfully"
            })     
        except Order.DoesNotExist:
            return Response({
                "error":"Order not Exist"
            },status=status.HTTP_404_NOT_FOUND)
class SellerOrderView(APIView):

    def get(self, request, seller_id):

        orders = Order.objects.filter(seller=seller_id)

        serializer = OrderSerializer(orders, many=True)

        return Response({
            "data": serializer.data
        })


class CustomerOrderView(APIView):

    def get(self, request, customer_id):

        orders = Order.objects.filter(customer=customer_id)

        serializer = OrderSerializer(orders, many=True)

        return Response({
            "data": serializer.data
        })            
            
            
class MarketingCampaignView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        query_set = MarketingCampaign.objects.all()
        serializer = MarketingCampaignGetSerializer(query_set,many=True)
        return Response({
            "data":serializer.data
        })
    def post(self,request):
        serializer = MarketingCampaignPostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "data":serializer.data,
                "msg":"MarketingCampaign created Successfully"
            },status=status.HTTP_201_CREATED)
        return Response({
               "error":serializer.errors 
            })  

class MarketingCampaignSingleView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request,marketingcampaign_id):
        try:
             marketingcampaign = MarketingCampaign.objects.get(id=marketingcampaign_id)
             serializer = MarketingCampaignGetSerializer(marketingcampaign)
             return Response({
                 "data":serializer.data
             })
        except MarketingCampaign.DoesNotExist:
          return Response({
                "error":"Campaign not exist"
            },status=status.HTTP_404_NOT_FOUND)  
    def put(self,request,marketingcampaign_id):
        try:
            marketingcampaign = MarketingCampaign.objects.get(id=marketingcampaign_id)
            serializer = MarketingCampaignPostSerializer(data=request.data,instance=marketingcampaign)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    "data":serializer.data,
                    "msg":"MarketingCampaign Updated Successfully"
                })  
            return Response({
                "error":serializer.errors
            },status=status.HTTP_400_BAD_REQUEST)
        except MarketingCampaign.DoesNotExist:
            return Response({
                "error":"MarketingCampaign Not Exist"
            },status=status.HTTP_404_NOT_FOUND)
                       
    def delete(self,request,marketingcampaign_id):
        try:
            marketingcampaign = MarketingCampaign.objects.get(id=marketingcampaign_id)
            marketingcampaign.delete()
            return Response({
                "msg":"MarketingCampaign deleted Successfully"
            })  
        except MarketingCampaign.DoesNotExist:
            return Response({
                "error":"MarketingCampaign not Exist"
            },status=status.HTTP_404_NOT_FOUND)    
            
            

class SocialMediaPostView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        query_set = SocialMediaPost.objects.all()
        serializer = SocialMediaPostGetSerializer(query_set,many=True)
        return Response({
            "data":serializer.data
        })            
    def post(self,request):
        serializer = SocialMediaPostPostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "data":serializer.data,
                "msg": "Social media post scheduled successfully"
            },status=status.HTTP_201_CREATED)
        return Response({
            "error":serializer.errors
        },status=status.HTTP_400_BAD_REQUEST)

class SocialMediaPostSingleView(APIView):
    permission_classes = [IsAuthenticated] 
    def get(self,request,socialmediapost_id):
        try:
            socialmediapost = SocialMediaPost.objects.get(id=socialmediapost_id)
            serializer = SocialMediaPostGetSerializer(socialmediapost)  
            return Response({
                "data":serializer.data
            })    
        except SocialMediaPost.DoesNotExist:
            return Response({
                "error":"SocialMediaPost not Exist"
            },status=status.HTTP_404_NOT_FOUND) 
            
    def put(self,request,socialmediapost_id):
        try:
            socialmediapost = SocialMediaPost.objects.get(id=socialmediapost_id)
            serializer = SocialMediaPostPostSerializer(data=request.data,instance=socialmediapost,partial=True)  
            if serializer.is_valid():
                serializer.save()
                return Response({
                    "msg":"SocialMediaPost Updated Successfully",
                    "data":serializer.data
                }) 
            return Response({
                "error":serializer.errors
            },status=status.HTTP_400_BAD_REQUEST)
        except SocialMediaPost.DoesNotExist:
            return Response({
                "error":"SocialMediaPost not Exist"
            },status=status.HTTP_404_NOT_FOUND)   
    def delete(self,request,socialmediapost_id):
        try:
            socialmediapost = SocialMediaPost.objects.get(id=socialmediapost_id)  
            socialmediapost.delete() 
            return Response({
                "msg":"SocialMediaPost Deleted Successfully"
            })     
        except SocialMediaPost.DoesNotExist:
            return Response({
                "error":"socialmediapost not exist"
            },status=status.HTTP_404_NOT_FOUND)                  
                            
   
                          
            
           
       
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import SignupSerializer, LoginSerializer

class SignupView(APIView):
    serializer_class = SignupSerializer
    permission_classes = [AllowAny]

    def post(self, request):

        serializer = SignupSerializer(data=request.data)

        if serializer.is_valid():

            user = serializer.save()

            return Response({
                "message": "Signup successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():

            user = serializer.validated_data['user']

            refresh = RefreshToken.for_user(user)

            return Response({
                "message": "Login successfully",
                "user_id": user.id,
                "username": user.username,
                "role": user.role,
                "refresh": str(refresh),
                "access": str(refresh.access_token)
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
       
            
                        
