from services.auth_service import register, login, logout
import services.flight_service as flight_service
import services.booking_service as booking_service
from exceptions import *

print("========================================")
print("Welcome to the Flight Management System")
print("========================================")
while True:
    print("1.Register a new user\n2.Login\n3.Exit")
    print("----------------------------------------")
    choice = input("Enter choice: ")
    print("\n")
    if choice == "1":
        try:
            register()
        except ValueError as e:
            print(e)
        except UserAlreadyExistsError as e:
            print(e)
    elif choice == "2":
        try:
            curr = login()
            break
        except ValueError as e:
            print(e)
        except EmailFormattingError as e:
            print(e)
        except InvalidCredentialsError as e:
            print(e)
    elif choice == "3":
        break
    else:
        print("Invalid choice. Please try again.")

def passenger_menu():
    while True:
        print("========================")
        print("Passenger Dashboard:")
        print("1.Search Flight")
        print("2.Book ticket")
        print("3.Cancel ticket")
        print("4.View Booking")
        print("5.Logout")
        print("------------------------")
        op = input("Enter choice: ")
        if op == "1":
            try:
                flight_service.search_flight()
            except FlightNotFoundError as e:
                print(e)
        elif op == "2":
            try:
                booking_service.book_ticket()
            except FlightNotFoundError as e:
                print(e)
            except SeatAllotmentError as e:
                print(e)
        elif op == "3":
            try: 
                booking_service.cancel_ticket()
            except BookingNotFoundError as e:
                print(e)
        elif op == "4":
            try:
                booking_service.view_my_bookings()
            except BookingNotFoundError as e:
                print(e)
        elif op == "5":
            logout()
            break
        else:
            print("Invalid choice. Please try again.")

def admin_menu():
    while True:
        print("========================")
        print("Admin Dashboard")
        print("1. Add Flight")
        print("2. Remove Flight")
        print("3. Update Flight")
        print("4. View Flights")
        print("5. Logout")
        print("------------------------")
        choice = input("Enter choice: ")

        if choice == "1":
            try:
                flight_service.add_flight()
            except ValueError as e:
                print(e)
        elif choice == "2":
            try:
                flight_number = input("Enter flight number to delete: ")
                flight_service.delete_flight(flight_number)
            except FlightNotFoundError as e:
                print(e)
        elif choice == "3":
            try:
                flight_number = input("Enter flight number to update: ")
                flight_service.update_flight(flight_number)
            except ValueError as e:
                print(e)
            except SeatAllotmentError as e:
                print(e)
            except FlightNotFoundError as e:
                print(e)
        elif choice == "4":
            flight_service.view_flights()

        elif choice == "5":
            logout()
            break

if curr.role == "admin":
        admin_menu()
elif curr.role == "passenger":
        passenger_menu()

