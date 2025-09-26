from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, BooleanField, TextAreaField, SelectField, FileField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo
from flask_wtf.file import FileAllowed

class RegistrationForm(FlaskForm):
    """
    Form for users to create a new account.
    The fields here correspond to the register.html template.
    """
    name = StringField('Full Name', 
                           validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('Email',
                        validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password',
                                     validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Sign Up')

class LoginForm(FlaskForm):
    """
    Form for users to log in.
    The fields here correspond to the login.html template.
    """
    email = StringField('Email',
                        validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class DisplacementForm(FlaskForm):
    """
    Form for collecting user displacement data.
    The fields here correspond to the user_form.html template.

    Note: latitude and longitude fields have been removed so the
    application can accept browser-provided geolocation (via hidden
    inputs populated by client-side JavaScript). Capture of lat/long
    will be handled in the route (e.g., `request.form.get('latitude')`).
    """
    # Bio Data
    full_name = StringField('Full Name', validators=[DataRequired()])
    gender = SelectField('Gender', choices=[('', 'Select Gender...'), ('Male', 'Male'), ('Female', 'Female')], validators=[DataRequired()])
    age = IntegerField('Age', validators=[DataRequired()])
    phone = StringField('Phone Number', validators=[DataRequired()])

    # Land Ownership
    landowner_name = StringField('Land Owner Name', validators=[DataRequired()])
    landowner_age = IntegerField('Land Owner Age', validators=[DataRequired()])
    landowner_gender = SelectField('Landowner Gender', choices=[('', 'Select Gender...'), ('Male', 'Male'), ('Female', 'Female')], validators=[DataRequired()])
    landowner_status = SelectField('Landowner Status', choices=[('', 'Select Status...'), ('Alive', 'Alive'), ('Deceased', 'Deceased')], validators=[DataRequired()])
    crops = StringField('Crops Planted', validators=[DataRequired()])
    occupation = StringField('Occupation of Owner', validators=[DataRequired()])

    # Relationship
    children = IntegerField('Number of Children', validators=[DataRequired()])
    child_deceased = BooleanField('Any child deceased?')
    children_age = TextAreaField('Ages of Children (comma-separated)')

    # Location Mapping
    # latitude and longitude removed: values will be provided by the client
    # and accessed from request.form in the route handler.
    photo = FileField('Photo of Location', validators=[FileAllowed(['jpg', 'jpeg', 'png'], 'Images only!')])
    
    submit = SubmitField('Submit Information')
