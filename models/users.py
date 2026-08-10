class User:
    def __init__(self, username, email, password, age,role):
        self.username = username
        self.email = email
        self.password = password
        self.age = age
        self.role = role
      
    def display(self):
        print("-----------------------------------------")
        print(f"User ID: {self.user_id}")
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")
        print(f"Age: {self.age}")
        print("------------------------------------------")
