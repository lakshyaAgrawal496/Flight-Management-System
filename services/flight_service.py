from models.flight import Flight
from storage.db import cursor, conn
from exceptions import *

#ADD
def add_flight():
    flight_number = input("Enter flight number: ")
    flight_name = input("Enter flight name: ").strip()
    origin = input("Enter origin: ").strip()
    destination = input("Enter destination: ").strip()
    departure_time = input("Enter departure time: ").strip()
    arrival_time = input("Enter arrival time: ").strip()
    price = float(input("Enter price: "))
    available_seats = int(input("Enter available seats: "))

    if flight_number=="" or flight_name=="" or origin=="" or destination=="" or departure_time=="" or arrival_time=="" or price=="" or available_seats=="":
        raise ValueError("All fields are required")

    cursor.execute('''
        INSERT INTO flights (flight_number,flight_name,origin,destination,departure_time,arrival_time,price,available_seats) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    ''',(flight_number,flight_name,origin,destination,departure_time,arrival_time,price,available_seats))
    conn.commit()

    #Creating Seats
    for i in range(1,available_seats+1):
        cursor.execute('''INSERT INTO seats VALUES(%s,%s,%s)''',(flight_number,f"{i}",False))
    conn.commit()

    print(f"Flight {flight_number} added successfully.\n")

#DECORATOR 
def flight_exist(func):
    def wrapper(*args):
        cursor.execute(''' SELECT * FROM flights
             WHERE flight_number=%s''',args)
        flight = cursor.fetchone()
        if not flight:
            raise FlightNotFoundError("Flight not found!")
        func(*args)
    return wrapper

#REMOVE
@flight_exist
def delete_flight(flight_number):

    cursor.execute(''' DELETE FROM flights WHERE flight_number=%s ''',(flight_number,))
    conn.commit()
    print("===============================================")
    print(f"Flight {flight_number} deleted successfully.")
    print("===============================================")

#UPDATE
@flight_exist
def update_flight(flight_number):
    fields = ["flight_name", "origin", "destination", "departure_time", "arrival_time", "price", "available_seats"]
    change = input(f"Enter the field you want to change {fields}: ")
    if change not in fields:
        raise ValueError("Enter correct field name!")

    new_value = input(f"Enter new value for {change}: ")

    query = f"""
    UPDATE flights
    SET {change} = %s
    WHERE flight_number = %s
    """

    cursor.execute(query, (new_value, flight_number))
    conn.commit()

    print("===============================================")
    print(f"Flight {flight_number} updated successfully.")
    print("===============================================")

#VIEW
def view_flights():
    cursor.execute(''' SELECT * FROM flights ''')
    flights = cursor.fetchall()
    print("\nAvailable Flights : ")
    for row in flights:
        flight = Flight(
            *row
        )
        flight.display()
    
#SEARCH
def search_flight():
    origin = input("Enter origin: ").strip()
    destination = input("Enter destination: ").strip()


    cursor.execute(''' SELECT * FROM flights 
    WHERE origin=%s AND destination=%s '''
                   ,(origin,destination))

    rows = cursor.fetchall()
    if not rows:
        raise FlightNotFoundError(f"No flight found from {origin} -> {destination}")
    flights = []
    FORMAT = "{:<10}{:<15}{:<13}{:<13}{:<10}{:<10}{:<12}{:<8}"
    print(FORMAT.format(
        "Flight No",
        "Flight Name",
        "Origin",
        "Destination",
        "Departure",
        "Arrival",
        "Price",
        "Seats"
    ))
    print("-----------------------------------------------------------------------------------------")
    for row in rows:
        flight = Flight(*row)
        flight.display()
        flights.append(flight)
    return flights
    