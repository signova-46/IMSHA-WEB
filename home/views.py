from django.shortcuts import render

# Create your views here.


def home(request):
    return render(request,"home.html",)

def collection(request):
    return render(request,"collection.html")

def contact(request):
    return render(request,"contact.html")

def story(request):
    return render(request,"story.html")

def product_details(request):
    return render(request,"product_details.html")

def cart(request):
    return render(request,"cart.html")

def checkout(request):
    return render(request,"checkout.html")

def order(request):
    return render(request,"order_confirmation.html")

def tracking(request):
    return render(request,"tracking.html")

def reviews(request):
    return render(request,"review.html")

def login(request):
    return render(request,"login.html")

def register(request):
    return render(request,"register.html")

def reset(request):
    return render(request,"reset.html")

def account(request):
    return render(request,"account.html")

def my_reviews(request):
    return render(request,"my_reviews.html")

def my_order(request):
    return render(request,"order.html")

def saved_address(request):
    return render(request,"saved_addresses.html")

def personal_information(request):
    return render(request,"personal_info.html")

def settings(request):
    return render(request,"acc_settings.html")

def admin_dashboard(request):
    return render(request, "admin_panel/dashboard.html")

def admin_products(request):
    return render(request, "admin_panel/products.html")

def admin_add_product(request):
    return render(request, "admin_panel/add_product.html") 

def admin_categories(request):
    return render(request, "admin_panel/categories.html")

def admin_custom_requests(request):
    return render(request, "admin_panel/custom_requests.html")

def admin_customers(request):
    return render(request, "admin_panel/customers.html")

def admin_orders(request):
    return render(request, "admin_panel/orders.html")

def admin_discounts(request):
    return render(request, "admin_panel/discounts.html")

def admin_reviews(request):
    return render(request, "admin_panel/reviews.html")

def admin_tester_box(request):
    return render(request, "admin_panel/tester_box.html")

def admin_settings(request):
    return render(request, "admin_panel/settings.html")