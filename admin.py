# Run this script once to create your first admin account
# Usage: python create_admin.py

from app import app, db
from app.models import Admin

def create_admin():
    with app.app_context():
        # Check if admin already exists
        existing = Admin.query.filter_by(username='admin').first()
        if existing:
            print('Admin already exists!')
            return
        
        # Create new admin
        admin = Admin(username='admin')
        admin.set_password('benbudaginadminiyem')  # Change this password!
        
        db.session.add(admin)
        db.session.commit()
        
        print('Admin created successfully!')
        print('Username: admin')
        print('Password: admin123')
        print('IMPORTANT: Change this password after first login!')

if __name__ == '__main__':
    create_admin()