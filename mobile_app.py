"""
Group 12 Bank - Mobile Application
Kivy-based mobile version for Android APK
"""

import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.scrollview import ScrollView
from kivy.uix.image import Image
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.utils import platform

# Import banking modules if available
try:
    from banking_app.core.auth.user_manager import UserManager
    from banking_app.core.accounts.base import Account
    BANKING_MODULES_AVAILABLE = True
except ImportError:
    BANKING_MODULES_AVAILABLE = False
    print("Banking modules not available, using mock data")

# Initialize user manager
if BANKING_MODULES_AVAILABLE:
    user_manager = UserManager()
else:
    user_manager = None


class LoginScreen(Screen):
    """Login screen for mobile app"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.setup_ui()
    
    def setup_ui(self):
        """Setup login screen UI"""
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Header
        header = BoxLayout(orientation='vertical', size_hint_y=0.3)
        title = Label(
            text='Group 12 Bank',
            font_size='32sp',
            bold=True,
            color=(0.12, 0.23, 0.37, 1)  # Primary color
        )
        subtitle = Label(
            text='Mobile Banking',
            font_size='16sp',
            color=(0.42, 0.35, 0.42, 1)
        )
        header.add_widget(title)
        header.add_widget(subtitle)
        
        # Login form
        form = GridLayout(cols=1, spacing=15, size_hint_y=0.4)
        
        # Username
        username_label = Label(
            text='Username',
            font_size='16sp',
            size_hint_y=0.3
        )
        self.username_input = TextInput(
            hint_text='Enter username',
            multiline=False,
            font_size='16sp',
            size_hint_y=0.7
        )
        
        # Password
        password_label = Label(
            text='Password',
            font_size='16sp',
            size_hint_y=0.3
        )
        self.password_input = TextInput(
            hint_text='Enter password',
            password=True,
            multiline=False,
            font_size='16sp',
            size_hint_y=0.7
        )
        
        # Login button
        self.login_button = Button(
            text='Login',
            font_size='18sp',
            size_hint_y=0.6,
            background_color=(0.12, 0.23, 0.37, 1)
        )
        self.login_button.bind(on_press=self.login)
        
        # Register button
        self.register_button = Button(
            text='Create Account',
            font_size='16sp',
            size_hint_y=0.4,
            background_color=(0.42, 0.35, 0.42, 1)
        )
        self.register_button.bind(on_press=self.go_to_register)
        
        # Add to form
        form.add_widget(username_label)
        form.add_widget(self.username_input)
        form.add_widget(password_label)
        form.add_widget(self.password_input)
        form.add_widget(self.login_button)
        form.add_widget(self.register_button)
        
        # Demo credentials
        demo_label = Label(
            text='Demo: username=demo, password=demo123',
            font_size='12sp',
            color=(0.5, 0.5, 0.5, 1),
            size_hint_y=0.2
        )
        
        # Add to main layout
        layout.add_widget(header)
        layout.add_widget(form)
        layout.add_widget(demo_label)
        
        self.add_widget(layout)
    
    def login(self, instance):
        """Handle login"""
        username = self.username_input.text.strip()
        password = self.password_input.text.strip()
        
        if not username or not password:
            self.show_popup('Error', 'Please enter both username and password')
            return
        
        try:
            if BANKING_MODULES_AVAILABLE and user_manager:
                user = user_manager.authenticate_user(username, password)
                if user:
                    # Store user data
                    App.get_running_app().current_user = {
                        'user_id': user.user_id,
                        'username': user.username,
                        'full_name': user.full_name,
                        'email': user.email
                    }
                    self.manager.current = 'dashboard'
                else:
                    self.show_popup('Error', 'Invalid credentials')
            else:
                # Mock authentication
                if username == "demo" and password == "demo123":
                    App.get_running_app().current_user = {
                        'user_id': 'DEMO_USER',
                        'username': 'demo',
                        'full_name': 'Demo User',
                        'email': 'demo@group12bank.com'
                    }
                    self.manager.current = 'dashboard'
                else:
                    self.show_popup('Error', 'Invalid credentials')
        except Exception as e:
            self.show_popup('Error', f'Login error: {str(e)}')
    
    def go_to_register(self, instance):
        """Go to registration screen"""
        self.manager.current = 'register'
    
    def show_popup(self, title, message):
        """Show popup message"""
        popup = Popup(
            title=title,
            content=Label(text=message, text_size=(300, None)),
            size_hint=(0.8, 0.4)
        )
        popup.open()


class RegisterScreen(Screen):
    """Registration screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.setup_ui()
    
    def setup_ui(self):
        """Setup registration screen UI"""
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Header
        title = Label(
            text='Create Account',
            font_size='24sp',
            bold=True,
            color=(0.12, 0.23, 0.37, 1),
            size_hint_y=0.2
        )
        
        # Form
        form = GridLayout(cols=1, spacing=10, size_hint_y=0.6)
        
        # Full name
        name_label = Label(text='Full Name', font_size='14sp', size_hint_y=0.3)
        self.name_input = TextInput(hint_text='Enter full name', multiline=False, size_hint_y=0.7)
        
        # Username
        username_label = Label(text='Username', font_size='14sp', size_hint_y=0.3)
        self.username_input = TextInput(hint_text='Choose username', multiline=False, size_hint_y=0.7)
        
        # Email
        email_label = Label(text='Email', font_size='14sp', size_hint_y=0.3)
        self.email_input = TextInput(hint_text='Enter email', multiline=False, size_hint_y=0.7)
        
        # Password
        password_label = Label(text='Password', font_size='14sp', size_hint_y=0.3)
        self.password_input = TextInput(hint_text='Choose password', password=True, multiline=False, size_hint_y=0.7)
        
        # Buttons
        buttons = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=0.2)
        
        self.register_button = Button(
            text='Register',
            font_size='16sp',
            background_color=(0.12, 0.23, 0.37, 1)
        )
        self.register_button.bind(on_press=self.register)
        
        self.back_button = Button(
            text='Back to Login',
            font_size='16sp',
            background_color=(0.42, 0.35, 0.42, 1)
        )
        self.back_button.bind(on_press=self.go_to_login)
        
        buttons.add_widget(self.register_button)
        buttons.add_widget(self.back_button)
        
        # Add to form
        form.add_widget(name_label)
        form.add_widget(self.name_input)
        form.add_widget(username_label)
        form.add_widget(self.username_input)
        form.add_widget(email_label)
        form.add_widget(self.email_input)
        form.add_widget(password_label)
        form.add_widget(self.password_input)
        
        # Add to layout
        layout.add_widget(title)
        layout.add_widget(form)
        layout.add_widget(buttons)
        
        self.add_widget(layout)
    
    def register(self, instance):
        """Handle registration"""
        full_name = self.name_input.text.strip()
        username = self.username_input.text.strip()
        email = self.email_input.text.strip()
        password = self.password_input.text.strip()
        
        if not all([full_name, username, email, password]):
            self.show_popup('Error', 'Please fill in all fields')
            return
        
        try:
            if BANKING_MODULES_AVAILABLE and user_manager:
                # Create user using banking system
                first_name, last_name = full_name.split(' ', 1) if ' ' in full_name else (full_name, '')
                user = user_manager.create_user(
                    username=username,
                    password=password,
                    first_name=first_name,
                    last_name=last_name,
                    email=email,
                    phone="",
                    address=""
                )
                App.get_running_app().current_user = {
                    'user_id': user.user_id,
                    'username': user.username,
                    'full_name': user.full_name,
                    'email': user.email
                }
                self.manager.current = 'dashboard'
            else:
                # Mock registration
                App.get_running_app().current_user = {
                    'user_id': f'USER_{username.upper()}',
                    'username': username,
                    'full_name': full_name,
                    'email': email
                }
                self.manager.current = 'dashboard'
        except Exception as e:
            self.show_popup('Error', f'Registration error: {str(e)}')
    
    def go_to_login(self, instance):
        """Go to login screen"""
        self.manager.current = 'login'
    
    def show_popup(self, title, message):
        """Show popup message"""
        popup = Popup(
            title=title,
            content=Label(text=message, text_size=(300, None)),
            size_hint=(0.8, 0.4)
        )
        popup.open()


class DashboardScreen(Screen):
    """Dashboard screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.setup_ui()
    
    def setup_ui(self):
        """Setup dashboard UI"""
        main_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Header
        header = BoxLayout(orientation='horizontal', size_hint_y=0.15)
        
        user_info = Label(
            text='Welcome back!',
            font_size='18sp',
            bold=True,
            color=(0.12, 0.23, 0.37, 1)
        )
        
        logout_button = Button(
            text='Logout',
            font_size='14sp',
            size_hint_x=0.3,
            background_color=(0.86, 0.21, 0.27, 1)
        )
        logout_button.bind(on_press=self.logout)
        
        header.add_widget(user_info)
        header.add_widget(logout_button)
        
        # Scrollable content
        scroll = ScrollView()
        content = BoxLayout(orientation='vertical', spacing=15, size_hint_y=None)
        content.bind(minimum_height=content.setter('height'))
        
        # Account cards
        accounts_layout = GridLayout(cols=1, spacing=10, size_hint_y=None)
        accounts_layout.bind(minimum_height=accounts_layout.setter('height'))
        
        # Mock account data
        accounts = [
            {'type': 'Checking', 'balance': 2500.00, 'number': '****1234'},
            {'type': 'Savings', 'balance': 15000.00, 'number': '****5678'}
        ]
        
        for account in accounts:
            account_card = self.create_account_card(account)
            accounts_layout.add_widget(account_card)
        
        # Quick actions
        actions_layout = GridLayout(cols=2, spacing=10, size_hint_y=None)
        actions_layout.bind(minimum_height=actions_layout.setter('height'))
        
        transfer_button = Button(
            text='Transfer Money',
            font_size='16sp',
            background_color=(0.12, 0.23, 0.37, 1)
        )
        transfer_button.bind(on_press=self.go_to_transfer)
        
        history_button = Button(
            text='Transaction\nHistory',
            font_size='16sp',
            background_color=(0.16, 0.63, 0.72, 1)
        )
        history_button.bind(on_press=self.show_history)
        
        settings_button = Button(
            text='Settings',
            font_size='16sp',
            background_color=(0.42, 0.35, 0.42, 1)
        )
        
        support_button = Button(
            text='Support',
            font_size='16sp',
            background_color=(0.24, 0.69, 0.27, 1)
        )
        
        actions_layout.add_widget(transfer_button)
        actions_layout.add_widget(history_button)
        actions_layout.add_widget(settings_button)
        actions_layout.add_widget(support_button)
        
        # Add to content
        content.add_widget(accounts_layout)
        content.add_widget(actions_layout)
        
        scroll.add_widget(content)
        
        # Add to main layout
        main_layout.add_widget(header)
        main_layout.add_widget(scroll)
        
        self.add_widget(main_layout)
    
    def create_account_card(self, account):
        """Create account card widget"""
        card = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=120,
            padding=15,
            spacing=5
        )
        
        # Account type and number
        top_row = BoxLayout(orientation='horizontal')
        type_label = Label(
            text=account['type'],
            font_size='16sp',
            bold=True,
            color=(0.12, 0.23, 0.37, 1)
        )
        number_label = Label(
            text=account['number'],
            font_size='12sp',
            color=(0.5, 0.5, 0.5, 1)
        )
        top_row.add_widget(type_label)
        top_row.add_widget(number_label)
        
        # Balance
        balance_label = Label(
            text=f'${account["balance"]:,.2f}',
            font_size='24sp',
            bold=True,
            color=(0.24, 0.69, 0.27, 1)
        )
        
        card.add_widget(top_row)
        card.add_widget(balance_label)
        
        return card
    
    def logout(self, instance):
        """Logout user"""
        App.get_running_app().current_user = None
        self.manager.current = 'login'
    
    def go_to_transfer(self, instance):
        """Go to transfer screen"""
        self.manager.current = 'transfer'
    
    def show_history(self, instance):
        """Show transaction history"""
        self.show_popup('Transaction History', 'Recent transactions will be displayed here.')
    
    def show_popup(self, title, message):
        """Show popup message"""
        popup = Popup(
            title=title,
            content=Label(text=message, text_size=(300, None)),
            size_hint=(0.8, 0.6)
        )
        popup.open()


class TransferScreen(Screen):
    """Transfer money screen"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.setup_ui()
    
    def setup_ui(self):
        """Setup transfer screen UI"""
        layout = BoxLayout(orientation='vertical', padding=20, spacing=20)
        
        # Header
        header = BoxLayout(orientation='horizontal', size_hint_y=0.15)
        
        title = Label(
            text='Transfer Money',
            font_size='20sp',
            bold=True,
            color=(0.12, 0.23, 0.37, 1)
        )
        
        back_button = Button(
            text='Back',
            font_size='14sp',
            size_hint_x=0.3,
            background_color=(0.42, 0.35, 0.42, 1)
        )
        back_button.bind(on_press=self.go_back)
        
        header.add_widget(title)
        header.add_widget(back_button)
        
        # Form
        form = GridLayout(cols=1, spacing=15, size_hint_y=0.7)
        
        # To account
        to_label = Label(text='To Account', font_size='16sp', size_hint_y=0.3)
        self.to_input = TextInput(hint_text='Enter account number', multiline=False, size_hint_y=0.7)
        
        # Amount
        amount_label = Label(text='Amount', font_size='16sp', size_hint_y=0.3)
        self.amount_input = TextInput(hint_text='Enter amount', multiline=False, size_hint_y=0.7)
        
        # Description
        desc_label = Label(text='Description (Optional)', font_size='16sp', size_hint_y=0.3)
        self.desc_input = TextInput(hint_text='Enter description', multiline=False, size_hint_y=0.7)
        
        # Transfer button
        transfer_button = Button(
            text='Send Transfer',
            font_size='18sp',
            size_hint_y=0.8,
            background_color=(0.12, 0.23, 0.37, 1)
        )
        transfer_button.bind(on_press=self.send_transfer)
        
        # Add to form
        form.add_widget(to_label)
        form.add_widget(self.to_input)
        form.add_widget(amount_label)
        form.add_widget(self.amount_input)
        form.add_widget(desc_label)
        form.add_widget(self.desc_input)
        form.add_widget(transfer_button)
        
        # Add to layout
        layout.add_widget(header)
        layout.add_widget(form)
        
        self.add_widget(layout)
    
    def send_transfer(self, instance):
        """Send transfer"""
        to_account = self.to_input.text.strip()
        amount = self.amount_input.text.strip()
        description = self.desc_input.text.strip()
        
        if not to_account or not amount:
            self.show_popup('Error', 'Please enter account number and amount')
            return
        
        try:
            amount_float = float(amount)
            if amount_float <= 0:
                self.show_popup('Error', 'Amount must be greater than 0')
                return
            
            # Mock transfer
            self.show_popup('Success', f'Transfer of ${amount_float:.2f} to {to_account} completed!')
            self.go_back(instance)
        except ValueError:
            self.show_popup('Error', 'Please enter a valid amount')
    
    def go_back(self, instance):
        """Go back to dashboard"""
        self.manager.current = 'dashboard'
    
    def show_popup(self, title, message):
        """Show popup message"""
        popup = Popup(
            title=title,
            content=Label(text=message, text_size=(300, None)),
            size_hint=(0.8, 0.4)
        )
        popup.open()


class Group12BankApp(App):
    """Main application class"""
    
    def build(self):
        """Build the application"""
        # Set window size for mobile
        if platform != 'android':
            Window.size = (360, 640)  # Mobile-like dimensions
        
        # Create screen manager
        sm = ScreenManager()
        
        # Add screens
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(RegisterScreen(name='register'))
        sm.add_widget(DashboardScreen(name='dashboard'))
        sm.add_widget(TransferScreen(name='transfer'))
        
        # Initialize user data
        self.current_user = None
        
        return sm
    
    def on_start(self):
        """Called when app starts"""
        print("Group 12 Bank Mobile App Started")


if __name__ == '__main__':
    Group12BankApp().run()
