"""
Talent First — Flask Application
Full-stack web app with SQLite database, all pages, and admin dashboard.
"""

import os
import sqlite3
from datetime import datetime
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
from flask import Flask, render_template, request, redirect, url_for, flash, session, g

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'talent-first-secret-key-2026')
app.config['DATABASE'] = os.path.join(os.path.dirname(__file__), 'talentfirst.db')

# =============================================================================
# DATABASE HELPERS
# =============================================================================

def get_db():
    """Get database connection with row factory."""
    if 'db' not in g:
        g.db = sqlite3.connect(app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(exception):
    """Close database connection at end of request."""
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db():
    """Initialize database with all required tables."""
    db = sqlite3.connect(app.config['DATABASE'])
    db.row_factory = sqlite3.Row
    
    # Inquiries table (client submissions)
    db.execute('''
        CREATE TABLE IF NOT EXISTS inquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT NOT NULL,
            company_website TEXT,
            company_size TEXT NOT NULL,
            industry TEXT NOT NULL,
            project_type TEXT NOT NULL,
            budget_range TEXT NOT NULL,
            start_timeline TEXT NOT NULL,
            project_description TEXT,
            full_name TEXT NOT NULL,
            title_role TEXT,
            email TEXT NOT NULL,
            phone TEXT,
            linkedin TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Talent applications
    db.execute('''
        CREATE TABLE IF NOT EXISTS talent_applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            linkedin TEXT,
            years_experience INTEGER,
            domain_expertise TEXT,
            current_company TEXT,
            current_title TEXT,
            engagement_type TEXT,
            rate_expectation TEXT,
            application_text TEXT,
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Newsletter subscribers
    db.execute('''
        CREATE TABLE IF NOT EXISTS subscribers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            subscribed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Admin users
    db.execute('''
        CREATE TABLE IF NOT EXISTS admin_users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Check if admin exists, if not create default
    cursor = db.execute('SELECT id FROM admin_users WHERE username = ?', ('admin',))
    if cursor.fetchone() is None:
        password_hash = generate_password_hash('talentfirst2026')
        db.execute('INSERT INTO admin_users (username, password_hash) VALUES (?, ?)',
                   ('admin', password_hash))
    
    db.commit()
    db.close()

# =============================================================================
# AUTH HELPERS
# =============================================================================

def login_required(f):
    """Decorator requiring admin login."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

# =============================================================================
# ROUTES - PUBLIC PAGES
# =============================================================================

@app.route('/')
def home():
    """Homepage - Hero, How It Works, Talent Showcase, Pricing, etc."""
    return render_template('home.html')

@app.route('/for-clients')
def for_clients():
    """For Clients page - detailed service info and inquiry form."""
    return render_template('clients.html')

@app.route('/for-talent')
def for_talent():
    """For Talent page - qualification criteria and application form."""
    return render_template('talent.html')

@app.route('/submit-inquiry', methods=['POST'])
def submit_inquiry():
    """Handle client inquiry form submission."""
    db = get_db()
    
    # Step 1: Company Info
    company_name = request.form.get('company_name')
    company_website = request.form.get('company_website')
    company_size = request.form.get('company_size')
    industry = request.form.get('industry')
    
    # Step 2: Project Scope
    project_type = request.form.get('project_type')
    budget_range = request.form.get('budget_range')
    start_timeline = request.form.get('start_timeline')
    project_description = request.form.get('project_description')
    
    # Step 3: Contact Info
    full_name = request.form.get('full_name')
    title_role = request.form.get('title_role')
    email = request.form.get('email')
    phone = request.form.get('phone')
    linkedin = request.form.get('linkedin')
    
    db.execute('''
        INSERT INTO inquiries 
        (company_name, company_website, company_size, industry, project_type,
         budget_range, start_timeline, project_description, full_name, title_role,
         email, phone, linkedin)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (company_name, company_website, company_size, industry, project_type,
          budget_range, start_timeline, project_description, full_name, title_role,
          email, phone, linkedin))
    db.commit()
    
    flash('Thank you for your inquiry! Our team will review your project and contact you within 24 hours.', 'success')
    return redirect(url_for('for_clients') + '#submitted')

@app.route('/apply-talent', methods=['POST'])
def apply_talent():
    """Handle talent application form submission."""
    db = get_db()
    
    full_name = request.form.get('full_name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    linkedin = request.form.get('linkedin')
    years_experience = request.form.get('years_experience')
    domain_expertise = request.form.get('domain_expertise')
    current_company = request.form.get('current_company')
    current_title = request.form.get('current_title')
    engagement_type = request.form.get('engagement_type')
    rate_expectation = request.form.get('rate_expectation')
    application_text = request.form.get('application_text')
    
    db.execute('''
        INSERT INTO talent_applications
        (full_name, email, phone, linkedin, years_experience, domain_expertise,
         current_company, current_title, engagement_type, rate_expectation, application_text)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (full_name, email, phone, linkedin, years_experience, domain_expertise,
          current_company, current_title, engagement_type, rate_expectation, application_text))
    db.commit()
    
    flash('Thank you for applying! Our team will review your application and contact you within 48 hours.', 'success')
    return redirect(url_for('for_talent') + '#applied')

@app.route('/subscribe', methods=['POST'])
def subscribe():
    """Handle newsletter subscription."""
    email = request.form.get('email')
    if email:
        db = get_db()
        try:
            db.execute('INSERT INTO subscribers (email) VALUES (?)', (email,))
            db.commit()
            flash('Thank you for subscribing!', 'success')
        except sqlite3.IntegrityError:
            flash('This email is already subscribed.', 'info')
    return redirect(request.referrer or url_for('home'))

# =============================================================================
# ROUTES - ADMIN
# =============================================================================

@app.route('/admin')
def admin():
    """Admin login page."""
    if 'admin_id' in session:
        return redirect(url_for('admin_dashboard'))
    return render_template('admin_login.html')

@app.route('/admin/login', methods=['POST'])
def admin_login():
    """Handle admin login."""
    username = request.form.get('username')
    password = request.form.get('password')
    
    db = get_db()
    user = db.execute('SELECT * FROM admin_users WHERE username = ?', (username,)).fetchone()
    
    if user and check_password_hash(user['password_hash'], password):
        session['admin_id'] = user['id']
        session['admin_username'] = user['username']
        flash('Welcome back!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    flash('Invalid credentials.', 'error')
    return redirect(url_for('admin'))

@app.route('/admin/logout')
def admin_logout():
    """Logout admin user."""
    session.pop('admin_id', None)
    session.pop('admin_username', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin'))

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    """Admin dashboard - view all data."""
    db = get_db()
    
    inquiries = db.execute('SELECT * FROM inquiries ORDER BY created_at DESC').fetchall()
    applications = db.execute('SELECT * FROM talent_applications ORDER BY created_at DESC').fetchall()
    subscribers = db.execute('SELECT * FROM subscribers ORDER BY subscribed_at DESC').fetchall()
    
    stats = {
        'total_inquiries': len(inquiries),
        'pending_inquiries': len([i for i in inquiries if i['status'] == 'pending']),
        'total_applications': len(applications),
        'pending_applications': len([a for a in applications if a['status'] == 'pending']),
        'total_subscribers': len(subscribers),
    }
    
    return render_template('admin_dashboard.html', 
                         inquiries=inquiries,
                         applications=applications,
                         subscribers=subscribers,
                         stats=stats)

@app.route('/admin/inquiry/<int:inquiry_id>/<action>')
@login_required
def admin_inquiry(inquiry_id, action):
    """Update inquiry status."""
    db = get_db()
    if action in ('approve', 'reject', 'pending'):
        db.execute('UPDATE inquiries SET status = ? WHERE id = ?', (action, inquiry_id))
        db.commit()
        flash(f'Inquiry #{inquiry_id} marked as {action}.', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/application/<int:app_id>/<action>')
@login_required
def admin_application(app_id, action):
    """Update application status."""
    db = get_db()
    if action in ('approve', 'reject', 'pending'):
        db.execute('UPDATE talent_applications SET status = ? WHERE id = ?', (action, app_id))
        db.commit()
        flash(f'Application #{app_id} marked as {action}.', 'success')
    return redirect(url_for('admin_dashboard'))

# =============================================================================
# HEALTH CHECK
# =============================================================================

@app.route('/health')
def health():
    """Health check endpoint."""
    return {'status': 'healthy', 'timestamp': datetime.now().isoformat()}

# =============================================================================
# INITIALIZE & RUN
# =============================================================================

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5002))
    app.run(host='0.0.0.0', port=port, debug=True)