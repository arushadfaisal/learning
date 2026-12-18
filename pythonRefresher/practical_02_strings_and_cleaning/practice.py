# PRACTICAL 02: Username & Email Cleaner (String Methods & Slicing)
# Run this file anytime to check your progress:
#   py practice.py


# TODO 1: Turn a messy full name into a clean username
#   - Example: "  Arushad Faisal  " -> "arushad_faisal"
#   - Step A: Use `.strip()` to remove leading/trailing spaces
#   - Step B: Use `.lower()` to convert to lowercase
#   - Step C: Use `.replace(" ", "_")` to turn spaces into underscores
def clean_username(raw_name):

    clean_name = raw_name.strip().lower().replace(" ", "_")
    
    return clean_name


# TODO 2: Extract the domain name from an email address
#   - Example: "  Alex@Company.COM " -> "company.com"
#   - Step A: Strip spaces and convert `email` to lowercase
#   - Step B: Split the string on "@" using `.split("@")`
#   - Step C: Return the second item (index 1) from the split list
def extract_email_domain(email):

    temp_array = email.strip().lower().split("@")
    print(temp_array[0])
    
    return temp_array[1]


# TODO 3: Hide all digits of a 16-digit card number except the last 4
#   - Example: "4111222233339876" -> "****-****-****-9876"
#   - Hint: Slice the last 4 characters with `card_number[-4:]`
#           and place it inside an f-string!
def mask_card_number(card_number):

    masked = f"****-****-****-{card_number[-4:]}"
    
    return masked


# =====================================================================
# SELF-CHECK RUNNER (Do not edit below this line)
# =====================================================================
if __name__ == "__main__":
    print("=== Practical 02: Username & Email Cleaner ===")

    checks = [
        ("TODO 1 (clean_username)", clean_username("  Arushad Faisal  "), "arushad_faisal"),
        ("TODO 2 (extract_email_domain)", extract_email_domain("  Alex@Company.COM "), "company.com"),
        ("TODO 3 (mask_card_number)", mask_card_number("4111222233339876"), "****-****-****-9876"),
    ]

    passed = 0
    for label, actual, expected in checks:
        if actual == expected:
            print(f"[PASS] {label} -> {actual!r}")
            passed += 1
        else:
            print(f"[TODO] {label} -> expected {expected!r}, got {actual!r}")

    print(f"\nScore: {passed}/{len(checks)} passed.")
