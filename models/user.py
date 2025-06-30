# models/user.py

def create_user_dict(email, hashed_password):
    """
    Structure for inserting a new user into the database.
    """
    return {
        "email": email,
        "password": hashed_password  # Make sure this is already hashed!
    }

