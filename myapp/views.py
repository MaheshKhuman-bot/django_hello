from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from .models import User

def hello(request):
    return JsonResponse({"a": "apple"})
def get_users(request):
    users = User.objects.all().values("username", "password")  # fetch all users
    return JsonResponse(list(users), safe=False)
