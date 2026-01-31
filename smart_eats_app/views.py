# views.py(app)

from datetime import datetime
from decimal import Decimal
import json
import random
from django.contrib.auth import authenticate,login,logout
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render ,redirect
from django.contrib import messages
from smart_eats_app.forms import AdminCreationForm, CustomerCreationForm, CustomerProfileUpdateForm, CustomerUpdateAddressForm, MenuForm,OwnerCreationForm, PaymentForm, RestaurantAddressForm,RestaurantForm,MenuCategoryForm,MenuCategory, RestaurantScheduleForm, RiderCreationForm, UpdateAdminStatus, UpdateOrderStatusForm, UpdateRestaurantForm, UpdateRestaurantStatus, UpdateRiderAvailability, UpdateRiderStatus, UserChangeEmailForm, UserChangePhoneForm
from smart_eats_app.models import Admin, Cart, CustomUser, Feedback, Menu, Order, OrderItem, Payment, Restaurant, RestaurantSchedule, Rider
from django.db.models import Q
from .decorators import customer_only, unauthenticated_user
from django.urls import reverse
from django.views.decorators.http import require_POST
from django.utils import timezone

def homepage(request):
    page = 'homepage'
    user = request.user
    print(user)
    menus = Menu.objects.all()
    context = {'page':page,'menus':menus}
    return render(request, 'smart_eats_app/homepage.html',context)

def userLogout(request):
    logout(request)
    print('Logout Successful')
    return redirect('homepage')

#####

def adminRegister(request):
    page = 'adminRegister'
    form = AdminCreationForm()
    if request.method == 'POST':
        form = AdminCreationForm(request.POST)
        if form.is_valid():
            admin = form.save(commit=False)
            admin.save()
            username = form.cleaned_data['username']
            messages.success(request, 'Admin "' + username  + '" was created ')
            print('Register Successful')
            return redirect(reverse('adminRegister'))
        else:
            print('Register Unsuccessful')
            messages.error(request, form.errors)
            print(form.errors)
    context = {'form': form,'page':page}
    return render(request,'smart_eats_app/adminRegisterLogin.html',context)

def adminLogin(request):
    page = 'adminLogin'
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        admin = authenticate(request, username=username,password=password)
        if admin is not None and admin.role == 'A':
            login(request,admin)
            print('Login Successful')
            return redirect('adminDashboard')
        else:
            print('Login Fail')
            messages.error(request, 'User does not exist')
    context = {'page':page}
    return render(request,'smart_eats_app/adminRegisterLogin.html',context)

def adminDashboard(request):
    page = 'adminDashboard'
    admin = request.user.admin
    users = CustomUser.objects.all()
    restaurans = Restaurant.objects.all()
    riders =Rider.objects.all()
    total_riders = riders.count()
    total_users = users.count()
    total_restaurants = restaurans.count()
    print(total_riders)

    context = {'page':page,'admin':admin,'total_users':total_users,'total_restaurants':total_restaurants,'total_riders':total_riders}
    return render(request,'smart_eats_app/adminDashboard.html',context)

def adminOrder(request):
    page = 'adminOrder'
    admin = request.user.admin

    orders = Order.objects.all()
    print(orders)
    context = {'page':page,'admin':admin,'orders':orders}
    return render(request,'smart_eats_app/adminOrder.html', context)

def adminOrderInfo(request,pk):
    page = 'adminOrderInfo'
    admin = request.user.admin
    order =  get_object_or_404(Order,order_id = pk)
    payment = get_object_or_404(Payment,order = order)
    order_items = OrderItem.objects.filter(order = pk)
    print(payment)
    context = {'page':page,'admin':admin,'order':order,'order_items':order_items,'payment':payment}
    return render(request,'smart_eats_app/adminOrderInfo.html', context)

def adminListAdmin(request):
    page = 'adminListAdmin'
    admin = request.user.admin
    admins = Admin.objects.all()
    print(admins)
    context ={'page': page,'admins':admins,'admin':admin}
    return render(request,'smart_eats_app/adminListAdmin.html', context)


def adminUpdateAdmin(request,pk):
    page = 'adminUpdateAdmin'
    admin = request.user.admin
    getadmin = get_object_or_404(Admin,admin_id = pk)
    form = UpdateAdminStatus(instance=getadmin)
    if request.method == 'POST':
        form = UpdateAdminStatus(request.POST, instance=getadmin)
        if form.is_valid():
            form.save()
            messages.success(request, 'Status Updated')
            print("Form is valid")
            return redirect('adminUpdateAdmin',pk)
        else:
            messages.error(request, form.errors)
            print(form.errors)
            print("Form is invalid")
            form = UpdateAdminStatus(instance=getadmin)
    context = {'page':page,'form':form,'getadmin':getadmin,'admin':admin}
    return render(request,'smart_eats_app/adminUpdateAdmin.html', context)


def adminListRestaurant(request):
    page = 'adminManageRestaurant'
    admin = request.user.admin

    restaurants = Restaurant.objects.all()
    context = {'page':page,'restaurants':restaurants,'admin':admin}
    return render(request,'smart_eats_app/adminListRestaurant.html', context)

def adminUpdateRestaurant(request,pk):
    page = 'adminUpdateRestaurant'
    admin = request.user.admin
    restaurant = get_object_or_404(Restaurant,restaurant_id = pk)
    form = UpdateRestaurantStatus(instance=restaurant)
    if request.method == 'POST':
        form = UpdateRestaurantStatus(request.POST, instance=restaurant)
        if form.is_valid():
            form.save()
            messages.success(request, 'Status Updated')
            print("Form is valid")
            return redirect('adminUpdateRestaurant',pk)
        else:
            messages.error(request, form.errors)
            print(form.errors)
            print("Form is invalid")
            form = UpdateRestaurantStatus(instance=restaurant)
    context = {'page':page,'form':form,'restaurant':restaurant,'admin':admin}
    return render(request,'smart_eats_app/adminUpdateRestaurant.html', context)

def adminListRider(request):
    page = 'adminListRider'
    admin = request.user.admin
    riders = Rider.objects.all()
    context = {'page':page,'admin':admin,'riders':riders}
    return render(request,'smart_eats_app/adminListRider.html',context)

def adminUpdateRider(request,pk):
    page = 'adminUpdateRider'
    admin = request.user.admin
    rider = get_object_or_404(Rider,rider_id = pk)
    form = UpdateRiderStatus(instance=rider)
    if request.method == 'POST':
        form = UpdateRiderStatus(request.POST, instance=rider)
        if form.is_valid():
            form.save()
            messages.success(request, 'Status Updated')
            print("Form is valid")
            return redirect('adminUpdateRider',pk)
        else:
            messages.error(request, form.errors)
            print(form.errors)
            print("Form is invalid")
            form = UpdateRiderStatus(instance=rider)
    context = {'page':page,'form':form,'admin':admin,'rider':rider}
    return render(request,'smart_eats_app/adminUpdateRider.html',context)

#####

# @unauthenticated_user
def customerRegister(request):
    page = 'customerRegister'
    form = CustomerCreationForm()
    if request.method == 'POST':
        form = CustomerCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False) # Don't save to the database yet
            user.save()
            username = form.cleaned_data['username']
            messages.success(request, 'Customer "' + username  + '" was created ')
            print('Register Successful')
            return redirect(reverse('customerLogin'))
        else:
            print('Register Unsuccessful')
            messages.error(request, form.errors)
            print(form.errors)
    context = {'form': form,'page':page}
    return render(request, 'smart_eats_app/customerRegister.html',context)

# @unauthenticated_user
def customerLogin(request):
    page = 'customerLogin'
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username,password=password)
        if user is not None and user.role == 'C':
            login(request,user)
            print('Login Successful')
            return redirect('customerRestaurant')
        else:
            print('Login Fail')
            messages.error(request, 'User does not exist')
    context = {'page':page}
    return render(request, 'smart_eats_app/customerLogin.html',context)

def userProfile(request):
    page = 'customerProfile'
    customer = request.user
    form = CustomerProfileUpdateForm(instance=customer)
    if request.method == 'POST':
        form = CustomerProfileUpdateForm(request.POST,request.FILES, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile Updated')
            print("Form is valid")
            return redirect('userProfile')
        else:
            messages.error(request, form.errors)
            print(form.errors)
            print("Form is invalid")
            form = CustomerProfileUpdateForm(instance=customer)
    context = {'page':page,'customer':customer,'form':form,'photo_avatar':customer.photo_avatar.url}
    return render(request,'smart_eats_app/userProfile.html',context)

def changeEmail(request):
    page = 'changeEmail'
    user = request.user
    form = UserChangeEmailForm(instance=user)
    if request.method == 'POST':
        form = UserChangeEmailForm(request.POST, instance=user)
        if form.is_valid():
            messages.success(request, 'Email Updated')
            form.save()
            return redirect('changeEmail')
        else:
            messages.error(request, form.errors)
            print(form.errors)
            print("Form is invalid")
            form = UserChangeEmailForm(instance=user)
    context = {'page':page,'form':form}
    return render(request,'smart_eats_app/changeEmail.html',context)

def changePhone(request):
    page = 'changePhone'
    user = request.user
    form = UserChangePhoneForm(instance=user)
    if request.method == 'POST':
        form = UserChangePhoneForm(request.POST, instance=user)
        if form.is_valid():
            messages.success(request, 'Phone Number Updated')
            form.save()
            return redirect('changePhone')
        else:
            messages.error(request, form.errors)
            print(form.errors)
            print("Form is invalid")
            form = UserChangePhoneForm(instance=user)
    context = {'page':page,'form':form}
    return render(request,'smart_eats_app/changePhone.html',context)

def customerAddress(request):
    page = 'customerAddress'
    customer = request.user.customer
    print(customer)
    form = CustomerUpdateAddressForm(instance=customer)
    if request.method == 'POST':
        form = CustomerUpdateAddressForm(request.POST, instance=customer)
        if form.is_valid():
            messages.success(request, 'Address Updated')
            form.save()
            print("Form is valid")
            return redirect('customerAddress')
        else:
            form = CustomerUpdateAddressForm(instance=customer)
            print(form.errors)
            print("Form is invalid")
    context ={'page':page,'form':form}
    return render(request,'smart_eats_app/customerAddress.html',context)

@customer_only
def customerDisplayRestaurant(request):
    page = 'customerDisplayRestaurant'
    user = request.user
    form =  CustomerUpdateAddressForm()
    if request.method == 'POST':
        form = CustomerUpdateAddressForm(request.POST)
        if form.is_valid():
            user.customer.street1 = form.cleaned_data['street1']
            user.customer.street2 = form.cleaned_data['street2']
            user.customer.city = form.cleaned_data['city']
            user.customer.state = form.cleaned_data['state']
            user.customer.zip_code = form.cleaned_data['zip_code']
            user.customer.save()
            messages.success(request, 'Your address has been save.')

    query = request.GET.get('query') if request.GET.get('query') != None else ''
    # restaurants = Restaurant.objects.all()

    current_datetime = datetime.now()
    current_date = current_datetime.date()
    current_time = current_datetime.time()
    day_of_week = current_date.strftime('%A') 
    print("Day:", day_of_week)
    print("Date:",current_date)
    print("Time:",current_time)

    open_restaurants = Restaurant.objects.filter(
        Q(restaurant_status='A') 
        & Q(restaurant_name__icontains=query) 
        & Q(restaurantschedule__is_open=True)
        & Q(**{f'restaurantschedule__{day_of_week.lower()}': True}) 
        # & Q(restaurantschedule__open_hours__lte=current_time)
        # & Q(restaurantschedule__close_hours__gte=current_time)
    )
    close_restaurants = Restaurant.objects.filter(
        Q(restaurant_status='A') 
        & Q(restaurant_name__icontains=query) 
        & Q(restaurantschedule__is_open=True)
        & Q(**{f'restaurantschedule__{day_of_week.lower()}': False})
        # & Q(restaurantschedule__open_hours__lte=current_time)
        # & Q(restaurantschedule__close_hours__gte=current_time)
    )

    total_open_restaurant= open_restaurants.count()
    total_close_restaurant= close_restaurants.count()
    print(total_close_restaurant)
    context = {'page':page,'form':form,'close_restaurants':close_restaurants,'open_restaurants':open_restaurants,
               'total_open_restaurant':total_open_restaurant,'total_close_restaurant':total_close_restaurant,'query':query}
    return render(request, 'smart_eats_app/customerRestaurant.html',context)

def customerMenu(request, pk):
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)
    # query = request.GET.get('query2') if request.GET.get('query2') is not None else ''
    query = request.GET.get('query2', '')

    feedbacks = Feedback.objects.filter(restaurant_id = pk)
    total_feedBacks = feedbacks.count()

    if query == 'All':
        menus = Menu.objects.filter(restaurant=restaurant).order_by('-menu_availability')
    else:
        menus = Menu.objects.filter(
            Q(restaurant=restaurant) &
            (
                Q(menu_category_name__menu_category_name__icontains=query) 
                | Q(menu_name__icontains=query) 
                | Q(menu_desc__icontains=query) 
                | Q(menu_price__icontains=query)
            )
        ).order_by('-menu_availability')
    menu_categories = MenuCategory.objects.filter(restaurant=restaurant)

    cart_session = request.session.get('cart', {})
    total_quantity = sum(item['quantity'] for item in cart_session.values())
    total_all_price = sum(item['total_price'] for item in cart_session.values())
    total_menu_available =  Menu.objects.filter(restaurant=restaurant, menu_availability = True).count()
    print(total_menu_available)
    context = {'menus': menus, 'total_menu_available':total_menu_available,'total_feedBacks':total_feedBacks,'restaurant': restaurant,
               'total_quantity':total_quantity,'total_all_price':total_all_price,'menu_categories': menu_categories, 'query2': query}
    return render(request, 'smart_eats_app/customerMenu.html', context)

def customerAddToCart(request):
    data = json.loads(request.body)
    menuID = data['menuID']
    action = data['action']
    quantityOrder = data['quantityOrder']

    menu = Menu.objects.get(menu_id=menuID)

    restaurant_id = menu.restaurant.restaurant_id
    customer_id = request.user.customer.customer_id
    
    print('Action:', action)
    print('Menu ID:', menuID)
    print('Restaurant ID:', restaurant_id)
    print('Customer ID:', customer_id)
    print('Quantity Order:', quantityOrder)

    cart_session = request.session.get('cart', {})
    print(cart_session)

    if 'restaurant_id' in request.session and request.session['restaurant_id'] != restaurant_id:
        for menu_id, item_data in cart_session.items():
            # Use get_or_create to either get an existing entry or create a new one
            cart, created = Cart.objects.get_or_create(
                menu_id=menu_id,
                customer_id=item_data['customer_id'],
                defaults={
                    'quantity_order': item_data['quantity'],
                    'complete': False 
                }
            )

            if not created:
                # If the cart entry already existed, update the quantity
                cart.quantity_order += item_data['quantity']
                cart.save()
        cart_session = {}

    if menuID not in cart_session:
        cart_session[menuID] = {
            'customer_id' : customer_id,
            'menu_id': menu.menu_id,
            'menu_name': menu.menu_name,
            'menu_price': float(menu.menu_price),
            'quantity': 0,
            'total_price': 0.0,
        }
    if action == 'add':
        cart_session[menuID]['quantity'] += quantityOrder
    elif action == 'increase':
        cart_session[menuID]['quantity'] = quantityOrder
    elif action == 'decrease':
        cart_session[menuID]['quantity'] = quantityOrder

    cart_session[menuID]['quantity'] = max(0, cart_session[menuID]['quantity'])
    cart_session[menuID]['total_price'] = cart_session[menuID]['quantity'] * cart_session[menuID]['menu_price']

    if cart_session[menuID]['quantity'] == 0 or action == 'delete':
        del cart_session[menuID]

    total_quantity = sum(item['quantity'] for item in cart_session.values())
    total_all_price = sum(item['total_price'] for item in cart_session.values())

    request.session['cart'] = cart_session
    request.session['restaurant_id'] = restaurant_id
    

    response_data = {
        'message': 'Item was added/removed from the cart',
        'total_price': cart_session.get(menuID, {}).get('total_price', 0),  # Return total_price or 0 if not found
        'total_quantity': total_quantity,
        'total_all_price': total_all_price,
    }
    return JsonResponse(response_data, safe=False)

def customerViewCart(request,pk):
    cart_session = request.session.get('cart', {})
    total_quantity = sum(item['quantity'] for item in cart_session.values())
    total_all_price = sum(item['total_price'] for item in cart_session.values())
    restaurant_id = pk
    for item in cart_session.values():
        menu_id = item['menu_id']
        menu = Menu.objects.get(menu_id=menu_id) 
        item['menu_photo'] = menu.menu_photo.url
        item['menu_category_name'] = menu.menu_category_name
    print(cart_session)
    context = {'cart_items': cart_session.values(), 'restaurant_id':restaurant_id,
               'total_quantity': total_quantity, 'total_all_price': total_all_price}
    return render(request, 'smart_eats_app/customerCart.html', context)

def customerCartProceed(request):
    cart_session = request.session.get('cart', {})
    restaurant_id = request.session['restaurant_id']

    restaurant = Restaurant.objects.get(restaurant_id = restaurant_id)
    customer = request.user.customer

    for item in cart_session.values():
        menu_id = item['menu_id']
        menu = Menu.objects.get(menu_id=menu_id) 
        item['menu_photo'] = menu.menu_photo.url
        item['menu_category_name'] = menu.menu_category_name

    delivery_fee = restaurant.restaurant_delivery_fee    

    total_quantity = sum(item['quantity'] for item in cart_session.values())
    total_all_price = sum(item['total_price'] for item in cart_session.values())

    summary_total_price = Decimal(total_all_price) + delivery_fee
    payment_form = PaymentForm()

    context = {'cart_items': cart_session.values(),'customer':customer,'payment_form':payment_form, 'restaurant_id':restaurant_id,
                'summary_total_price':summary_total_price,'delivery_fee':delivery_fee,'total_quantity': total_quantity, 'total_all_price': total_all_price}
    return render(request, 'smart_eats_app/customerCartProceed.html', context)

def customerPayment(request):
    restaurant_id = request.session['restaurant_id']
    if request.method == 'POST':
        cart_session = request.session.get('cart', {})
        
        order_note = request.POST.get('order_note', '')
        payment_method = request.POST.get('payment_method', '')
        request.session['payment_method'] = payment_method
        request.session['order_note'] = order_note
        print(payment_method)
    context = {'restaurant_id':restaurant_id}
    return render(request, 'smart_eats_app/customerPayment.html', context)

def customerCancelOrder(request):
    cart_session = request.session.get('cart', {})
    restaurant_id = request.session['restaurant_id']
    for menu_id, item_data in cart_session.items():
        # Use get_or_create to either get an existing entry or create a new one
        cart, created = Cart.objects.get_or_create(
            menu_id=menu_id,
            customer_id=item_data['customer_id'],
            defaults={
                'quantity_order': item_data['quantity'],
                'complete': False 
            }
        )
        if not created:
            # If the cart entry already existed, update the quantity
            cart.quantity_order += item_data['quantity']
            cart.save()
    cart_session = {}      
    request.session['cart'] = cart_session
    return redirect('customerMenu',restaurant_id)
            

def customerGetOrder(request):
    customer_id = request.user.customer
    cart_session = request.session.get('cart', {})
    total_all_price = sum(item['total_price'] for item in cart_session.values())
    restaurant_id = request.session['restaurant_id']
    order_note = request.session.get('order_note', '')
    payment_method = request.session.get('payment_method', '')
    restaurant = Restaurant.objects.get(restaurant_id = restaurant_id)
    print(restaurant.restaurant_delivery_fee)

    total_all_price = Decimal(total_all_price)
    delivery_fee =restaurant.restaurant_delivery_fee
    amount_paid = total_all_price + delivery_fee

    print(amount_paid)
    if cart_session:
        order = Order.objects.create(
            restaurant=restaurant,
            customer=customer_id,
            order_note=order_note,
            order_total_price = total_all_price
        )

        for menu_id, item_data in cart_session.items():
            quantity_ordered = item_data['quantity']
            menu = Menu.objects.get(menu_id=menu_id)

            order_item = OrderItem.objects.create(
                order=order,
                menu=menu,
                quantity_ordered=quantity_ordered
            )
            order_item.save()

        payment = Payment.objects.create(
            order=order,
            customer=customer_id,
            payment_method=payment_method,
            amount_paid = amount_paid
        )

        print(payment)

        request.session['cart'] = {}
        del request.session['order_note']
        del request.session['payment_method']
        
    else:
        return redirect('customerMenu',restaurant_id)
        # return redirect('customerRestaurant')
    # context = {}
    # return render(request, 'smart_eats_app/customerCartProceed.html', context)
    return redirect('customerOrder',order.order_id)

def customerOrder(request,pk):
    print(pk)
    page = 'customerOrder'
    order = Order.objects.get(order_id=pk)
    print(order.order_id)
    order_items = OrderItem.objects.filter(order=order)
    rider = order.order_assigned_rider
    if request.method == 'POST':
        comment_text = request.POST.get('comment_text')
        rating = int(request.POST.get('rating'))
        feedback = Feedback.objects.create(
            customer=order.customer,
            restaurant=order.restaurant,
            order=order,
            comments=comment_text,
            rating=rating  
        )
    context = {'page':page,'order':order,'order_items':order_items,'rider':rider}
    return render(request, 'smart_eats_app/customerOrder.html', context)

def customerOrderHistory(request):
    customer = request.user.customer
    page = 'customerOrderHistory'
    orders = Order.objects.filter(customer =customer)
    print(orders)
    context = {'page':page,'orders':orders}
    return render(request, 'smart_eats_app/customerOrderHistory.html', context)

#####

def restaurantRegister(request):
    page = 'restaurantRegister'
    rest_form = RestaurantForm()
    if request.method == 'POST':
        rest_form = RestaurantForm(request.POST,request.FILES)
        if rest_form.is_valid():
            owner = request.user.owner
            restaurant = rest_form.save(commit=False)
            restaurant.owner = owner  
            restaurant.save()  
            restaurant_name = rest_form.cleaned_data['restaurant_name']
            messages.success(request, 'Restaurant ' + restaurant_name + ' was created')
            print('Register Successful')
            return redirect('ownerListRestaurant')
        else:
            print('Register Unsuccessful')
            print(rest_form.errors)
            messages.error(request,rest_form.errors)
    context = {'page':page,'rest_form': rest_form,}
    return render(request, 'smart_eats_app/restaurantRegister.html', context)

def restaurantFeedback(request,pk):
    restaurant = Restaurant.objects.get(restaurant_id = pk)
    orders = Order.objects.filter(restaurant = restaurant)
    print(orders)
    page = 'restaurantFeedback'
    feedbacks = Feedback.objects.filter(restaurant=restaurant)
    totalFeedback = feedbacks.count()
    context = {'page':page,'feedbacks':feedbacks,'orders':orders,'totalFeedback':totalFeedback}
    return render(request, 'smart_eats_app/restaurantFeedback.html', context)



def ownerRegister(request):
    page = 'ownerRegister'
    owner_form = OwnerCreationForm()
    if request.method == 'POST':
        owner_form = OwnerCreationForm(request.POST)
        if owner_form.is_valid():
            owner = owner_form.save(commit=False)  
            owner.save()
            username = owner_form.cleaned_data['username']
            messages.success(request, 'Account ' + username + ' was created')
            print('Register Successful')
            return redirect('ownerLogin')
        else:
            print('Register Unsuccessful')
            print(owner_form.errors)
            messages.error(request,owner_form.errors)
    context = {'page':page,'owner_form': owner_form,}
    return render(request, 'smart_eats_app/ownerRegisterLogin.html', context)

def ownerLogin(request):
    page = 'ownerLogin'
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username,password=password)
        if user is not None and user.role == 'O':
            login(request,user)
            print('Login Successful')
            return redirect('ownerListRestaurant')
        else:
            print('Login Fail')
            messages.error(request, 'User does not exist')
    context = {'page':page,}
    return render(request,'smart_eats_app/ownerRegisterLogin.html',context)

def ownerListRestaurant(request):
    page = 'ownerListRestaurant'
    owner = request.user.owner
    restaurants_alls = Restaurant.objects.filter(owner = owner)
    restaurants_active = Restaurant.objects.filter(owner = owner, restaurant_status = 'A')
    restaurants_pending = Restaurant.objects.filter(owner = owner, restaurant_status = 'P')
    total_restaurants_alls = restaurants_alls.count()
    total_restaurant_pending = restaurants_pending.count()
    print(total_restaurants_alls)
    print(total_restaurant_pending)
    context = {'page':page,'restaurants_alls':restaurants_alls,'total_restaurants_alls':total_restaurants_alls, 'restaurants_active':restaurants_active, 'restaurants_pending':restaurants_pending}
    return render(request,'smart_eats_app/ownerListRestaurant.html',context)

def ownerDashboardRestaurant(request,pk):
    
    today = timezone.now().date()
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)
    menus = Menu.objects.filter(restaurant = restaurant)
    feedbacks = Feedback.objects.filter(restaurant = restaurant)
    orders = Order.objects.filter(restaurant=pk, order_date__date=today,order_status = 'P')
    all_orders = Order.objects.filter(restaurant = pk)
    totalAllEarn = sum(all_orders.values_list('order_total_price', flat=True))
    total_customers = all_orders.values('customer').distinct().count()
    total_menus = menus.count()
    total_feedbacks = feedbacks.count()
    total_orders = orders.count()

    print(totalAllEarn)

    context = {'restaurant':restaurant ,'restaurant_id':pk,'totalAllEarn':totalAllEarn,'total_customers':total_customers,'total_orders':total_orders,'total_menus':total_menus,'total_feedbacks':total_feedbacks}
    return render(request,'smart_eats_app/ownerDashboardRestaurant.html',context)

def ownerManageRestaurant(request,pk):
    page = 'ownerManageRestaurant'
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)
    form = UpdateRestaurantForm(instance = restaurant)
    if request.method == 'POST':
        form = UpdateRestaurantForm(request.POST,request.FILES,instance = restaurant)
        if form.is_valid():
            form.save()
            messages.success(request,'Restaurant ' + restaurant.restaurant_name + ' Successful updated')
            print("Update Restaurant Successful")
            return redirect('ownerManageRestaurant',pk)
        else:
            messages.error(request,form.errors)
            print("Edit menu item unsuccess")
            print(form.errors)
    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk, order_date__date=today,order_status = 'P')
    total_orders = orders.count()
    context = {'page':page,'restaurant':restaurant,'form':form,'restaurant_id': pk,'total_orders':total_orders,'photo_url': restaurant.restaurant_bg_photo.url,'photo_url_2': restaurant.restaurant_logo.url}
    return render(request, 'smart_eats_app/ownerManageRestaurant.html', context)

def ownerRestaurantAddress(request,pk):
    page = 'ownerManageRestaurant'
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)
    form = RestaurantAddressForm(instance = restaurant)
    if request.method == 'POST':
        form = RestaurantAddressForm(request.POST,request.FILES,instance = restaurant)
        if form.is_valid():
            form.save()
            messages.success(request,'Restaurant ' + restaurant.restaurant_name + ' Address Successful updated')
            print("Update Restaurant Successful")
            return redirect('ownerRestaurantAddress',pk)
        else:
            messages.error(request,form.errors)
            print("Edit menu item unsuccess")
            print(form.errors)
    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk, order_date__date=today,order_status = 'P')
    total_orders = orders.count()
    context = {'page':page,'restaurant':restaurant,'form':form,'restaurant_id': pk,'total_orders':total_orders,'photo_url': restaurant.restaurant_bg_photo.url,'photo_url_2': restaurant.restaurant_logo.url}
    return render(request, 'smart_eats_app/ownerRestaurantAddress.html', context)

def ownerRestaurantSchedule(request, pk):
    page = 'ownerRestaurantSchedule'
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)
    restaurant_schedule, created = RestaurantSchedule.objects.get_or_create(restaurant=restaurant)
    form = RestaurantScheduleForm(instance=restaurant_schedule)
    if request.method == 'POST':
        form = RestaurantScheduleForm(request.POST, instance=restaurant_schedule)

        if form.is_valid():
            restaurant_schedule = form.save(commit=False)
            restaurant_schedule.save()

            messages.success(request,'Schedule ' + restaurant.restaurant_name + ' Successful updated')
            print("Set Schedule Successful")
            return redirect('ownerRestaurantSchedule', pk=pk)
        else:
            messages.error(request,form.errors)
            print("Set Schedule Unsuccessful")
            print(form.errors)
    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk, order_date__date=today,order_status = 'P')
    total_orders = orders.count()
    context = {'page': page, 'form': form, 'restaurant_id': pk,'restaurant':restaurant,'total_orders':total_orders}
    return render(request, 'smart_eats_app/ownerRestaurantSchedule.html', context)

def ownerManageMenuItem(request,pk):
    page = 'ownerManageMenuItem'
    query = request.GET.get('query2', '')
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)

    menus = Menu.objects.filter(
        Q(restaurant=restaurant) &
        (
            Q(menu_category_name__menu_category_name=query)
            | Q(menu_name__icontains=query) 
            # | Q(menu_desc__icontains=query)
            # | Q(menu_price__icontains=query)
        )
    )
    total_menus=menus.count()
    print(total_menus)
    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk, order_date__date=today,order_status = 'P')
    total_orders = orders.count()
    context = {'page':page,'menus':menus,'total_orders':total_orders,'total_menus':total_menus,'restaurant_id': pk,'restaurant':restaurant,'query2':query}
    return render(request,'smart_eats_app/ownerManageMenuItem.html',context)

def ownerUpdateMenuItem(request,pk2,pk):
    page = 'ownerUpdateMenuItem'
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk2)
    menu_categories = MenuCategory.objects.filter(restaurant=restaurant)
    menu = get_object_or_404(Menu, menu_id = pk)
    
    form = MenuForm(instance = menu)
    if request.method == 'POST':
        form = MenuForm(request.POST,request.FILES,instance = menu)
        if form.is_valid():
            form.save()
            messages.success(request,'Menu ' + menu.menu_name + ' Successful updated')
            print("Edit menu item success")
            return redirect('ownerUpdateMenuItem',pk2,pk)
        else:
            messages.error(request,form.errors)
            print("Edit menu item unsuccess")
            print(form.errors)

    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk2, order_date__date=today,order_status = 'P')
    total_orders = orders.count()

    form.fields['menu_category_name'].queryset = menu_categories
    context ={'form':form,'page':page,'total_orders':total_orders,'restaurant_id': pk2,'restaurant': restaurant,'restaurant': restaurant,'menu_id':pk,'photo_url': menu.menu_photo.url,}
    return render(request,'smart_eats_app/ownerUpdateMenuItem.html',context)

def ownerAddMenuItem(request,pk):
    page = 'ownerAddMenuItem'
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)
    menu_categories = MenuCategory.objects.filter(restaurant=restaurant)
    menus = Menu.objects.filter(restaurant = restaurant)
    total_menus = menus.count()
    print(menus)
    form = MenuForm()
    if request.method == 'POST':
        form = MenuForm(request.POST,request.FILES)
        if form.is_valid():
            menu = form.save(commit=False)
            menu.restaurant = restaurant
            menu.save()
            messages.success(request,'Menu ' + menu.menu_name + ' Successful Added')
            print("Add menu item success")
            return redirect('ownerAddMenuItem',pk=pk)
        else:
            messages.error(request,form.errors)
            print("Add menu item unsuccess")
            print(form.errors)
    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk, order_date__date=today,order_status = 'P')
    total_orders = orders.count()
    form.fields['menu_category_name'].queryset = menu_categories
    context ={'page': page,'form':form,'menus':menus,'total_orders':total_orders,'total_menus':total_menus,'restaurant': restaurant,'restaurant_id': pk,}
    return render(request,'smart_eats_app/ownerAddMenuItem.html',context)

def ownerAddMenuCategory(request,pk):
    page = 'ownerAddMenuCategory'
    restaurant = Restaurant.objects.get(restaurant_id=pk)
    menu_categories = MenuCategory.objects.filter(restaurant=restaurant)
    form = MenuCategoryForm()
    if request.method == 'POST':
        form = MenuCategoryForm(request.POST)
        if form.is_valid():
            menu_category = form.save(commit=False)
            menu_category.restaurant = restaurant
            menu_category.save()
            messages.success(request,'Menu Category ' + menu_category.menu_category_name + ' Successful Added')
            print("Add menu category success")
            return redirect('ownerAddMenuCategory',pk=pk)
        else:
            messages.error(request,form.errors)
            print("Add menu category unsuccess")
            print(form.errors)
    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk, order_date__date=today,order_status = 'P')
    total_orders = orders.count()
    context ={'page':page,'form':form,'total_orders':total_orders,'menu_categories':menu_categories,'restaurant': restaurant, 'restaurant_id': pk}
    return render(request,'smart_eats_app/ownerAddMenuCategory.html',context)

def ownerDeleteMenuCategory(request,pk,pk2):
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)
    menu_category = get_object_or_404(MenuCategory, menu_category_id=pk2 ,restaurant_id=restaurant)
    if request.method == 'POST':
        menu_category.delete()
        messages.success(request, 'Menu category deleted successfully.')
        return redirect('ownerAddMenuCategory',pk)

def ownerDeleteMenuItem(request,pk2,pk):
    menu = get_object_or_404(Menu, menu_id=pk ,restaurant_id=pk2)
    if request.method == 'POST':
        menu.delete()
        messages.success(request, 'Menu item deleted successfully.')
        return redirect('ownerManageMenuItem',pk2)

def ownerManageOrder(request,pk):
    page = 'ownerManageOrder'
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)
    # orders = Order.objects.filter(restaurant=pk, order_status='p')
    
    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk, order_date__date=today,)
    orders_pending = Order.objects.filter(restaurant=pk, order_date__date=today, order_status = 'P')
    total_orders = orders_pending.count()
    total_today_orders = orders.count()

    print(total_today_orders)
    context = {'page':page,'restaurant_id': pk,'restaurant':restaurant,'orders':orders,
               'total_orders':total_orders,'total_today_orders':total_today_orders}
    return render(request,'smart_eats_app/ownerManageOrder.html', context)

def ownerOrderHistory(request,pk):
    page = 'ownerManageOrder'
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk)

    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk, order_date__date=today, order_status = 'P')
    total_orders = orders.count()

    orders_olds = Order.objects.filter(restaurant = pk)
    print(orders)

    context = {'page':page,'restaurant_id': pk,'restaurant':restaurant,
               'orders_olds':orders_olds,'orders':orders,'total_orders':total_orders}
    return render(request,'smart_eats_app/ownerOrderHistory.html', context)

def ownerUpdateOrder(request,pk2,pk):
    page = 'ownerUpdateOrder'
    restaurant = get_object_or_404(Restaurant, restaurant_id=pk2)
    order = get_object_or_404(Order, order_id = pk)
    payment = Payment.objects.get(order =pk)
    order_items = OrderItem.objects.filter(menu__restaurant= pk2, order__order_id = pk)
    available_riders = Rider.objects.filter(rider_availability = True)
    total_available_riders=available_riders.count()
    print(payment.payment_method)
    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk2, order_date__date=today,order_status = 'P')
    total_orders = orders.count()

    context = {'page':page,'restaurant':restaurant,'order':order,'payment':payment,'restaurant_id': pk2,'order_id':pk,
               'order_items':order_items,'total_available_riders':total_available_riders,'total_orders':total_orders}
    return render(request,'smart_eats_app/ownerUpdateOrder.html', context)

def ownerUpdateOrderStatus(request,pk2,pk):
    order = get_object_or_404(Order, order_id=pk)
    available_riders = Rider.objects.filter(rider_availability = True)

    if available_riders.exists():
        assigned_rider = random.choice(available_riders)

        assigned_rider.rider_current_order = order
        assigned_rider.rider_availability = False
        
        order.order_assigned_rider = assigned_rider
        order.order_status = 'PR'

        order.save()
        assigned_rider.save()

    else:
        messages.warning(request, 'No available riders to assign.')
    return redirect('ownerUpdateOrder',pk2,pk)

def ownerManageFeedback(request,pk):
    page = 'restaurantFeedback'
    restaurant = Restaurant.objects.get(restaurant_id = pk)
    orders = Order.objects.filter(restaurant = restaurant)
    print(orders)
    feedbacks = Feedback.objects.filter(restaurant=restaurant)
    today = timezone.now().date()
    orders = Order.objects.filter(restaurant=pk, order_date__date=today,order_status = 'P')
    total_orders = orders.count()
    context = {'page':page,'feedbacks':feedbacks,'orders':orders,'restaurant_id': pk,'restaurant':restaurant,'total_orders':total_orders}
    return render(request, 'smart_eats_app/ownerManageFeedback.html', context)

######

def riderRegister(request):
    page = 'riderRegister'
    rider_form = RiderCreationForm()
    if request.method == 'POST':
        rider_form = RiderCreationForm(request.POST)
        if rider_form.is_valid():
            rider = rider_form.save(commit=False)  
            rider.save()
            username = rider_form.cleaned_data['username']
            messages.success(request, 'Account ' + username + ' was created')
            print('Register Successful')
            return redirect('riderLogin')
        else:
            print('Register Unsuccessful')
            print(rider_form.errors)
            messages.error(request,rider_form.errors)
    context = {'page':page,'rider_form':rider_form}
    return render(request,'smart_eats_app/riderRegisterLogin.html', context)

def riderLogin(request):
    page = 'riderLogin'
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username,password=password)
        if user is not None and user.role == 'R':
            if user.status == 'A':
                login(request,user)
                print('Login Successful')
                return redirect('riderHomepage')
            else:
                print('Login Fail')
                messages.error(request, 'Your Account Is Pending')
        else:
            print('Login Fail')
            messages.error(request, 'User does not exist')
    context = {'page':page,}
    return render(request,'smart_eats_app/riderRegisterLogin.html', context)

from django.db.models import Max
def riderHomepage(request):
    page = 'riderHomepage'
    rider = request.user.rider
    rider_id = rider.rider_id
    print(rider_id)
    orders_with_riders = Order.objects.filter(order_assigned_rider = rider)
    latest_order = orders_with_riders.aggregate(latest_order_date=Max('order_date'))['latest_order_date']
    latest_order_instance = orders_with_riders.filter(order_date=latest_order).first()
    order_items = OrderItem.objects.filter(order=latest_order_instance)
    total_orders_with_riders = orders_with_riders.count()
    form = UpdateRiderAvailability(instance=rider)
    if request.method == 'POST':
        form = UpdateRiderAvailability(request.POST,instance=rider)
        if form.is_valid():
            form.save()
            print('Register Successful')
            return redirect('riderHomepage')
        else:
            print('Register Unsuccessful')
            print(form.errors)
            messages.error(request,form.errors)
    context = {'page':page,'form':form,'rider':rider,'total_orders_with_riders':total_orders_with_riders,
               'orders_with_rider':latest_order_instance,'order_items':order_items}
    return render(request,'smart_eats_app/riderHomepage.html', context)

def riderOrder(request,pk):
    page = 'riderOrder'
    order = pk
    print(order)
    context = {'page':page, 'order':order}
    return render(request,'smart_eats_app/riderOrder.html', context)

def riderUpdateOrderStatusToDelivery(request,pk):    
    order = get_object_or_404(Order, order_id=pk)
    order.order_status = 'Dvy'
    order.save()
    return redirect('riderHomepage')

def riderUpdateOrderStatusToDelivered(request,pk): 
    rider = request.user.rider
    rider.rider_availability = True
    rider.rider_current_order_id = None
    rider.save()   
    order = get_object_or_404(Order, order_id=pk)
    order.order_status = 'Dvd'
    order.save()
    return redirect('riderHomepage')

def riderUpdateOrderAvailableStatusToTrue(request): 
    rider = request.user.rider
    rider.rider_availability = True
    rider.save()   
    return redirect('riderHomepage')

def riderUpdateOrderAvailableStatusToFalse(request): 
    rider = request.user.rider
    rider.rider_availability = False
    rider.save()   
    return redirect('riderHomepage')