import secrets
import string

def generate_password(length=12, use_special=True):
    if length < 4:
        raise ValueError("Password length should be at least 4")

    # Character sets
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation if use_special else ""

    # Ensure at least one character from each required set
    password = [
        secrets.choice(lower),
        secrets.choice(upper),
        secrets.choice(digits)
    ]

    if use_special:
        password.append(secrets.choice(special))

    # Combine all allowed characters
    all_chars = lower + upper + digits + special

    # Fill remaining length
    while len(password) < length:
        password.append(secrets.choice(all_chars))

    # Shuffle securely
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


# Example usage
if __name__ == "__main__":
    print("Strong Password:", generate_password(16))