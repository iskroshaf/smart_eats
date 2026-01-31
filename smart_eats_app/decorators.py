#decorators.py

from django.http import HttpResponse
from django.shortcuts import redirect

def unauthenticated_user(view_func): # decorator function named unauthenticated_user. This decorator is designed to be used in Django views to restrict access to certain views only to unauthenticated users. 
    def wrapper_func(request, *args,**kwargs): # nested function named wrapper_func. nested function is what the decorator returns. *args and **kwargs are used to capture any additional positional and keyword arguments that the original view might accept).
        if request.user.is_authenticated:
           user = request.user
           print('User is Authenticated',user)
           return redirect('customerRestaurant') #only for customer
        else:
            return view_func(request, *args,**kwargs)
    return wrapper_func

def customer_only(view_func):
    def wrapper_func(request, *args,**kwargs):
        if request.user.is_authenticated and request.user.role == 'C':
            return view_func(request, *args,**kwargs)
        else:
            return redirect('customerLogin')
    return wrapper_func
