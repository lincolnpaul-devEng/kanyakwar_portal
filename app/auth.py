from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required
from app.models import DisplacementUser
from app.forms import LoginForm, RegistrationForm
from app import db
from werkzeug.security import check_password_hash, generate_password_hash


auth = Blueprint('auth', __name__)


@auth.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        # Find user by email
        user = DisplacementUser.query.filter_by(email=form.email.data).first()
        if user and user.verify_password(form.password.data):
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('user.displacement_form'))
        else:
            flash('Invalid email or password', 'error')
    return render_template('login.html', form=form)


@auth.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        # Check if user already exists
        existing_user = DisplacementUser.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash('User already exists with this email', 'error')
        else:
            # Create new user with proper authentication
            new_user = DisplacementUser(
                email=form.email.data,
                full_name=form.name.data,
                gender='',  # Will be filled later
                age=0,      # Will be filled later
                phone='',   # Will be filled later
                landowner_name='',
                landowner_age=0,
                landowner_gender='',
                landowner_status='',
                crops='',
                occupation='',
                children=0,
                child_deceased=False,
                children_age='',
                photo_filename=None,
                latitude=0.0,
                longitude=0.0,
            )
            # Set the password using the property setter
            new_user.password = form.password.data
            
            db.session.add(new_user)
            db.session.commit()
            flash('Registration successful! Please log in.', 'success')
            return redirect(url_for('auth.login'))
    return render_template('register.html', form=form)


@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))


