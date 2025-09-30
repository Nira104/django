
#from django.shortcuts import render, redirect
#from .models import User
#def register(request):
    #if request.method == "POST":
        #name = request.POST['name']
        #email = request.POST['email']
        #password = request.POST['password']
        #user = User(name=name, email=email, password=password)
        #user.save()
        #return redirect('success')
    #return render(request, 'myapp/register.html')
#def success(request):
    #return render(request, 'myapp/success.html')
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserSerializer
@api_view(['POST'])
def register_api(request):
 """
 API to register a user via JSON and store in MySQL.
 """
 serializer = UserSerializer(data=request.data)
 if serializer.is_valid():
     serializer.save()
     return Response({'message': 'User registered successfully!'},
                     status=status.HTTP_201_CREATED)
 return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST) 

    

