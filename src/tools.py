import secrets
import string

def generate_random_var(length):
    alphabet = string.digits + string.ascii_letters
    random_var = "".join(secrets.choice(string.ascii_letters))
    random_var += "".join(secrets.choice(alphabet) for _ in range(length - 1))
    return random_var