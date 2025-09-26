import phonenumbers
from phonenumbers import geocoder
from opencage.geocoder import OpenCageGeocode
from flask import current_app

def get_location_from_phone(phone_number: str) -> dict:
    # Parse phone number
    try:
        parsed_number = phonenumbers.parse(phone_number)
    except phonenumbers.phonenumberutil.NumberParseException:
        return {"error": "Invalid phone number format"}

    # Get rough location name
    location = geocoder.description_for_number(parsed_number, 'en')

    # Geocode using OpenCage
    key = current_app.config.get('OPENCAGE_API_KEY')
    if not key:
        return {"error": "OPENCAGE_API_KEY not configured"}
    geocoder_service = OpenCageGeocode(key)
    results = geocoder_service.geocode(location)

    if not results:
        return {"error": "Could not geocode location"}

    lat = results[0]['geometry']['lat']
    lng = results[0]['geometry']['lng']
    maps_url = f"https://www.google.com/maps?q={lat},{lng}"

    return {
        "location": location,
        "latitude": lat,
        "longitude": lng,
        "maps_url": maps_url
    }
