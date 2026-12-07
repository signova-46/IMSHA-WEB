"""
URL configuration for Imsha project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from home.views import home, collection, contact, story, product_details, cart, checkout, order, tracking, reviews, login, register, reset, account, my_order, saved_address, settings, personal_information, my_reviews, admin_dashboard,admin_products,admin_add_product,admin_categories,admin_custom_requests,admin_customers,admin_orders,admin_discounts,admin_reviews,admin_tester_box,admin_settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name="home"),
    path('collection/',collection, name="collection"),
    path('contact/',contact, name="contact"),
    path('story/',story,name="story"),
    path('product_details/',product_details,name="product_details"),
    path('cart/',cart,name="cart"),
    path('checkout/',checkout,name="checkout"),
    path('order_confirmation/',order,name="order"),
    path('track_order/',tracking,name="tracking"),
    path('reviews/',reviews,name="reviews"),
    path('login/',login,name="login"),
    path('register/',register,name="register"),
    path('reset_password/',reset,name="reset"),
    path('account/',account,name="account"),
    path('account/my_orders/',my_order,name="my_order"),
    path('account/addresses/',saved_address,name="saved_address"),
    path('account/profile/',personal_information,name="personal_info"),
    path('account/reviews/',my_reviews,name="my_reviews"),
    path('account/settings/',settings,name="acc_settings"),
    path('admin-panel/', admin_dashboard, name='admin_dashboard'),
    path('admin-panel/products/', admin_products, name='admin_products'),
    path('admin-panel/products/add/', admin_add_product, name='admin_add_product'),
    path('admin-panel/categories/', admin_categories, name='admin_categories'),
    path('admin-panel/custom-requests/', admin_custom_requests, name='admin_custom_requests'),
    path('admin-panel/customers/',admin_customers, name='admin_customers'),
    path('admin-panel/orders/',admin_orders, name='admin_orders'),
    path('admin-panel/discounts/', admin_discounts, name='admin_discounts'),
    path('admin-panel/reviews/',admin_reviews, name='admin_reviews'),
    path('admin-panel/tester-box/',admin_tester_box, name='admin_tester_box'),
    path('admin-panel/settings/',admin_settings,name='admin_settings')
]
