from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class DisplacementUser(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)

    # Authentication
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)

    @property
    def password(self):
        raise AttributeError('Password is not a readable attribute')

    @password.setter
    def password(self, password):
        """Hash password on assignment"""
        self.password_hash = generate_password_hash(password)

    def verify_password(self, password):
        """Check hashed password"""
        return check_password_hash(self.password_hash, password)

    # Bio Data
    full_name = db.Column(db.String(100), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    phone = db.Column(db.String(15))

    # Land Ownership
    landowner_name = db.Column(db.String(100), nullable=False)
    landowner_age = db.Column(db.Integer, nullable=False)
    landowner_gender = db.Column(db.String(10), nullable=False)
    landowner_status = db.Column(db.String(20), nullable=False)
    crops = db.Column(db.String(255), nullable=False)
    occupation = db.Column(db.String(100), nullable=False)

    # Relationship
    children = db.Column(db.Integer, nullable=False)
    child_deceased = db.Column(db.Boolean, nullable=False)
    children_age = db.Column(db.Text, nullable=True)

    # Location Mapping
    photo_filename = db.Column(db.String(100), nullable=True)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)

    def is_profile_complete(self):
        """Check if user has completed their displacement profile"""
        return (self.gender and self.age and self.phone and 
                self.landowner_name and self.landowner_age and 
                self.landowner_gender and self.landowner_status and 
                self.crops and self.occupation)

    def __repr__(self):
        return f'<DisplacementUser {self.email}>'
