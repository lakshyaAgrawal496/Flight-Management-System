class Flight:
    def __init__(self, flight_number,flight_name, origin, destination, departure_time, arrival_time, price, available_seats):
        self.flight_number = flight_number
        self.flight_name = flight_name
        self.origin = origin
        self.destination = destination
        self.departure_time = departure_time
        self.arrival_time = arrival_time
        self.price = price
        self.available_seats = available_seats

    def display(self):
        FORMAT = "{:<10}{:<15}{:<13}{:<13}{:<10}{:<10}{:<12}{:<8}"
        print(FORMAT.format(
            self.flight_number,
            self.flight_name,
            self.origin,
            self.destination,
            self.departure_time,
            self.arrival_time,
            f"₹{self.price:.2f}",
            self.available_seats
    ))