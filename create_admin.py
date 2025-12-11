# create_admin.py (one-time)
from app import app, create_database, db, User, bcrypt

with app.app_context():
    create_database(app)
    pw = '09166144943'  # CHANGE THIS
    if not User.query.filter_by(username='admin').first():
        hashed = bcrypt.generate_password_hash(pw).decode('utf-8')
        adm = User(username='admin', email='admin@gmail.com', password=hashed, is_admin=True)
        db.session.add(adm)
        db.session.commit()
        print('Admin created: admin /', pw)
    else:
        print('Admin user already exists.')
