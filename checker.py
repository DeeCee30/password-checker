from getpass import getpass

password = getpass("Enter a test password: ")

if len(password) < 12:
    print("Weak: use at least 12 characters")
else:
    print("Length looks good")

if not any(c.isdigit() for c in password):
    print("Weak: add at least one number")
else:
    print("Contains a number - looks good!")
if not any(not c.isalnum() for c in password):
    print("Weak: add at least one special character (like !, @, #)")
else:
    print("Contains a special character - nice!")