from storage.db import conn,cursor 
from models.users import User
from exceptions import *
import re
import bcrypt
from getpass import getpass

def logger(func):
    def wrapper():
        print("Register a new User:")
        result = func()
        return result
    return wrapper

@logger
def register():

    username = input("Username: ").strip()
    email = input("Email: ").strip()
    password = getpass("Password: ")
    age = input("Age: ").strip()

    if username=="" or email=="" or password=="" or age=="":
        raise ValueError("All fields are required") 

    #hashing
    hashed_password = bcrypt.hashpw(password.encode(),bcrypt.gensalt())
    hashed_password = hashed_password.decode()

    exp = r'^[a-zA-Z0-9._]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'      #abc@mail.com
    if not re.fullmatch(exp,email):
        raise EmailFormattingError("Enter Correct email format!")

    cursor.execute(''' SELECT * FROM users WHERE email=%s ''',(email,))
    user = cursor.fetchone()
    if user:
        raise UserAlreadyExistsError("Error : Already a registered user\n")

    cursor.execute(
    '''
    INSERT INTO users(username, email, password, age, role)
    VALUES(%s, %s, %s, %s, %s)
    ''',
    (username, email, hashed_password, age, "passenger")
)
    print("=========================================")
    print(f"User {username} registered successfully!")
    print("=========================================")
    conn.commit()

def login():
    while True:
        email = input("Enter your email id: ").strip()
        password = getpass("Enter your password: ")

        if email=="" or password=="":
            raise ValueError("All fields are required\n")

        exp = r'^[a-zA-Z0-9._]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'      #abc@mail.com
        if not re.fullmatch(exp,email):
            raise EmailFormattingError("Enter Correct email format!")

        #hashing check
        cursor.execute('''SELECT * FROM users WHERE email=%s''',(email,))
        user = cursor.fetchone()
        if user is None:
            raise InvalidCredentialsError("Invalid Credentials!")
        
        stored_hash = user[3]

        if not bcrypt.checkpw(password.encode(),stored_hash.encode()):
            raise InvalidCredentialsError("Invalid Credentials!")

        if user:
            if user[5] == 'passenger':
                passenger = User(user[1], user[2], user[3], user[4], user[5])
                print(f"Passenger logged in successfully!")
                return passenger
                
            else:
                admin = User(user[1], user[2], user[3], user[4], user[5])
                print(f"Admin logged in successfully!")
                return admin
        raise InvalidCredentialsError("ERROR : Invalid credentials.\n")

def logout():
    print("User logged out successfully.")