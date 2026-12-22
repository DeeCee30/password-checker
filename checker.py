from getpass import getpass

password = getpass("Enter a test password: ")

if len(password) < 12:
    print("Weak: use at least 12 characters")
else:
    print("Length looks good")