class Booking:
    def __init__(self,booking_id, flight_number, passenger_name, seat_number,departure_time,arrival_time, price):
        self.booking_id = booking_id
        self.flight_number = flight_number
        self.passenger_name = passenger_name
        self.seat_number = seat_number
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.price = price

    def display(self):
        print("===============================================================")
        print("                     YOUR BOOKING                              ")
        print(f"Booking ID: {self.booking_id}")
        print(f"Flight Number: {self.flight_number}")
        print(f"Passenger Name: {self.passenger_name}")
        print(f"Seat Number: {self.seat_number}")
        print(f"Departure time : {self.departure_time}")
        print(f"Arrival time : {self.arrival_time}")
        print(f"Price: ₹{self.price}")
        print("----------------------------------------------------------------")

    

    