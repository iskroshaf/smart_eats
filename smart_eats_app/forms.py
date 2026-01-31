#forms.py(app)

from django import forms
from django.contrib.auth.forms import UserCreationForm,UserChangeForm
from .models import Admin, CustomUser, Customer, Order, Payment, Restaurant,Owner,MenuCategory,Menu, RestaurantSchedule, Rider
from django.forms import ModelForm, SelectDateWidget, FileInput, Textarea


class AdminCreationForm(UserCreationForm):

    username = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
        )

    email = forms.EmailField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Email'})
        )

    password1 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'})
        )
    
    password2 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'})
        )
    
    phone_number = forms.CharField(
        label= '',
        widget=forms.TextInput(attrs={'placeholder': 'Phone Number (e.g., 0123456789)'}),
        )
        
    class Meta:
        model = Admin
        fields = ['username','email','password1', 'password2','phone_number']

class CustomerCreationForm(UserCreationForm):

    username = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
        )

    email = forms.EmailField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Email'})
        )

    password1 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'})
        )
    
    password2 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'})
        )

    class Meta:
        model = Customer
        fields = ['username','email','password1', 'password2']
        

class OwnerCreationForm(UserCreationForm):
    username = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
        )

    email = forms.EmailField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Email'})
        )

    password1 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'})
        )
    
    password2 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'})
        )

    phone_number = forms.CharField(
        label= '',
        widget=forms.TextInput(attrs={'placeholder': 'Phone Number (e.g., 0123456789)'}),
        )
        
    class Meta:
        model = Owner
        fields = ['username','email','password1', 'password2','phone_number']

class RiderCreationForm(UserCreationForm):
    username = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
        )

    email = forms.EmailField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Email'})
        )

    password1 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'})
        )
    
    password2 = forms.CharField(
        label='',
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm Password'}),
        )

    phone_number = forms.CharField(
        label= '',
        widget=forms.TextInput(attrs={'placeholder': 'Phone Number (e.g., 0123456789)'}),
        )
    
    rider_vehicle_type = forms.ChoiceField(
        label='',
        choices=[('', 'Select Vehicle Type')] + Rider.VEHICLE_CHOICES,
        widget=forms.Select(attrs={'placeholder': 'Vehicle Type'})
    )
    
    rider_license_plate = forms.CharField(
        label= '',
        widget=forms.TextInput(attrs={'placeholder': 'License Plate'})
        )
        
    class Meta:
        model = Rider
        fields = ['username','email','password1', 'password2','phone_number','rider_vehicle_type','rider_license_plate']

class RestaurantForm(ModelForm):
    restaurant_name = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Restaurant Name'}),
        )
    
    restaurant_bg_photo = forms.ImageField(
        label= '',
        widget=FileInput,
        required=False
        )
    
    restaurant_logo = forms.ImageField(
        label= '',
        widget=FileInput,
        required=False
        )
    
    restaurant_phone_number = forms.CharField(
        label= '',
        widget=forms.TextInput(attrs={'placeholder': ' Phone Number (e.g., 0123456789)'}),
        )
    
    restaurant_halal_status = forms.ChoiceField(
        label='',
        choices=Restaurant.HALAL_STATUS_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'radio_button'}),
        )

    restaurant_cuisine_type = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Cuisine Type'}),
        )
    
    restaurant_desc = forms.CharField(
        required=False,
        label='',
        widget=forms.Textarea(attrs={'rows': 3,'placeholder': 'Description'})
        )
    
    restaurant_delivery_fee = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Delivery Fee (RM)'}),
    )

    street1 = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Street 1'}),
    )
    street2 = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Street 2'}),
    )
        
    city = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'City'}),
    )
        
    restaurant_state = forms.ChoiceField(
        label='',
        choices=[('', 'Select State')] + list(Restaurant.MALAYSIA_STATE_CHOICES),
        widget=forms.Select(),
    )
        
    zip_code = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Zip Code'}),
    )

    class Meta:
        model = Restaurant
        fields = ['restaurant_name', 'restaurant_bg_photo','restaurant_phone_number','restaurant_halal_status','restaurant_cuisine_type','restaurant_logo','restaurant_desc','restaurant_delivery_fee','restaurant_state','street1', 'street2', 'city', 'zip_code']

class UpdateRestaurantForm(ModelForm):
    restaurant_name = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Restaurant Name'}),
        )
    
    restaurant_bg_photo = forms.ImageField(
        label= '',
        widget=FileInput,
        required=False
        )
    
    restaurant_logo = forms.ImageField(
        label= '',
        widget=FileInput,
        required=False
        )
    
    restaurant_phone_number = forms.CharField(
        label= '',
        widget=forms.TextInput(attrs={'placeholder': ' Phone Number (e.g., 0123456789)'}),
        )
    
    restaurant_halal_status = forms.ChoiceField(
        label='',
        choices=Restaurant.HALAL_STATUS_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'radio_button'}),
        )

    restaurant_cuisine_type = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Cuisine Type'}),
        )
    
    restaurant_desc = forms.CharField(
        required=False,
        label='',
        widget=forms.Textarea(attrs={'rows': 3,'placeholder': 'Description'})
        )
    
    restaurant_delivery_fee = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Delivery Fee (RM)'}),
    )

    class Meta:
        model = Restaurant
        fields = ['restaurant_name', 'restaurant_bg_photo','restaurant_phone_number','restaurant_halal_status','restaurant_cuisine_type','restaurant_logo','restaurant_desc','restaurant_delivery_fee']

class RestaurantAddressForm(ModelForm):

    street1 = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Street 1'}),
    )
    street2 = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Street 2'}),
    )
        
    city = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'City'}),
    )
        
    restaurant_state = forms.ChoiceField(
        label='',
        choices=[('', 'Select State')] + list(Restaurant.MALAYSIA_STATE_CHOICES),
        widget=forms.Select(),
    )
        
    zip_code = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Zip Code'}),
    )

    class Meta:
        model = Restaurant
        fields = ['restaurant_state','street1', 'street2', 'city', 'zip_code']


class MenuCategoryForm(ModelForm):

    menu_category_name = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Menu Category Name'}),
    )
            
    class Meta:
        model = MenuCategory
        fields = ['menu_category_name']

class MenuForm(ModelForm):
    menu_name = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Menu Name'}),
    )
    menu_price = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Price'}),
    )
    menu_availability = forms.BooleanField(
        label='',
        widget=forms.CheckboxInput,
        required=False
    )
    menu_photo= forms.ImageField(
        required=False,
        widget=FileInput,
        )
    
    menu_desc = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'Description'})
        )
    
    menu_category_name = forms.ModelChoiceField(
        label='',
        queryset=MenuCategory.objects.all(),  
        empty_label='Select Menu Category',
        required=False
    )

    class Meta:
        model = Menu
        fields = ['menu_name','menu_photo','menu_desc','menu_price','menu_quantity','menu_category_name','menu_availability']


class CustomerProfileUpdateForm(UserChangeForm):

    first_name = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': ''}),
        required=False
    )

    last_name = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': ''}),
        required=False
    )

    birthdate = forms.DateField(
        label='',
        widget=SelectDateWidget(years=range(1900, 2050),
         attrs={'class': 'birthdate-field'}),
        required=False
    )

    gender = forms.ChoiceField(
        label='',
        choices=Customer.GENDER_CHOICES, 
        required=False,
        widget=forms.RadioSelect,
    )

    photo_avatar = forms.ImageField(
        required=False,
        widget=FileInput,
    )

    class Meta:
        model = Customer
        fields = ('first_name', 'last_name', 'birthdate','gender','photo_avatar')

class CustomerUpdateAddressForm(forms.ModelForm):
    
    street1 = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Street 1'}),
    )
    street2 = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Street 2'}),
    )
        
    city = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'City'}),
    )
        
    state = forms.ChoiceField(
        label='',
        choices=[('', 'Select State')] + list(Customer.MALAYSIA_STATE_CHOICES),
        widget=forms.Select(),
    )
        
    zip_code = forms.CharField(
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Zip Code'}),
    )
        
    class Meta:
        model = Customer
        fields = ['street1', 'street2', 'city', 'state', 'zip_code']

class UserChangeEmailForm(UserChangeForm):
    email = forms.EmailField(label="New Email", required=True)

    class Meta:
        model = CustomUser
        fields = ('email',)

    def clean_email(self):
        new_email = self.cleaned_data['email']
        existing_email = CustomUser.objects.exclude(pk=self.instance.pk).filter(email=new_email)
        if existing_email.exists():
            raise forms.ValidationError('This email address is already in use.')
        return new_email
    
class UserChangePhoneForm(UserChangeForm):
    phone_number = forms.CharField(
        label='Phone Number',
        required=True
    )
    class Meta:
        model = CustomUser
        fields = ('phone_number',) 


class RestaurantScheduleForm(forms.ModelForm):

    monday = forms.BooleanField(
        label='Monday',
        widget=forms.CheckboxInput,
        required=False,
    )
    tuesday = forms.BooleanField(
        label='Tuesday',
        widget=forms.CheckboxInput,
        required=False,
    )
    wednesday = forms.BooleanField(
        label='Wednesday',
        widget=forms.CheckboxInput,
        required=False,
    )
    thursday = forms.BooleanField(
        label='Thursday',
        widget=forms.CheckboxInput,
        required=False,
    )
        
    friday = forms.BooleanField(
        label='Friday',
        widget=forms.CheckboxInput,
        required=False,
    )
    saturday = forms.BooleanField(
        label='Saturday',
        widget=forms.CheckboxInput,
        required=False,
    )
    sunday = forms.BooleanField(
        label='Sunday',
        widget=forms.CheckboxInput,
        required=False,
    )

    open_hours = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'}),
        required=False,
    )

    close_hours = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'}),
        required=False,
    )

    is_open = forms.BooleanField(
        widget=forms.CheckboxInput,
        required=False,
    )
    class Meta:
        model = RestaurantSchedule
        fields = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday', 'open_hours', 'close_hours', 'is_open']

class PaymentForm(forms.ModelForm):

    payment_method = forms.ChoiceField(
        label='',
        choices=[('', 'Select Payment Type')] + Payment.PAYMENT_METHOD_CHOICES,
        required=True
    )
    
    class Meta:
        model = Payment
        fields = ['payment_method','amount_paid']

class UpdateOrderStatusForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['order_status']

class UpdateRiderAvailability(forms.ModelForm):
    class Meta:
        model = Rider
        fields = ['rider_availability']

class UpdateAdminStatus(forms.ModelForm):
    class Meta:
        model = Admin
        fields = ['status']

class UpdateRestaurantStatus(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ['restaurant_status']

class UpdateRiderStatus(forms.ModelForm):
    class Meta:
        model = Rider
        fields = ['status']

