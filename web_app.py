"""
Group 12 Bank - Web Application
Hosting-ready Flask web version of the banking application
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import banking modules
try:
    from banking_app.core.auth.user_manager import UserManager
    from banking_app.core.accounts.base import Account
    BANKING_MODULES_AVAILABLE = True
except ImportError:
    BANKING_MODULES_AVAILABLE = False
    print("Banking modules not available, using mock data")

app = Flask(__name__)
app.secret_key = 'group12-bank-secret-key-2024'

# Initialize user manager
if BANKING_MODULES_AVAILABLE:
    user_manager = UserManager()
else:
    user_manager = None


@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        if not username or not password:
            return render_template('login.html', error="Please enter both username and password")
        
        try:
            if BANKING_MODULES_AVAILABLE and user_manager:
                user = user_manager.authenticate_user(username, password)
                if user:
                    session['user_id'] = user.user_id
                    session['username'] = user.username
                    session['full_name'] = user.full_name
                    return redirect(url_for('dashboard'))
                else:
                    return render_template('login.html', error="Invalid credentials")
            else:
                # Mock authentication for demo
                if username == "demo" and password == "demo123":
                    session['user_id'] = "DEMO_USER"
                    session['username'] = "demo"
                    session['full_name'] = "Demo User"
                    return redirect(url_for('dashboard'))
                else:
                    return render_template('login.html', error="Invalid credentials")
        except Exception as e:
            return render_template('login.html', error=f"Login error: {str(e)}")
    
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """Registration page"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        email = request.form.get('email', '').strip()
        full_name = request.form.get('full_name', '').strip()
        
        if not all([username, password, email, full_name]):
            return render_template('register.html', error="Please fill in all fields")
        
        try:
            if BANKING_MODULES_AVAILABLE and user_manager:
                # Create user using the banking system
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
                session['user_id'] = user.user_id
                session['username'] = user.username
                session['full_name'] = user.full_name
                return redirect(url_for('dashboard'))
            else:
                # Mock registration
                session['user_id'] = f"USER_{username.upper()}"
                session['username'] = username
                session['full_name'] = full_name
                return redirect(url_for('dashboard'))
        except Exception as e:
            return render_template('register.html', error=f"Registration error: {str(e)}")
    
    return render_template('register.html')


@app.route('/dashboard')
def dashboard():
    """User dashboard"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_data = {
        'user_id': session.get('user_id'),
        'username': session.get('username'),
        'full_name': session.get('full_name')
    }
    
    return render_template('dashboard.html', user=user_data)


@app.route('/api/accounts')
def get_accounts():
    """API endpoint to get user accounts"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    # Mock account data
    accounts = [
        {
            'id': 'ACC001',
            'type': 'Checking',
            'balance': 2500.00,
            'account_number': '****1234'
        },
        {
            'id': 'ACC002',
            'type': 'Savings',
            'balance': 15000.00,
            'account_number': '****5678'
        }
    ]
    
    return jsonify({'accounts': accounts})


@app.route('/api/transactions')
def get_transactions():
    """API endpoint to get user transactions"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    # Mock transaction data
    transactions = [
        {
            'id': 'TXN001',
            'date': '2024-01-15',
            'description': 'Salary Deposit',
            'amount': 3000.00,
            'type': 'credit'
        },
        {
            'id': 'TXN002',
            'date': '2024-01-14',
            'description': 'Grocery Store',
            'amount': -85.50,
            'type': 'debit'
        },
        {
            'id': 'TXN003',
            'date': '2024-01-13',
            'description': 'ATM Withdrawal',
            'amount': -100.00,
            'type': 'debit'
        }
    ]
    
    return jsonify({'transactions': transactions})


@app.route('/transfer', methods=['GET', 'POST'])
def transfer():
    """Money transfer page"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        to_account = request.form.get('to_account', '').strip()
        amount = float(request.form.get('amount', 0))
        description = request.form.get('description', '').strip()
        
        if not to_account or amount <= 0:
            return render_template('transfer.html', error="Invalid transfer details")
        
        # Mock transfer processing
        return render_template('transfer.html', success=f"Transfer of ${amount:.2f} to {to_account} completed successfully!")
    
    return render_template('transfer.html')


@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('index'))


@app.route('/api/health')
def health_check():
    """Health check endpoint for hosting platforms"""
    return jsonify({
        'status': 'healthy',
        'service': 'Group 12 Bank',
        'version': '1.0.0'
    })


if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    templates_dir = Path('templates')
    templates_dir.mkdir(exist_ok=True)
    
    # Run the application
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    
    print(f"🚀 Starting Group 12 Bank Web Application")
    print(f"📍 Port: {port}")
    print(f"🔧 Debug: {debug}")
    print(f"🌐 Access at: http://localhost:{port}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
