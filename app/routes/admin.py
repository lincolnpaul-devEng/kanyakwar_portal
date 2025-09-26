from flask import Blueprint, render_template, flash, current_app
from app.models import DisplacementUser
from app.geolocator import get_location_from_phone  
from flask_login import login_required

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin/dashboard')
@login_required  
def dashboard():
    try:
        users = DisplacementUser.query.all()

        for user in users:
            if user.phone:
                try:
                    location_data = get_location_from_phone(user.phone)
                    user.maps_url = location_data.get("maps_url") if location_data else None
                except Exception as e:
                    user.maps_url = None
                    current_app.logger.warning(f'Failed to get location for phone {user.phone}: {str(e)}')
            else:
                user.maps_url = None

        return render_template('admin_dashboard.html', users=users)
    
    except Exception as e:
        flash(f'An error occurred while loading the dashboard: {str(e)}', 'error')
        current_app.logger.error(f'Error in admin dashboard: {str(e)}')
        return render_template('admin_dashboard.html', users=[])
