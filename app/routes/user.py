# app/routes/user.py
import os
from flask import Blueprint, render_template, redirect, request, url_for, flash, current_app
from flask_login import login_required
from werkzeug.utils import secure_filename
from app.forms import DisplacementForm
from app.models import DisplacementUser
from app import db

user_bp = Blueprint('user', __name__)

UPLOAD_FOLDER = 'app/static/uploads'

@user_bp.route('/')
def home():
    """Home page - redirect to login or displacement form based on auth status"""
    from flask_login import current_user
    if current_user.is_authenticated:
        return redirect(url_for('user.displacement_form'))
    else:
        return redirect(url_for('auth.login'))

@user_bp.route('/displacement', methods=['GET', 'POST'])
@login_required
def displacement_form():
    from flask_login import current_user
    form = DisplacementForm()
    
    if form.validate_on_submit():
        try:
            filename = None
            if form.photo.data:
                filename = secure_filename(form.photo.data.filename)
                if filename:  # Check if filename is not empty
                    upload_folder = current_app.config.get('UPLOAD_FOLDER', UPLOAD_FOLDER)
                    os.makedirs(upload_folder, exist_ok=True)
                    photo_path = os.path.join(upload_folder, filename)
                    form.photo.data.save(photo_path)

            # Capture latitude & longitude from hidden fields
            latitude = request.form.get('latitude')
            longitude = request.form.get('longitude')

            # Update the current user's profile instead of creating a new user
            current_user.full_name = form.full_name.data
            current_user.gender = form.gender.data
            current_user.age = form.age.data
            current_user.phone = form.phone.data
            current_user.landowner_name = form.landowner_name.data
            current_user.landowner_age = form.landowner_age.data
            current_user.landowner_gender = form.landowner_gender.data
            current_user.landowner_status = form.landowner_status.data
            current_user.crops = form.crops.data
            current_user.occupation = form.occupation.data
            current_user.children = form.children.data
            current_user.child_deceased = form.child_deceased.data
            current_user.children_age = form.children_age.data
            current_user.photo_filename = filename
            current_user.latitude = float(latitude) if latitude else 0.0
            current_user.longitude = float(longitude) if longitude else 0.0
            
            db.session.commit()
            flash('Profile updated successfully!', 'success')
            return redirect(url_for('user.displacement_form'))
        
        except Exception as e:
            db.session.rollback()
            flash(f'An error occurred while updating the profile: {str(e)}', 'error')
            current_app.logger.error(f'Error in profile update: {str(e)}')

    return render_template('user_form.html', form=form)
