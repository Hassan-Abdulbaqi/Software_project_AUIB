from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Sum, Count
from .forms import CustomUserCreationForm, CustomAuthenticationForm, OrderForm, LocationForm
from .models import Service, Order, User

def intro(request):
    return render(request, 'intro.html')

def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_staff:
                return redirect('admin_dashboard')
            return redirect('dashboard')
    else:
        form = CustomAuthenticationForm()
    return render(request, 'login.html', {'form': form})

@login_required
def dashboard(request):
    if request.user.is_staff:
        return redirect('admin_dashboard')
    return render(request, 'dashboard.html')

@login_required
def service_detail(request, service_name):
    # Ensure service exists or 404
    service = get_object_or_404(Service, name=service_name)
    
    if request.method == 'POST':
        amount = float(request.POST.get('amount'))
        # Create initial order
        total_cost = amount * float(service.unit_price)
        order = Order.objects.create(
            user=request.user,
            service=service,
            amount=amount,
            total_cost=total_cost,
            final_total=total_cost, # Will add delivery later
            status='pending'
        )
        return redirect('location', order_id=order.id)
        
    return render(request, 'service_detail.html', {'service': service})

@login_required
def location_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if request.method == 'POST':
        location = request.POST.get('location')
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')
        
        order.location = location
        if latitude and longitude:
            try:
                order.latitude = float(latitude)
                order.longitude = float(longitude)
            except ValueError:
                pass
                
        order.save()
        return redirect('checkout', order_id=order.id)
    return render(request, 'location.html', {'order': order})

@login_required
def checkout(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # Calculate totals
    delivery_cost = 5000 # Fixed delivery cost for example
    order.delivery_cost = delivery_cost
    order.final_total = order.total_cost + delivery_cost
    
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        notes = request.POST.get('notes')
        
        order.payment_method = payment_method
        order.notes = notes
        order.status = 'processing' # Confirmed
        order.delivery_time_estimate = "30-45 mins"
        order.save()
        return redirect('orders')
        
    return render(request, 'checkout.html', {'order': order})

@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders.html', {'orders': orders})

@login_required
def order_tracking(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'order_tracking.html', {'order': order})

@login_required
def profile(request):
    return render(request, 'profile.html')

@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    # Stats
    total_orders = Order.objects.count()
    total_revenue = Order.objects.filter(status='completed').aggregate(Sum('final_total'))['final_total__sum'] or 0
    pending_orders = Order.objects.filter(status='pending').count()
    
    # Orders by service
    orders_by_service = Order.objects.values('service__name').annotate(count=Count('id'))
    
    # Recent orders
    recent_orders = Order.objects.select_related('user', 'service').order_by('-created_at')

    if request.method == 'POST':
        order_id = request.POST.get('order_id')
        new_status = request.POST.get('status')
        if order_id and new_status:
            order = get_object_or_404(Order, id=order_id)
            order.status = new_status
            order.save()
            return redirect('admin_dashboard')

    context = {
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'pending_orders': pending_orders,
        'orders_by_service': orders_by_service,
        'recent_orders': recent_orders,
    }
    return render(request, 'admin_dashboard.html', context)
