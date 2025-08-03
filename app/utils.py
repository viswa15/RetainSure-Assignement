# TODO: Implement utility functions here
# Consider functions for:
# - Generating short codes
# - Validating URLs
# - Any other helper functions you need


import re
import random
import string

# A simple regex to validate if a string is a plausible URL.
URL_REGEX = re.compile(
    r'^(?:http|ftp)s?://' # http:// or https://
    r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|' # domain...
    r'localhost|' # localhost...
    r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})' # ...or ip
    r'(?::\d+)?' # optional port
    r'(?:/?|[/?]\S+)$', re.IGNORECASE)

def is_valid_url(url):
    """Validates if the provided string is a valid URL."""
    if not isinstance(url, str):
        return False
    return re.match(URL_REGEX, url) is not None

def generate_short_code(length=6):
    """Generates a random alphanumeric short code of a given length."""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))