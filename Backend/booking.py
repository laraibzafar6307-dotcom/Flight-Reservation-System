
class Booking:

    def __init__(self, booking_id, passenger, flight):
        self.booking_id = booking_id
        self.passenger = passenger
        self.flight = flight
        self.status = "Confirmed"

    def display_booking(self):
        print("Booking ID:", self.booking_id)
        print("Passenger:", self.passenger.name)
        print("Flight ID:", self.flight.flight_id)
        print("Status:", self.status)

    def cancel_booking(self):
        self.status = "Cancelled"
        print("Booking Cancelled Successfully")


# Testing will be done separately
from flight import Flight
from passenger import Passenger

flight1 = Flight(101, "Lahore", "Karachi", "2026-12-10", "10:00 AM", 15000, 50)

passenger1 = Passenger(1, "Laraib", 19, "03001234567", "laraib@gmail.com")

booking1 = Booking(1001, passenger1, flight1)

booking1.display_booking()