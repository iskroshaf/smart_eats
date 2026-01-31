import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from datetime import time
from django.utils.translation import gettext_lazy as _
from django.forms import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db.models import Avg

class CustomUser(AbstractUser):

    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]

    STATUS_CHOICES = [
        ('A', 'Active'),
        ('I', 'Inactive'),
        ('P', 'Pending'),
    ]

    ROLE_CHOICES = [
        ('C', 'Customer'),
        ('O', 'Owner'),
        ('R', 'Rider'),
        ('A', 'Admin'),
    ]

    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    birthdate = models.DateField(null=True, blank=True)
    ic_number = models.CharField(max_length=20, blank=True, null=True)
    status = models.CharField(max_length=1,choices=STATUS_CHOICES)
    photo_avatar = models.ImageField(upload_to='media_photos/',default='media_photos/anonymousUserAvatar.jpeg')
    role = models.CharField(max_length=1,choices=ROLE_CHOICES)

    groups = None
    user_permissions = None
    is_superuser = None
    is_staff = None

    def __str__(self):
        return self.username
    

class Admin(CustomUser):
    ADMIN_STATUS_CHOICES = [
        ('A', 'Active'),
        ('I', 'Inactive'),
        ('P', 'Pending'),
    ]
    admin_id = models.CharField(max_length=8, unique=True, primary_key=True)

    def __str__(self):
        return self.username

    def save(self, *args, **kwargs):
        if not self.role:
            self.role = 'A'
        if not self.status:
            self.status = 'A'
        if not self.admin_id:
            random_number = str(uuid.uuid4().int)[:5]
            self.admin_id = 'adm' + random_number
        super().save(*args, **kwargs)

class Customer(CustomUser):

    MALAYSIA_STATE_CHOICES = [
        ('Johor', 'Johor'),
        ('Kedah', 'Kedah'),
        ('Kelantan', 'Kelantan'),
        ('Melaka', 'Melaka'),
        ('Negeri Sembilan', 'Negeri Sembilan'),
        ('Pahang', 'Pahang'),
        ('Penang', 'Penang'),
        ('Perak', 'Perak'),
        ('Perlis', 'Perlis'),
        ('Sabah', 'Sabah'),
        ('Sarawak', 'Sarawak'),
        ('Selangor', 'Selangor'),
        ('Terengganu', 'Terengganu'),
        ('Kuala Lumpur', 'Kuala Lumpur'),
        ('Labuan', 'Labuan'),
        ('Putrajaya', 'Putrajaya'),
    ]
        
    customer_id = models.CharField(max_length=8, unique=True, primary_key=True)
    street1 = models.CharField(max_length=50, blank=True, null=True)
    street2 = models.CharField(max_length=50, blank=True, null=True)
    city = models.CharField(max_length=25, blank=True, null=True)
    state = models.CharField(max_length=15, choices=MALAYSIA_STATE_CHOICES)
    zip_code = models.CharField(max_length=10, blank=True, null=True)
    def __str__(self):
        return self.username
    
    def save(self, *args, **kwargs):
        if not self.role:
            self.role = 'C'
        if not self.status:
            self.status = 'A'
        if not self.customer_id:
            random_number = str(uuid.uuid4().int)[:5]
            self.customer_id = 'cus' + random_number 
        super().save(*args, **kwargs)

class Owner(CustomUser):
    owner_id = models.CharField(max_length=8, unique=True, primary_key=True)

    def __str__(self):
        return self.username
    
    def save(self, *args, **kwargs):
        if not self.role:
            self.role = 'O'
        if not self.status:
            self.status = 'A'
        if not self.owner_id:
            random_number = str(uuid.uuid4().int)[:5]
            self.owner_id = 'own' + random_number 
        super().save(*args, **kwargs)

class Rider(CustomUser):
    VEHICLE_CHOICES = [
        ('Car', 'Car'),
        ('Motorcycle', 'Motorcycle'),
    ]
    rider_id = models.CharField(max_length=8, unique=True, primary_key=True)
    rider_vehicle_type = models.CharField(max_length=20, choices=VEHICLE_CHOICES)
    rider_license_plate = models.CharField(max_length=20)
    rider_availability = models.BooleanField(default=False)
    rider_current_order = models.OneToOneField('Order', null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.username
    
    def save(self, *args, **kwargs):
        if not self.role:
            self.role = 'R'
        if not self.status:
            self.status = 'A'
        if not self.rider_id:
            random_number = str(uuid.uuid4().int)[:5]
            self.rider_id = 'rdr' + random_number 
        super().save(*args, **kwargs)

class Restaurant(models.Model):

    MALAYSIA_STATE_CHOICES = [
        ('Johor', 'Johor'),
        ('Kedah', 'Kedah'),
        ('Kelantan', 'Kelantan'),
        ('Melaka', 'Melaka'),
        ('Negeri Sembilan', 'Negeri Sembilan'),
        ('Pahang', 'Pahang'),
        ('Penang', 'Penang'),
        ('Perak', 'Perak'),
        ('Perlis', 'Perlis'),
        ('Sabah', 'Sabah'),
        ('Sarawak', 'Sarawak'),
        ('Selangor', 'Selangor'),
        ('Terengganu', 'Terengganu'),
        ('Kuala Lumpur', 'Kuala Lumpur'),
        ('Labuan', 'Labuan'),
        ('Putrajaya', 'Putrajaya'),
    ]
    
    RESTAURANT_STATUS_CHOICES = [
        ('A', 'Active'),
        ('I', 'Inactive'),
        ('P', 'Pending'),
    ]

    HALAL_STATUS_CHOICES = [
        ('H', 'Halal'),
        ('N', 'Non Halal'),
    ]

    owner = models.ForeignKey('Owner', on_delete=models.CASCADE)
    restaurant_id = models.CharField(max_length=8,unique=True, primary_key=True)
    restaurant_name = models.CharField(max_length=50)
    restaurant_phone_number = models.CharField(max_length=15, blank=True, null=True)
    restaurant_logo = models.ImageField(upload_to='media_photos/',default='media_photos/anonymousUserAvatar.jpeg')
    restaurant_bg_photo = models.ImageField(upload_to='media_photos/',default='media_photos/anonymousUserAvatar.jpeg')
    street1 = models.CharField(max_length=50, blank=True, null=True)
    street2 = models.CharField(max_length=50, blank=True, null=True)
    city = models.CharField(max_length=25, blank=True, null=True)
    zip_code = models.CharField(max_length=10, blank=True, null=True)
    restaurant_state = models.CharField(max_length=15, choices=MALAYSIA_STATE_CHOICES)
    restaurant_status = models.CharField(max_length=1,choices=RESTAURANT_STATUS_CHOICES)
    restaurant_desc = models.TextField(max_length=250,blank=True,null=True)
    restaurant_cuisine_type = models.CharField(max_length=50,blank=True,null=True)
    
    restaurant_rating = models.DecimalField(max_digits=2,decimal_places=1,default=0.0)
    restaurant_halal_status = models.CharField(max_length=1, choices=HALAL_STATUS_CHOICES, default='N')
    restaurant_delivery_fee = models.DecimalField(max_digits=10, decimal_places=2 , default= 0.00)

    def __str__(self):
        return self.restaurant_name
    
    def save(self, *args, **kwargs):
        if not self.restaurant_status:
            self.restaurant_status = 'P'
        if not self.restaurant_id:
            random_number = str(uuid.uuid4().int)[:4]
            self.restaurant_id = 'rest' + random_number 
        super().save(*args, **kwargs)

class RestaurantSchedule(models.Model):

    restaurant = models.OneToOneField('Restaurant', on_delete=models.CASCADE)
    monday = models.BooleanField(default=False)
    tuesday = models.BooleanField(default=False)
    wednesday = models.BooleanField(default=False)
    thursday = models.BooleanField(default=False)
    friday = models.BooleanField(default=False)
    saturday = models.BooleanField(default=False)
    sunday = models.BooleanField(default=False)
    
    open_hours = models.TimeField(default=time(0, 0),blank=True, null=True)
    close_hours = models.TimeField(default=time(0, 0),blank=True, null=True)
    is_open = models.BooleanField(default=True,blank=True, null=True)

    def __str__(self):
        return f"Schedule for {self.restaurant.restaurant_name}"
    
    # def clean(self):
    #     super().clean()

    #     if self.open_hours and self.close_hours and self.open_hours >= self.close_hours:
    #         raise ValidationError({'close_hours': _('Close hours must be later than open hours.')})
        
class MenuCategory(models.Model):
    restaurant = models.ForeignKey('Restaurant', on_delete=models.CASCADE)
    menu_category_id = models.CharField(max_length=5, unique=True, primary_key=True)
    menu_category_name = models.CharField(max_length=50)

    def __str__(self):
        return self.menu_category_name  

    def save(self, *args, **kwargs):
        if not self.menu_category_id:
            random_number = str(uuid.uuid4().int)[:3]
            self.menu_category_id = 'mc' + random_number
        super().save(*args, **kwargs)
    
class Menu(models.Model):
    restaurant = models.ForeignKey('Restaurant', on_delete=models.CASCADE)
    menu_id = models.CharField(max_length = 5,unique=True, primary_key=True)
    menu_name = models.CharField(max_length=50)
    menu_photo = models.ImageField(upload_to='media_photos/',default='media_photos/anonymousUserAvatar.jpeg')
    menu_desc = models.TextField(max_length=250,blank=True,null=True)
    menu_price = models.DecimalField(max_digits=10, decimal_places=2)
    menu_quantity = models.PositiveIntegerField(blank=True,null=True)
    menu_availability = models.BooleanField(default=False)
    menu_category_name = models.ForeignKey(MenuCategory, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return self.menu_name
    
    def save(self, *args, **kwargs):
        # if self.menu_quantity != 0:
        #     self.menu_availability = True
        # else:
        #     self.menu_availability = False

        if not self.menu_id:
            random_number = str(uuid.uuid4().int)[:4]
            self.menu_id = 'm'+ random_number
        super().save(*args,**kwargs)

class Cart(models.Model):
    cart_id = models.CharField(max_length=5, unique=True, primary_key=True)
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
    menu = models.ForeignKey('Menu', on_delete=models.CASCADE)
    quantity_order = models.PositiveIntegerField(default=0)
    complete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart ID: {self.cart_id} | Customer: {self.customer.username}"
    
    def save(self, *args, **kwargs):
        if not self.cart_id:
            random_number = str(uuid.uuid4().int)[:3]
            self.cart_id = 'ct' + random_number
        super().save(*args, **kwargs)

class Order(models.Model):
    STATUS_CHOICES = [
        ('P', 'Pending'),
        ('PR', 'In Process'),
        ('Dvy', 'Delivery'),
        ('Dvd', 'Delivered')
    ]
    order_id = models.CharField(max_length=6, unique=True, primary_key=True)
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    restaurant = models.ForeignKey('Restaurant', on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    order_status = models.CharField(max_length=3, choices=STATUS_CHOICES)
    order_note = models.TextField(max_length=250,blank=True,null=True)
    order_total_price = models.DecimalField(max_digits=10, decimal_places=2)
    order_assigned_rider = models.ForeignKey('Rider', null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return f"Order ID: {self.order_id} | Customer: {self.customer.username}"
    
    def save(self, *args, **kwargs):
        if not self.order_status:
            self.order_status = 'P'
        if not self.order_id:
            random_number = str(uuid.uuid4().int)[:3]
            self.order_id = 'odr' + random_number
        super().save(*args, **kwargs)

class OrderItem(models.Model):
    order_item_id = models.CharField(max_length=6, unique=True, primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    menu = models.ForeignKey('Menu', on_delete=models.CASCADE)
    quantity_ordered = models.PositiveIntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.order_item_id:
            random_number = str(uuid.uuid4().int)[:4]
            self.order_item_id = 'oi' + random_number
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Order: {self.order.order_id} | Menu: {self.menu.menu_name}"
    
class Payment(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ('CreditCard', 'Credit Card'),
        # ('PayPal', 'PayPal'),
        # ('BankTransfer', 'Bank Transfer'),
    ]

    payment_id = models.CharField(max_length=6, unique=True, primary_key=True)
    order = models.ForeignKey('Order', on_delete=models.CASCADE)
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.payment_id:
            random_number = str(uuid.uuid4().int)[:3]
            self.payment_id = 'pay' + random_number
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Payment for Order ID: {self.order.order_id} | Customer: {self.customer.username}"

class Feedback(models.Model):
    RATING_CHOICES = [
        (1, '1 - Poor'),
        (2, '2 - Below Average'),
        (3, '3 - Average'),
        (4, '4 - Good'),
        (5, '5 - Excellent'),
    ]
    feedback_id = models.CharField(max_length=8, unique=True, primary_key=True)
    customer = models.ForeignKey('Customer', on_delete=models.CASCADE)
    restaurant = models.ForeignKey('Restaurant', on_delete=models.CASCADE)
    order = models.ForeignKey('Order', on_delete=models.CASCADE)
    rating = models.IntegerField(choices=RATING_CHOICES, validators=[MinValueValidator(1), MaxValueValidator(5)])
    comments = models.TextField(max_length=500, blank=True, null=True)
    feedback_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.feedback_id:
            random_number = str(uuid.uuid4().int)[:4]
            self.feedback_id = 'feed' + random_number
        
        super().save(*args, **kwargs)

        # After saving the feedback, update the corresponding restaurant rating
        restaurant = self.restaurant
        if restaurant:
            average_rating = Feedback.objects.filter(restaurant=restaurant).aggregate(Avg('rating'))['rating__avg']
            restaurant.restaurant_rating = average_rating or 0.0
            restaurant.save()


    def __str__(self):
        return f"Feedback for Order ID: {self.order.order_id} | Customer: {self.customer.username}"

