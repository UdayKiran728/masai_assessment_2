username = "admin"
password = "secret123"

if not username:
    print("Error: Username is required.")
elif not password:
    print("Error: Password is required.")
elif username != "admin":
    print("Error: Username is incorrect.")
elif password != "secret123":
    print("Error: Password is incorrect.")
else:
    print("Login successful!")