from services.flight_service import search_flight
from storage.db import cursor, conn
from models.booking import Booking
from models.flight import Flight
from exceptions import *

def book_ticket():
    flight = search_flight()
    flight_num = input("Enter flight Number to book: ")

    cursor.execute(''' SELECT * FROM flights WHERE flight_number=%s''',(flight_num,))
    f = cursor.fetchone()
    plane = Flight(*f)
        
    print("========================================")
    print("Available Seats:")
    print("----------------------------------------")
    cursor.execute('''SELECT seat_number FROM seats WHERE flight_number=%s AND is_booked=False''',(plane.flight_number,))
    rows = cursor.fetchall()
    available = []
    available = [row[0] for row in rows]
    print(available)

    quantity = input("Enter number of seats to book: ")
    quantity = int(quantity)
    if plane.available_seats<quantity:
        raise SeatAllotmentError("Not enough seats available.")

    print("Enter seat numbers: ")
    seats = []
    for i in range(quantity):
        seats.append(int(input()))

    for seat in seats:
        if seat not in available:
            raise SeatAllotmentError(f"Seat {seat} is invalid.")

    passenger_name = input("Enter passenger name: ").strip()

    for i in range(quantity):
        cursor.execute(''' SELECT is_booked FROM seats WHERE flight_number=%s AND seat_number=%s''',(plane.flight_number,seats[i]))
        row = cursor.fetchone()
        if row[0] is True:
            raise SeatAllotmentError(f"{seats[i]} is already booked! Select another seat")
    
        cursor.execute('''UPDATE seats SET is_booked=True 
        WHERE flight_number=%s AND seat_number=%s''',(plane.flight_number,seats[i]))
    conn.commit()

    cursor.execute(''' UPDATE flights
        SET available_seats=available_seats-%s 
        WHERE flight_number=%s
        ''',(quantity,plane.flight_number))
    conn.commit()

    for i in range(quantity):
        cursor.execute(''' INSERT INTO bookings 
                        (flight_number,passenger_name,seat_number,departure_time,arrival_time,price) 
                        VALUES ( %s ,%s,%s,%s, %s, %s)''',
                        (plane.flight_number,passenger_name,seats[i],plane.departure_time,plane.arrival_time,plane.price))
    conn.commit()
    cursor.execute('''SELECT booking_id FROM bookings WHERE flight_number=%s AND seat_number=%s''',(plane.flight_number,seats[0]))
    booking_id = cursor.fetchone()[0]

    if len(seats) == 1:
        print("-----------------------------------------------------------------------------")
        print(f"Seat No: {seats} is booked by {passenger_name} with Booking ID: {booking_id}\n")
        print("-----------------------------------------------------------------------------")
    else:
        print("-----------------------------------------------------------------------------")
        print(f"Seat No: {seats} are booked by {passenger_name} with Booking ID: {booking_id}\n")
        print("-----------------------------------------------------------------------------")

def cancel_ticket():
    booking_id = input("Enter booking ID to cancel: ")

    cursor.execute(''' SELECT flight_number,seat_number FROM bookings WHERE booking_id=%s''',(booking_id,))
    row = cursor.fetchone()
    if row is None:
            raise BookingNotFoundError(f"No booking found with ID {booking_id}")
    
    flight_num = row[0]
    seat_num = row[1]

    cursor.execute(''' SELECT flight_number,passenger_name FROM bookings WHERE booking_id=%s''',(booking_id,))
    row = cursor.fetchone()
    flight_number = row[0]
    passenger_name=row[1]

    cursor.execute('''SELECT seat_number FROM bookings WHERE flight_number=%s AND passenger_name=%s''',(flight_number,passenger_name))
    rows = cursor.fetchall()
    seats = []
    seats = [row[0] for row in rows]

    num_of_cancelled_seats = len(seats)
    for i in range(num_of_cancelled_seats):
        cursor.execute(''' DELETE FROM bookings
        WHERE seat_number=%s ''',(seats[i],))
    conn.commit()

    cursor.execute(''' UPDATE flights
     SET available_seats=available_seats+%s
      WHERE flight_number=%s ''',(num_of_cancelled_seats,flight_num))
    conn.commit()

    for i in range(num_of_cancelled_seats):
        cursor.execute('''UPDATE seats 
        SET is_booked=False 
        WHERE flight_number=%s AND seat_number=%s''',(flight_num,seats[i]))
    conn.commit()
    print("-----------------------------------------------------------------------")
    print(f"Booking {booking_id} for Seat No {seats} cancelled successfully.")
    print("-----------------------------------------------------------------------")

def view_my_bookings():
    booking_id = input("Enter your booking id : ")
    cursor.execute('''SELECT booking_id,flight_number,passenger_name,seat_number,departure_time,arrival_time,price
    FROM bookings
    WHERE booking_id=%s''',(booking_id,))
    rows = cursor.fetchall()
    if not rows:
        print("------------------------------------------------------------------------")
        raise BookingNotFoundError(f"No booking found with the bookind id: {booking_id}")
    for row in rows:
        booking = Booking(*row)
        booking.display()