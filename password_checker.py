import string
import secrets

def check_strength(password):
    """
    Evaluates password strength based on 5 standard criteria.
    Returns a dict with:
        - score (int: 0 to 5)
        - rating (str)
        - color (str: hex code for UI)
        - criteria (dict: status of each rule)
    """
    criteria = {
        "length": len(password) >= 8,
        "lowercase": any(c.islower() for c in password),
        "uppercase": any(c.isupper() for c in password),
        "digit": any(c.isdigit() for c in password),
        "special": any(c in string.punctuation for c in password)
    }
    
    score = sum(1 for met in criteria.values() if met)
    
    # Define ratings and colors matching the score
    if score <= 1:
        rating = "Very Weak"
        color = "#FF4D4D"  # Bright Red
    elif score == 2:
        rating = "Weak"
        color = "#FFA500"  # Orange
    elif score == 3:
        rating = "Medium"
        color = "#FFD700"  # Yellow
    elif score == 4:
        rating = "Strong"
        color = "#4CAF50"  # Green
    else:
        rating = "Very Strong"
        color = "#1B5E20"  # Deep Green
        
    return {
        "score": score,
        "rating": rating,
        "color": color,
        "criteria": criteria
    }

def generate_password(length=14):
    """
    Generates a secure password of a given length that satisfies all 5 criteria.
    """
    if length < 8:
        length = 8
        
    # Ensure at least one character from each required category
    lower = secrets.choice(string.ascii_lowercase)
    upper = secrets.choice(string.ascii_uppercase)
    digit = secrets.choice(string.digits)
    special = secrets.choice(string.punctuation)
    
    # Fill the rest of the password length with a mix of all character sets
    all_chars = string.ascii_letters + string.digits + string.punctuation
    remaining = [secrets.choice(all_chars) for _ in range(length - 4)]
    
    # Combine and shuffle securely
    password_list = [lower, upper, digit, special] + remaining
    secrets.SystemRandom().shuffle(password_list)
    
    return "".join(password_list)
