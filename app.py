from flask import Flask, render_template, request, redirect, url_for, flash, send_file, jsonify
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from tinydb import TinyDB, Query
from functools import wraps
import os
import base64
from datetime import datetime
import hashlib

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize TinyDB
db = TinyDB('court_system.json')
users_table = db.table('users')
cases_table = db.table('cases')
hearings_table = db.table('hearings')
files_table = db.table('files')
messages_table = db.table('messages')
appointments_table = db.table('appointments')

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# User class for Flask-Login
class User(UserMixin):
    def __init__(self, user_id, username, email, role):
        self.id = user_id
        self.username = username
        self.email = email
        self.role = role

@login_manager.user_loader
def load_user(user_id):
    User_query = Query()
    user_data = users_table.get(User_query.id == user_id)
    if user_data:
        return User(user_data['id'], user_data['username'], user_data['email'], user_data['role'])
    return None

# Affine Cipher Encryption with PBKDF2
class AffineCipher:
    def __init__(self, password, salt=None):
        if salt is None:
            salt = os.urandom(16)
        self.salt = salt
        # Using PBKDF2 with SHA-256 to derive key from password
        key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
        # Use first bytes for 'a' and 'b' parameters
        self.a = (int.from_bytes(key[:4], 'big') % 95) * 2 + 1  # Ensure 'a' is coprime with 95
        self.b = int.from_bytes(key[4:8], 'big') % 95
        
    def encrypt(self, plaintext):
        encrypted = []
        for char in plaintext:
            if 32 <= ord(char) <= 126:  # Printable ASCII
                encrypted_char = chr(((self.a * (ord(char) - 32) + self.b) % 95) + 32)
                encrypted.append(encrypted_char)
            else:
                encrypted.append(char)
        return ''.join(encrypted)
    
    def decrypt(self, ciphertext):
        # Find modular inverse of 'a'
        a_inv = self.mod_inverse(self.a, 95)
        decrypted = []
        for char in ciphertext:
            if 32 <= ord(char) <= 126:
                decrypted_char = chr((a_inv * ((ord(char) - 32) - self.b) % 95) + 32)
                decrypted.append(decrypted_char)
            else:
                decrypted.append(char)
        return ''.join(decrypted)
    
    def mod_inverse(self, a, m):
        # Extended Euclidean Algorithm
        def extended_gcd(a, b):
            if a == 0:
                return b, 0, 1
            gcd, x1, y1 = extended_gcd(b % a, a)
            x = y1 - (b // a) * x1
            y = x1
            return gcd, x, y
        
        gcd, x, _ = extended_gcd(a, m)
        if gcd != 1:
            raise Exception('Modular inverse does not exist')
        return (x % m + m) % m

# Encryption helper functions
def encrypt_content(content, password="court_system_key"):
    cipher = AffineCipher(password)
    encrypted = cipher.encrypt(content)
    salt_b64 = base64.b64encode(cipher.salt).decode()
    return {'encrypted': encrypted, 'salt': salt_b64}

def decrypt_content(encrypted_data, password="court_system_key"):
    salt = base64.b64decode(encrypted_data['salt'])
    cipher = AffineCipher(password, salt)
    return cipher.decrypt(encrypted_data['encrypted'])

# Role-based access control decorator
def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                return redirect(url_for('login'))
            if current_user.role not in roles:
                flash('Access denied. Insufficient permissions.', 'danger')
                return redirect(url_for('index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        if current_user.role == 'court':
            return redirect(url_for('court_dashboard'))
        elif current_user.role == 'lawyer':
            return redirect(url_for('lawyer_dashboard'))
        elif current_user.role == 'client':
            return redirect(url_for('client_dashboard'))
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role')
        
        User_query = Query()
        if users_table.search(User_query.email == email):
            flash('Email already registered!', 'danger')
            return redirect(url_for('signup'))
        
        user_id = str(len(users_table.all()) + 1)
        hashed_password = generate_password_hash(password)
        
        users_table.insert({
            'id': user_id,
            'username': username,
            'email': email,
            'password': hashed_password,
            'role': role,
            'created_at': datetime.now().isoformat()
        })
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        User_query = Query()
        user_data = users_table.get(User_query.email == email)
        
        if user_data and check_password_hash(user_data['password'], password):
            user = User(user_data['id'], user_data['username'], user_data['email'], user_data['role'])
            login_user(user)
            flash(f'Welcome back, {user.username}!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid credentials!', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

# ==================== COURT ROUTES ====================
@app.route('/court/dashboard')
@login_required
@role_required('court')
def court_dashboard():
    stats = {
        'lawyers': len(users_table.search(Query().role == 'lawyer')),
        'clients': len(users_table.search(Query().role == 'client')),
        'cases': len(cases_table.all()),
        'hearings': len(hearings_table.all())
    }
    recent_cases = cases_table.all()[-5:]
    upcoming_hearings = sorted(hearings_table.all(), key=lambda x: x.get('date', ''))[:5]
    return render_template('court/dashboard.html', stats=stats, recent_cases=recent_cases, upcoming_hearings=upcoming_hearings)

@app.route('/court/manage-cases', methods=['GET', 'POST'])
@login_required
@role_required('court')
def manage_cases():
    if request.method == 'POST':
        case_id = str(len(cases_table.all()) + 1)
        cases_table.insert({
            'id': case_id,
            'title': request.form.get('title'),
            'description': request.form.get('description'),
            'case_number': request.form.get('case_number'),
            'lawyer_id': request.form.get('lawyer_id'),
            'client_id': request.form.get('client_id'),
            'status': 'Open',
            'created_at': datetime.now().isoformat(),
            'created_by': current_user.id
        })
        flash('Case created successfully!', 'success')
        return redirect(url_for('manage_cases'))
    
    cases = cases_table.all()
    lawyers = users_table.search(Query().role == 'lawyer')
    clients = users_table.search(Query().role == 'client')
    return render_template('court/manage_cases.html', cases=cases, lawyers=lawyers, clients=clients)

@app.route('/court/schedule-hearings', methods=['GET', 'POST'])
@login_required
@role_required('court')
def schedule_hearings():
    if request.method == 'POST':
        hearing_id = str(len(hearings_table.all()) + 1)
        hearings_table.insert({
            'id': hearing_id,
            'case_id': request.form.get('case_id'),
            'date': request.form.get('date'),
            'time': request.form.get('time'),
            'location': request.form.get('location'),
            'judge': request.form.get('judge'),
            'notes': request.form.get('notes'),
            'created_at': datetime.now().isoformat()
        })
        flash('Hearing scheduled successfully!', 'success')
        return redirect(url_for('schedule_hearings'))
    
    hearings = hearings_table.all()
    cases = cases_table.all()
    return render_template('court/schedule_hearings.html', hearings=hearings, cases=cases)

@app.route('/court/view-users')
@login_required
@role_required('court')
def view_users():
    lawyers = users_table.search(Query().role == 'lawyer')
    clients = users_table.search(Query().role == 'client')
    return render_template('court/view_users.html', lawyers=lawyers, clients=clients)

@app.route('/court/share-info', methods=['GET', 'POST'])
@login_required
@role_required('court')
def share_info():
    if request.method == 'POST':
        content = request.form.get('message')
        recipient_id = request.form.get('recipient_id')
        encrypt = request.form.get('encrypt') == 'yes'
        
        message_data = {
            'id': str(len(messages_table.all()) + 1),
            'sender_id': current_user.id,
            'sender_name': current_user.username,
            'recipient_id': recipient_id,
            'subject': request.form.get('subject'),
            'is_encrypted': encrypt,
            'timestamp': datetime.now().isoformat()
        }
        
        if encrypt:
            encrypted = encrypt_content(content)
            message_data['content'] = encrypted
        else:
            message_data['content'] = content
        
        messages_table.insert(message_data)
        flash('Message sent successfully!', 'success')
        return redirect(url_for('share_info'))
    
    users = users_table.search((Query().role == 'lawyer') | (Query().role == 'client'))
    return render_template('court/share_info.html', users=users)

@app.route('/court/view-schedules')
@login_required
@role_required('court')
def view_schedules():
    hearings = sorted(hearings_table.all(), key=lambda x: x.get('date', ''))
    appointments = sorted(appointments_table.all(), key=lambda x: x.get('date', ''))
    return render_template('court/view_schedules.html', hearings=hearings, appointments=appointments)

# ==================== LAWYER ROUTES ====================
@app.route('/lawyer/dashboard')
@login_required
@role_required('lawyer')
def lawyer_dashboard():
    my_cases = cases_table.search(Query().lawyer_id == current_user.id)
    my_files = files_table.search(Query().uploaded_by == current_user.id)
    my_hearings = []
    for case in my_cases:
        case_hearings = hearings_table.search(Query().case_id == case['id'])
        my_hearings.extend(case_hearings)
    my_hearings = sorted(my_hearings, key=lambda x: x.get('date', ''))[:5]
    
    return render_template('lawyer/dashboard.html', cases=my_cases, files=my_files[:5], hearings=my_hearings)

@app.route('/lawyer/view-cases')
@login_required
@role_required('lawyer')
def view_cases():
    my_cases = cases_table.search(Query().lawyer_id == current_user.id)
    return render_template('lawyer/view_cases.html', cases=my_cases)

@app.route('/lawyer/upload-files', methods=['GET', 'POST'])
@login_required
@role_required('lawyer')
def upload_files():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected!', 'danger')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected!', 'danger')
            return redirect(request.url)
        
        if file:
            filename = secure_filename(file.filename)
            file_content = file.read()
            
            # Encrypt file content
            encrypted_data = encrypt_content(base64.b64encode(file_content).decode())
            
            file_id = str(len(files_table.all()) + 1)
            files_table.insert({
                'id': file_id,
                'filename': filename,
                'case_id': request.form.get('case_id'),
                'encrypted_content': encrypted_data,
                'uploaded_by': current_user.id,
                'uploader_name': current_user.username,
                'description': request.form.get('description'),
                'timestamp': datetime.now().isoformat()
            })
            
            flash('File uploaded and encrypted successfully!', 'success')
            return redirect(url_for('upload_files'))
    
    my_cases = cases_table.search(Query().lawyer_id == current_user.id)
    return render_template('lawyer/upload_files.html', cases=my_cases)

@app.route('/lawyer/download-files')
@login_required
@role_required('lawyer')
def download_files():
    my_cases = cases_table.search(Query().lawyer_id == current_user.id)
    case_ids = [case['id'] for case in my_cases]
    files = files_table.search(Query().case_id.test(lambda x: x in case_ids))
    return render_template('lawyer/download_files.html', files=files)

@app.route('/download/<file_id>')
@login_required
def download_file(file_id):
    file_data = files_table.get(Query().id == file_id)
    if not file_data:
        flash('File not found!', 'danger')
        return redirect(url_for('index'))
    
    # Decrypt file content
    decrypted_content = decrypt_content(file_data['encrypted_content'])
    file_bytes = base64.b64decode(decrypted_content)
    
    # Create temporary file
    temp_path = os.path.join(app.config['UPLOAD_FOLDER'], file_data['filename'])
    with open(temp_path, 'wb') as f:
        f.write(file_bytes)
    
    return send_file(temp_path, as_attachment=True, download_name=file_data['filename'])

@app.route('/lawyer/schedule-consultations', methods=['GET', 'POST'])
@login_required
@role_required('lawyer')
def schedule_consultations():
    if request.method == 'POST':
        appointment_id = str(len(appointments_table.all()) + 1)
        appointments_table.insert({
            'id': appointment_id,
            'lawyer_id': current_user.id,
            'lawyer_name': current_user.username,
            'client_id': request.form.get('client_id'),
            'date': request.form.get('date'),
            'time': request.form.get('time'),
            'purpose': request.form.get('purpose'),
            'status': 'Scheduled',
            'created_at': datetime.now().isoformat()
        })
        flash('Consultation scheduled successfully!', 'success')
        return redirect(url_for('schedule_consultations'))
    
    my_cases = cases_table.search(Query().lawyer_id == current_user.id)
    client_ids = [case['client_id'] for case in my_cases]
    clients = users_table.search(Query().id.test(lambda x: x in client_ids))
    appointments = appointments_table.search(Query().lawyer_id == current_user.id)
    
    return render_template('lawyer/schedule_consultations.html', clients=clients, appointments=appointments)

@app.route('/lawyer/court-info')
@login_required
@role_required('lawyer')
def court_info():
    my_cases = cases_table.search(Query().lawyer_id == current_user.id)
    case_ids = [case['id'] for case in my_cases]
    hearings = hearings_table.search(Query().case_id.test(lambda x: x in case_ids))
    messages = messages_table.search(Query().recipient_id == current_user.id)
    
    # Decrypt encrypted messages
    for msg in messages:
        if msg.get('is_encrypted'):
            msg['decrypted_content'] = decrypt_content(msg['content'])
    
    return render_template('lawyer/court_info.html', hearings=hearings, messages=messages)

# ==================== CLIENT ROUTES ====================
@app.route('/client/dashboard')
@login_required
@role_required('client')
def client_dashboard():
    my_cases = cases_table.search(Query().client_id == current_user.id)
    my_files = files_table.search(Query().uploaded_by == current_user.id)
    my_appointments = appointments_table.search(Query().client_id == current_user.id)
    
    return render_template('client/dashboard.html', cases=my_cases, files=my_files[:5], appointments=my_appointments[:5])

@app.route('/client/case-status')
@login_required
@role_required('client')
def case_status():
    my_cases = cases_table.search(Query().client_id == current_user.id)
    
    # Get hearings for each case
    for case in my_cases:
        case['hearings'] = hearings_table.search(Query().case_id == case['id'])
    
    return render_template('client/case_status.html', cases=my_cases)

@app.route('/client/upload-documents', methods=['GET', 'POST'])
@login_required
@role_required('client')
def upload_documents():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected!', 'danger')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected!', 'danger')
            return redirect(request.url)
        
        if file:
            filename = secure_filename(file.filename)
            file_content = file.read()
            
            # Encrypt file content
            encrypted_data = encrypt_content(base64.b64encode(file_content).decode())
            
            file_id = str(len(files_table.all()) + 1)
            files_table.insert({
                'id': file_id,
                'filename': filename,
                'case_id': request.form.get('case_id'),
                'encrypted_content': encrypted_data,
                'uploaded_by': current_user.id,
                'uploader_name': current_user.username,
                'description': request.form.get('description'),
                'timestamp': datetime.now().isoformat()
            })
            
            flash('Document uploaded and encrypted successfully!', 'success')
            return redirect(url_for('upload_documents'))
    
    my_cases = cases_table.search(Query().client_id == current_user.id)
    return render_template('client/upload_documents.html', cases=my_cases)

@app.route('/client/download-files')
@login_required
@role_required('client')
def client_download_files():
    my_cases = cases_table.search(Query().client_id == current_user.id)
    case_ids = [case['id'] for case in my_cases]
    files = files_table.search(Query().case_id.test(lambda x: x in case_ids))
    return render_template('client/download_files.html', files=files)

@app.route('/client/schedule-appointments', methods=['GET', 'POST'])
@login_required
@role_required('client')
def schedule_appointments():
    if request.method == 'POST':
        appointment_id = str(len(appointments_table.all()) + 1)
        appointments_table.insert({
            'id': appointment_id,
            'lawyer_id': request.form.get('lawyer_id'),
            'client_id': current_user.id,
            'client_name': current_user.username,
            'date': request.form.get('date'),
            'time': request.form.get('time'),
            'purpose': request.form.get('purpose'),
            'status': 'Requested',
            'created_at': datetime.now().isoformat()
        })
        flash('Appointment request sent successfully!', 'success')
        return redirect(url_for('schedule_appointments'))
    
    my_cases = cases_table.search(Query().client_id == current_user.id)
    lawyer_ids = [case['lawyer_id'] for case in my_cases]
    lawyers = users_table.search(Query().id.test(lambda x: x in lawyer_ids))
    appointments = appointments_table.search(Query().client_id == current_user.id)
    
    return render_template('client/schedule_appointments.html', lawyers=lawyers, appointments=appointments)

@app.route('/client/hearing-dates')
@login_required
@role_required('client')
def hearing_dates():
    my_cases = cases_table.search(Query().client_id == current_user.id)
    case_ids = [case['id'] for case in my_cases]
    hearings = sorted(hearings_table.search(Query().case_id.test(lambda x: x in case_ids)), key=lambda x: x.get('date', ''))
    
    return render_template('client/hearing_dates.html', hearings=hearings)

# API endpoint for getting case details
@app.route('/api/case/<case_id>')
@login_required
def get_case(case_id):
    case = cases_table.get(Query().id == case_id)
    if case:
        return jsonify(case)
    return jsonify({'error': 'Case not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
