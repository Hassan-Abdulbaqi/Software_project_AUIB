from django.test import TestCase, Client
from django.urls import reverse
from decimal import Decimal
from .models import User, Service, Order
from .forms import CustomUserCreationForm, OrderForm, LocationForm


class UserModelTest(TestCase):
    """Tests for the User model"""
    
    def test_create_user(self):
        """Test creating a user with mobile number"""
        user = User.objects.create_user(
            username='testuser',
            mobile='0912345678',
            password='testpass123'
        )
        self.assertEqual(user.mobile, '0912345678')
        self.assertTrue(user.check_password('testpass123'))
    
    def test_user_str_representation(self):
        """Test the string representation of User"""
        user = User.objects.create_user(
            username='testuser',
            mobile='0912345678',
            password='testpass123'
        )
        self.assertEqual(str(user), '0912345678')
    
    def test_user_full_name(self):
        """Test user with full name"""
        user = User.objects.create_user(
            username='testuser',
            mobile='0912345678',
            password='testpass123',
            full_name='Test User'
        )
        self.assertEqual(user.full_name, 'Test User')


class ServiceModelTest(TestCase):
    """Tests for the Service model"""
    
    def setUp(self):
        self.service = Service.objects.create(
            name='electricity',
            unit_price=Decimal('200.00'),
            unit_name='kW'
        )
    
    def test_service_creation(self):
        """Test creating a service"""
        self.assertEqual(self.service.name, 'electricity')
        self.assertEqual(self.service.unit_price, Decimal('200.00'))
        self.assertEqual(self.service.unit_name, 'kW')
    
    def test_service_str_representation(self):
        """Test the string representation of Service"""
        self.assertEqual(str(self.service), 'Electricity')
    
    def test_service_choices(self):
        """Test that only valid service choices are accepted"""
        water_service = Service.objects.create(
            name='water',
            unit_price=Decimal('50.00'),
            unit_name='Liters'
        )
        self.assertEqual(water_service.get_name_display(), 'Water')


class OrderModelTest(TestCase):
    """Tests for the Order model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            mobile='0912345678',
            password='testpass123'
        )
        self.service = Service.objects.create(
            name='electricity',
            unit_price=Decimal('200.00'),
            unit_name='kW'
        )
        self.order = Order.objects.create(
            user=self.user,
            service=self.service,
            amount=Decimal('10.00'),
            total_cost=Decimal('2000.00'),
            delivery_cost=Decimal('5000.00'),
            final_total=Decimal('7000.00'),
            payment_method='cash',
            status='pending'
        )
    
    def test_order_creation(self):
        """Test creating an order"""
        self.assertEqual(self.order.user, self.user)
        self.assertEqual(self.order.service, self.service)
        self.assertEqual(self.order.amount, Decimal('10.00'))
        self.assertEqual(self.order.status, 'pending')
    
    def test_order_str_representation(self):
        """Test the string representation of Order"""
        expected = f"Order #{self.order.id} - 0912345678"
        self.assertEqual(str(self.order), expected)
    
    def test_order_default_status(self):
        """Test that default order status is pending"""
        order = Order.objects.create(
            user=self.user,
            service=self.service,
            amount=Decimal('5.00'),
            total_cost=Decimal('1000.00'),
            final_total=Decimal('1000.00'),
        )
        self.assertEqual(order.status, 'pending')
    
    def test_order_status_update(self):
        """Test updating order status"""
        self.order.status = 'processing'
        self.order.save()
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, 'processing')


class CustomUserCreationFormTest(TestCase):
    """Tests for the CustomUserCreationForm"""
    
    def test_valid_form(self):
        """Test form with valid data"""
        form_data = {
            'mobile': '0912345678',
            'username': 'testuser',
            'full_name': 'Test User',
            'password1': 'testpass123',
            'password2': 'testpass123',
        }
        form = CustomUserCreationForm(data=form_data)
        self.assertTrue(form.is_valid())
    
    def test_form_without_mobile(self):
        """Test form without mobile number"""
        form_data = {
            'username': 'testuser',
            'full_name': 'Test User',
            'password1': 'testpass123',
            'password2': 'testpass123',
        }
        form = CustomUserCreationForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn('mobile', form.errors)
    
    def test_password_mismatch(self):
        """Test form with mismatched passwords"""
        form_data = {
            'mobile': '0912345678',
            'username': 'testuser',
            'full_name': 'Test User',
            'password1': 'testpass123',
            'password2': 'wrongpass',
        }
        form = CustomUserCreationForm(data=form_data)
        self.assertFalse(form.is_valid())


class OrderFormTest(TestCase):
    """Tests for the OrderForm"""
    
    def test_valid_amount(self):
        """Test form with valid amount"""
        form = OrderForm(data={'amount': Decimal('10.00')})
        self.assertTrue(form.is_valid())
    
    def test_missing_amount(self):
        """Test form without amount"""
        form = OrderForm(data={})
        self.assertFalse(form.is_valid())


class ViewsTest(TestCase):
    """Tests for views"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            mobile='0912345678',
            password='testpass123'
        )
        self.service = Service.objects.create(
            name='electricity',
            unit_price=Decimal('200.00'),
            unit_name='kW'
        )
    
    def test_intro_view(self):
        """Test intro page loads successfully"""
        response = self.client.get(reverse('intro'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'intro.html')
    
    def test_signup_view_get(self):
        """Test signup page loads successfully"""
        response = self.client.get(reverse('signup'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'signup.html')
    
    def test_login_view_get(self):
        """Test login page loads successfully"""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'login.html')
    
    def test_dashboard_requires_login(self):
        """Test dashboard redirects unauthenticated users"""
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_dashboard_with_login(self):
        """Test dashboard accessible after login"""
        self.client.login(username='0912345678', password='testpass123')
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'dashboard.html')
    
    def test_service_detail_view(self):
        """Test service detail page"""
        self.client.login(username='0912345678', password='testpass123')
        response = self.client.get(reverse('service_detail', args=['electricity']))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'service_detail.html')
    
    def test_order_list_view(self):
        """Test order list page"""
        self.client.login(username='0912345678', password='testpass123')
        response = self.client.get(reverse('orders'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'orders.html')
    
    def test_profile_view(self):
        """Test profile page"""
        self.client.login(username='0912345678', password='testpass123')
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'profile.html')
    
    def test_signup_creates_user(self):
        """Test successful signup creates a user"""
        response = self.client.post(reverse('signup'), {
            'mobile': '0987654321',
            'username': 'newuser',
            'full_name': 'New User',
            'password1': 'newpass123',
            'password2': 'newpass123',
        })
        self.assertEqual(response.status_code, 302)  # Redirect after signup
        self.assertTrue(User.objects.filter(mobile='0987654321').exists())
    
    def test_create_order_flow(self):
        """Test creating an order via service detail"""
        self.client.login(username='0912345678', password='testpass123')
        response = self.client.post(
            reverse('service_detail', args=['electricity']),
            {'amount': '10'}
        )
        self.assertEqual(response.status_code, 302)  # Redirect to location
        self.assertTrue(Order.objects.filter(user=self.user).exists())


class AdminDashboardTest(TestCase):
    """Tests for admin dashboard"""
    
    def setUp(self):
        self.client = Client()
        self.admin_user = User.objects.create_user(
            username='adminuser',
            mobile='0911111111',
            password='adminpass123',
            is_staff=True
        )
        self.regular_user = User.objects.create_user(
            username='regularuser',
            mobile='0922222222',
            password='userpass123'
        )
    
    def test_admin_dashboard_requires_staff(self):
        """Test admin dashboard requires staff status"""
        self.client.login(username='0922222222', password='userpass123')
        response = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(response.status_code, 302)  # Redirect non-staff
    
    def test_admin_dashboard_accessible_by_staff(self):
        """Test admin dashboard accessible by staff"""
        self.client.login(username='0911111111', password='adminpass123')
        response = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'admin_dashboard.html')
