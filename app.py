
import streamlit as st

from Backend.reservation_system import ReservationSystem
from Backend.flight import Flight
from Backend.passenger import Passenger
from Backend.booking import Booking


st.set_page_config(
    page_title="Flight Reservation System",
    page_icon="✈️",
    layout="wide"
)

# Backend system
system = ReservationSystem()


def get_flight_data():
    flights_data = []

    for flight in system.flights:
        flights_data.append({
            "Flight ID": flight.flight_id,
            "From": flight.source,
            "To": flight.destination,
            "Date": flight.date,
            "Time": flight.time,
            "Price": flight.price,
            "Available Seats": flight.available_seats
        })

    return flights_data


def home_page():
    st.title("✈️ Flight Reservation System")
    st.write("Welcome! Yahan se aap flights dekh kar ticket book kar sakte hain.")

    st.subheader("Available Flights")

    flights_data = get_flight_data()

    if flights_data:
        st.dataframe(flights_data, use_container_width=True)
    else:
        st.info("No flights available.")


def search_flights_page():
    st.title("Search Flights")

    cities = sorted(set(
        flight.source for flight in system.flights
    ) | set(
        flight.destination for flight in system.flights
    ))

    if not cities:
        st.info("No flights available for searching.")
        return

    source = st.selectbox("Select Departure City", cities)
    destination = st.selectbox("Select Destination City", cities)

    if st.button("Search Flights"):
        if source == destination:
            st.warning("Departure aur destination city different honi chahiye.")
        else:
            found_flights = []

            for flight in system.flights:
                if flight.source == source and flight.destination == destination:
                    found_flights.append({
                        "Flight ID": flight.flight_id,
                        "From": flight.source,
                        "To": flight.destination,
                        "Date": flight.date,
                        "Time": flight.time,
                        "Price": flight.price,
                        "Available Seats": flight.available_seats
                    })

            if found_flights:
                st.success("Flights Found!")
                st.dataframe(found_flights, use_container_width=True)
            else:
                st.warning("No flights found for this route.")


def book_ticket_page():
    st.title("Book Your Ticket")

    available_flights = [
        flight for flight in system.flights
        if flight.available_seats > 0
    ]

    if not available_flights:
        st.warning("Currently no seats are available.")
        return

    flight_options = {
        f"Flight {flight.flight_id}: {flight.source} to {flight.destination}": flight
        for flight in available_flights
    }

    selected_option = st.selectbox(
        "Select Flight",
        list(flight_options.keys())
    )

    selected_flight = flight_options[selected_option]

    st.subheader("Passenger Details")

    with st.form("booking_form"):
        name = st.text_input("Passenger Name")
        age = st.number_input("Age", min_value=1, max_value=100, step=1)
        phone = st.text_input("Phone Number")
        email = st.text_input("Email Address")

        submit = st.form_submit_button("Book Ticket")

    if submit:
        if not name.strip() or not phone.strip() or not email.strip():
            st.warning("Please fill all passenger details.")
        else:
            booking_id = max(
                [booking.booking_id for booking in system.bookings],
                default=1000
            ) + 1

            passenger_id = max(
                [booking.passenger.passenger_id for booking in system.bookings],
                default=0
            ) + 1

            passenger = Passenger(
                passenger_id,
                name,
                int(age),
                phone,
                email
            )

            booking = Booking(
                booking_id,
                passenger,
                selected_flight
            )

            if selected_flight.available_seats > 0:
                system.book_flight(booking)

                if booking in system.bookings:
                    st.success("Ticket Booked Successfully!")
                    st.write("Booking ID:", booking_id)
                    st.write("Passenger Name:", name)
                    st.write("Flight ID:", selected_flight.flight_id)
                else:
                    st.error("Booking could not be completed.")
            else:
                st.warning("No seats available.")


def my_bookings_page():
    st.title("My Bookings")
    st.write("View your flight booking details here.")

    st.subheader("Booking History")

    if not system.bookings:
        st.info("No bookings found.")
        return

    for booking in system.bookings:
        with st.container(border=True):
            st.write("Booking ID:", booking.booking_id)
            st.write("Passenger:", booking.passenger.name)
            st.write("Flight ID:", booking.flight.flight_id)

            route = (
                booking.flight.source
                + " - "
                + booking.flight.destination
            )

            st.write("Route:", route)
            st.write("Status:", booking.status)

            if booking.status == "Confirmed":
                if st.button(
                    "Cancel Booking",
                    key=f"cancel_{booking.booking_id}"
                ):
                    system.cancel_booking(booking.booking_id)
                    st.success("Booking Cancelled Successfully!")
                    st.rerun()


def main():
    st.sidebar.title("Navigation")

    page = st.sidebar.radio(
        "Go to",
        ["Home", "Search Flights", "Book Ticket", "My Bookings", "Admin"]
    )

    if page == "Home":
        home_page()

    elif page == "Search Flights":
        search_flights_page()

    elif page == "Book Ticket":
        book_ticket_page()

    elif page == "My Bookings":
        my_bookings_page()

    
    elif page == "Admin":
        st.title("Admin Panel")
        st.write("Add and manage flight details.")

        st.subheader("Add New Flight")

        with st.form("add_flight_form"):

            flight_id = st.number_input(
                "Flight ID",
                min_value=1,
                step=1
            )

            source = st.text_input("Source City")
            destination = st.text_input("Destination City")

            date = st.date_input("Flight Date")

            time = st.text_input(
                "Flight Time",
                placeholder="Example: 10:00 AM"
            )

            price = st.number_input(
                "Ticket Price",
                min_value=1,
                step=500
            )

            total_seats = st.number_input(
                "Total Seats",
                min_value=1,
                step=1
            )

            submit = st.form_submit_button("Add Flight")

        if submit:

            if not source.strip() or not destination.strip() or not time.strip():
                st.warning("Please fill all fields.")

            elif source.strip().lower() == destination.strip().lower():
                st.warning("Source and destination must be different.")

            else:
                new_flight = Flight(
                    int(flight_id),
                    source.strip(),
                    destination.strip(),
                    str(date),
                    time.strip(),
                    int(price),
                    int(total_seats)
                )

                result = system.add_flight(new_flight)

                if result:
                    st.success("Flight Added Successfully!")
                    st.rerun()
                else:
                    st.error("Flight ID already exists.")



if __name__ == "__main__":
    main()
