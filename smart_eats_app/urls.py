# urls.py(app)

from django import views
from django.urls import path
from .import views

urlpatterns = [
    path('changeEmail/',views.changeEmail,name="changeEmail"),
    path('changePhone/',views.changePhone,name="changePhone"),
    path('homepage/',views.homepage,name="homepage"),
    path('userLogout/',views.userLogout,name="userLogout"),

    #####

    path('adminRegister/',views.adminRegister,name="adminRegister"),
    path('adminLogin/',views.adminLogin,name="adminLogin"),
    path('adminDashboard/',views.adminDashboard,name="adminDashboard"),
    path('adminOrder/',views.adminOrder,name="adminOrder"),
    path('adminOrderInfo/<str:pk>',views.adminOrderInfo,name="adminOrderInfo"),
    path('adminListAdmin/',views.adminListAdmin,name="adminListAdmin"),
    path('adminUpdateAdmin/<str:pk>',views.adminUpdateAdmin,name="adminUpdateAdmin"),
    path('adminListRestaurant/',views.adminListRestaurant,name="adminListRestaurant"),
    path('adminUpdateRestaurant/<str:pk>',views.adminUpdateRestaurant,name="adminUpdateRestaurant"),
    path('adminListRider/',views.adminListRider,name="adminListRider"),
    path('adminUpdateRider/<str:pk>',views.adminUpdateRider,name="adminUpdateRider"),


    #####
    path('customerRegister/',views.customerRegister,name="customerRegister"),
    path('customerLogin/',views.customerLogin,name="customerLogin"),
    path('userProfile/',views.userProfile,name="userProfile"),
    path('customerAddress/',views.customerAddress,name="customerAddress"),
    path('changeEmail/',views.changeEmail,name="changeEmail"),
    path('customerRestaurant/',views.customerDisplayRestaurant,name="customerRestaurant"),
    path('customerMenu/<str:pk>',views.customerMenu,name="customerMenu"),
    path('customerAddToCart/',views.customerAddToCart,name="customerAddToCart"),
    path('customerViewCart/<str:pk>',views.customerViewCart,name="customerViewCart"),
    path('customerCartProceed/',views.customerCartProceed,name="customerCartProceed"),
    path('customerGetOrder/',views.customerGetOrder,name="customerGetOrder"),
    path('customerCancelOrder/',views.customerCancelOrder,name="customerCancelOrder"),
    path('customerOrder/<str:pk>',views.customerOrder,name="customerOrder"),
    path('customerPayment/',views.customerPayment,name="customerPayment"),
    path('customerOrderHistory/',views.customerOrderHistory,name="customerOrderHistory"),



    #####
    path('ownerRegister/',views.ownerRegister,name="ownerRegister"),
    path('ownerLogin/',views.ownerLogin,name="ownerLogin"),
    path('restaurantRegister/',views.restaurantRegister,name="restaurantRegister"),
    path('restaurantFeedback/<str:pk>/', views.restaurantFeedback, name='restaurantFeedback'),
    path('ownerListRestaurant/',views.ownerListRestaurant,name="ownerListRestaurant"),
    path('ownerDashboardRestaurant/<str:pk>',views.ownerDashboardRestaurant,name="ownerDashboardRestaurant"),

    path('ownerManageMenuItem/<str:pk>',views.ownerManageMenuItem,name="ownerManageMenuItem"),
    path('ownerAddMenuCategory/<str:pk>',views.ownerAddMenuCategory,name="ownerAddMenuCategory"),
    path('ownerAddMenuItem/<str:pk>',views.ownerAddMenuItem,name="ownerAddMenuItem"),
    path('ownerUpdateMenuItem/<str:pk2>/<str:pk>',views.ownerUpdateMenuItem,name="ownerUpdateMenuItem"),
    path('ownerDeleteMenuItem/<str:pk2>/<str:pk>',views.ownerDeleteMenuItem,name="ownerDeleteMenuItem"),
    path('ownerDeleteMenuCategory/<str:pk>/<str:pk2>',views.ownerDeleteMenuCategory,name="ownerDeleteMenuCategory"),

    path('ownerManageRestaurant/<str:pk>',views.ownerManageRestaurant,name="ownerManageRestaurant"),
    path('ownerRestaurantAddress/<str:pk>',views.ownerRestaurantAddress,name="ownerRestaurantAddress"),
    path('ownerRestaurantSchedule/<str:pk>',views.ownerRestaurantSchedule,name="ownerRestaurantSchedule"),
    path('ownerManageOrder/<str:pk>',views.ownerManageOrder,name="ownerManageOrder"),
    path('ownerUpdateOrder/<str:pk2>/<str:pk>',views.ownerUpdateOrder,name="ownerUpdateOrder"),
    path('ownerUpdateOrderStatus/<str:pk2>/<str:pk>',views.ownerUpdateOrderStatus,name="ownerUpdateOrderStatus"),
    path('ownerOrderHistory/<str:pk>',views.ownerOrderHistory,name="ownerOrderHistory"),
    path('ownerManageFeedback/<str:pk>',views.ownerManageFeedback,name="ownerManageFeedback"),


    #####
    path('riderRegister/',views.riderRegister,name="riderRegister"),
    path('riderLogin/',views.riderLogin,name="riderLogin"),
    path('riderHomepage/',views.riderHomepage,name="riderHomepage"),
    path('riderOrder/<str:pk>',views.riderOrder,name="riderOrder"),
    path('riderUpdateOrderStatusToDelivery/<str:pk>',views.riderUpdateOrderStatusToDelivery,name="riderUpdateOrderStatusToDelivery"),
    path('riderUpdateOrderStatusToDelivered/<str:pk>',views.riderUpdateOrderStatusToDelivered,name="riderUpdateOrderStatusToDelivered"),
    path('riderUpdateOrderAvailableStatusToTrue/',views.riderUpdateOrderAvailableStatusToTrue,name="riderUpdateOrderAvailableStatusToTrue"),
    path('riderUpdateOrderAvailableStatusToFalse/',views.riderUpdateOrderAvailableStatusToFalse,name="riderUpdateOrderAvailableStatusToFalse"),
]