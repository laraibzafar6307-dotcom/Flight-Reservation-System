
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
