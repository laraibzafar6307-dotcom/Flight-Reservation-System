
from Backend.flight import Flight
from Backend.passenger import Passenger
from Backend.booking import Booking

import json
from pathlib import Path


class ReservationSystem:

    def __init__(self):
        self.flights = []
        self.bookings = []

        self.data_dir = Path(__file__).resolve().parent.parent / "Data"

        self.flights_file = self.data_dir / "flights.json"
        self.bookings_file = self.data_dir / "bookings.json"

        self.load_data()

    def load_data(self):

        # Load Flights
        with open(self.flights_file, "r") as file:
            flights_data = json.load(file)

        for data in flights_data:
            flight = Flight(
                data["flight_id"],
                data["source"],
                data["destination"],
                data["date"],
                data["time"],
                data["price"],
                data["total_seats"]
            )

            flight.available_seats = data["available_seats"]
            self.flights.append(flight)

        print("Flights Loaded Successfully")

        # Load Bookings
        with open(self.bookings_file, "r") as file:
            bookings_data = json.load(file)

        for data in bookings_data:
            passenger = Passenger(
                data["passenger_id"],
                data["name"],
                data["age"],
                data["phone"],
                data["email"]
            )

            for flight in self.flights:
                if flight.flight_id == data["flight_id"]:

                    booking = Booking(
                        data["booking_id"],
                        passenger,
                        flight
                    )

                    booking.status = data["status"]
                    self.bookings.append(booking)
                    break

        print("Bookings Loaded Successfully")

    def save_flights(self):

        flights_data = []

        for flight in self.flights:
            flight_data = {
                "flight_id": flight.flight_id,
                "source": flight.source,
                "destination": flight.destination,
                "date": flight.date,
                "time": flight.time,
                "price": flight.price,
                "total_seats": flight.total_seats,
                "available_seats": flight.available_seats
            }

            flights_data.append(flight_data)

        with open(self.flights_file, "w") as file:
            json.dump(flights_data, file, indent=4)

        print("Flights Saved Successfully")

    def save_bookings(self):

        bookings_data = []

        for booking in self.bookings:
            booking_data = {
                "booking_id": booking.booking_id,
                "passenger_id": booking.passenger.passenger_id,
                "name": booking.passenger.name,
                "age": booking.passenger.age,
                "phone": booking.passenger.phone,
                "email": booking.passenger.email,
                "flight_id": booking.flight.flight_id,
                "status": booking.status
            }

            bookings_data.append(booking_data)

        with open(self.bookings_file, "w") as file:
            json.dump(bookings_data, file, indent=4)

        print("Bookings Saved Successfully")

    # Add New Flight
    def add_flight(self, flight):

        for existing_flight in self.flights:
            if existing_flight.flight_id == flight.flight_id:
                print("Flight Already Exists")
                return False

        self.flights.append(flight)
        self.save_flights()

        print("Flight Added Successfully")
        return True

    # Search Flight
    def search_flight(self, source, destination):

        found = False

        for flight in self.flights:
            if flight.source.lower() == source.lower() and flight.destination.lower() == destination.lower():
                flight.display_flight()
                found = True

        if not found:
            print("Flight Not Found")

    # Update Existing Flight
    def update_flight(self, flight_id, source, destination, date, time, price, total_seats):

        for flight in self.flights:

            if flight.flight_id == flight_id:

                confirmed_bookings = sum(
                    1 for booking in self.bookings
                    if booking.flight.flight_id == flight_id
                    and booking.status == "Confirmed"
                )

                if total_seats < confirmed_bookings:
                    print("Total seats cannot be less than confirmed bookings")
                    return False

                flight.source = source
                flight.destination = destination
                flight.date = date
                flight.time = time
                flight.price = price
                flight.total_seats = total_seats
                flight.available_seats = total_seats - confirmed_bookings

                self.save_flights()

                print("Flight Updated Successfully")
                return True

        print("Flight Not Found")
        return False

    # Delete Existing Flight
    def delete_flight(self, flight_id):

        for flight in self.flights:

            if flight.flight_id == flight_id:

                for booking in self.bookings:
                    if booking.flight.flight_id == flight_id:
                        print("Cannot Delete Flight Because Booking Records Exist")
                        return False

                self.flights.remove(flight)
                self.save_flights()

                print("Flight Deleted Successfully")
                return True

        print("Flight Not Found")
        return False

    # Book Flight
    def book_flight(self, booking):

        if booking.flight.available_seats > 0:
            booking.flight.available_seats -= 1
            self.bookings.append(booking)

            self.save_flights()
            self.save_bookings()

            print("Ticket Booked Successfully")
            return True

        print("No Seats Available")
        return False

    # Cancel Booking
    def cancel_booking(self, booking_id):

        for booking in self.bookings:
            if (
                booking.booking_id == booking_id
                and booking.status == "Confirmed"
            ):
                booking.cancel_booking()
                booking.flight.available_seats += 1

                self.save_flights()
                self.save_bookings()

                return True

        print("Booking Not Found")
        return False
