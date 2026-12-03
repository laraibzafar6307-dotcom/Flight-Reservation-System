
class Flight:

    def __init__(self, flight_id, source, destination, date, time, price, total_seats):
        self.flight_id = flight_id
        self.source = source
        self.destination = destination
        self.date = date
        self.time = time
        self.price = price
        self.total_seats = total_seats
        self.available_seats = total_seats

    def display_flight(self):
        print("Flight ID:", self.flight_id)
        print("Source:", self.source)
        print("Destination:", self.destination)
        print("Date:", self.date)
        print("Time:", self.time)
        print("Price:", self.price)
        print("Available Seats:", self.available_seats)
# Creating Flight object
flight1 = Flight(
    101,
    "Lahore",
    "Karachi",
    "2026-12-10",
    "10:00 AM",
    15000,
    50
)

# Calling method
flight1.display_flight()