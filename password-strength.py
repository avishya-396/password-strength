import re

common_passwords = [
    "password",
    "123456",
    "qwerty",
    "admin",
    "welcome",
    "password123"
]

def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if password.lower() in common_passwords:
        print("\n❌ Common password detected!")
        score = 0

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength


password = input("Enter Password: ")

strength = check_password(password)

print(f"\nPassword Strength: {strength}")

if strength != "Strong":
    print("\nSuggested Password Example:")
    print("Cyber@2026Secure!")