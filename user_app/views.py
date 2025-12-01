from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse, HttpResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Category, CartItem,Order,UserProfile
def home(request):
    return render(request,"home.html")
# -----------------:------------
# Registration
# -----------------------------
def Register_user(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            return render(request, 'register.html', {'error': 'Passwords do not match!'})

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already taken!'})

        User.objects.create_user(username=username, email=email, password=password)
        return redirect('session_login')

    return render(request, 'register.html')


# -----------------------------
# Login
# -----------------------------
def session_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            request.session['username'] = user.username
            login(request, user)
            return redirect('session_dashboard')
        else:
            return render(request, 'login.html', {"error": "Invalid username or password"})

    return render(request, 'login.html')


# -----------------------------
# Dashboard + Recently Viewed
# -----------------------------
@login_required(login_url='session_login')
def session_dashboard(request):
    username = request.session.get('username')
    products = Product.objects.all()

    # Get session data, convert to int
    recently_viewed_ids = request.session.get('recently_viewed', [])
    recently_viewed_ids = [int(i) for i in recently_viewed_ids]

    # Fetch product objects
    recently_viewed_products = Product.objects.filter(id__in=recently_viewed_ids)

    # Sort products based on order stored in session
    recently_viewed_products = sorted(
        recently_viewed_products,
        key=lambda x: recently_viewed_ids.index(x.id)
    )
    print("SESSION RAW:", request.session.get('recently_viewed'))
    print("Username:", request.user)
    print("Authenticated:", request.user.is_authenticated)
    print("Products from DB:", recently_viewed_products)


    return render(request, 'dashboard.html', {
        'username': username,
        'products': products,
        'recently_viewed': recently_viewed_products
    })


# -----------------------------
# Logout
# -----------------------------
def session_logout(request):
    logout(request)
    return redirect('session_login')


# -----------------------------
# Session Key helper
# -----------------------------
def _get_session_key(request):
    session_key = request.session.session_key
    if not session_key:
        request.session.create()
    return request.session.session_key


# -----------------------------
# Product List Page
# -----------------------------
def product_list(request):
    qs = Product.objects.filter(is_active=True)
    category_slug = request.GET.get('category')

    if category_slug:
        qs = qs.filter(category__slug=category_slug)

    categories = Category.objects.all()

    return render(request, 'product_list.html', {
        'products': qs,
        'categories': categories
    })


# -----------------------------
# Product Detail + Recently Viewed 
# -----------------------------
def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)

    viewed = request.session.get('recently_viewed', [])

    if product.id in viewed:
        viewed.remove(product.id)

    viewed.insert(0, product.id)

    request.session['recently_viewed'] = viewed[:3]

    return render(request, 'product_detail.html', {'product': product})


# -----------------------------
# Add to Cart
# -----------------------------
@login_required(login_url='session_login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect("view_cart")


# -----------------------------
# View Cart
# -----------------------------
@login_required(login_url='session_login')
def view_cart(request):
    items = CartItem.objects.filter(user=request.user)
    total = sum(item.total_price for item in items)

    return render(request, 'cart.html', {
        "cart_items": items,
        "cart_total": total
    })


# -----------------------------
# Update Cart
# -----------------------------
@login_required(login_url='session_login')
def update_cart(request, cart_id):
    item = get_object_or_404(CartItem, id=cart_id, user=request.user)

    if request.method == "POST":
        qty = int(request.POST['quantity'])
        if qty > 0:
            item.quantity = qty
            item.save()

    return redirect("view_cart")


# -----------------------------
# Remove Cart Item
# -----------------------------
@login_required(login_url='session_login')
def remove_cart(request, cart_id):
    item = get_object_or_404(CartItem, id=cart_id, user=request.user)
    item.delete()
    return redirect("view_cart")



@login_required(login_url='session_login')
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'order_history.html', {
        'orders': orders
    })


# -----------------------------
# Checkout
# -----------------------------
@login_required(login_url='session_login')
def checkout(request):
    user = None
    if request.session.get('username'):
        try:
            user = User.objects.get(username=request.session['username'])
        except User.DoesNotExist:
            pass
    items_list = []

    for item in CartItem.objects.filter(user=request.user):
        items_list.append({
            "id": item.product.id,
            "name": item.product.name,
            "qty": item.quantity,
            "price": str(item.product.price)
        })

    order = Order.objects.create(
        user=request.user,
        items=items_list,
        total=sum(item.total_price for item in CartItem.objects.filter(user=request.user))
    )

    if user:
        CartItem.objects.filter(user=user).delete()
    else:
        session_key = _get_session_key(request)
        CartItem.objects.filter(session_key=session_key).delete()

    return render(request, 'checkout_success.html')
@login_required(login_url='session_login')
def profile(request):
    profile = UserProfile.objects.get(user=request.user)
    return render(request, "profile.html", {"profile": profile})
@login_required(login_url='session_login')
def update_profile(request):
    profile = UserProfile.objects.get(user=request.user)

    if request.method == "POST":
        profile.phone = request.POST.get("phone")
        profile.address = request.POST.get("address")
        profile.save()
        messages.success(request, "Profile updated successfully!")
        return redirect("profile")

    return render(request, "profile_update.html", {"profile": profile})


