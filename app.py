
import streamlit as st
import re

from Backend.reservation_system import ReservationSystem
from Backend.flight import Flight
from Backend.passenger import Passenger
from Backend.booking import Booking


st.set_page_config(
    page_title="Flight Reservation System",
    page_icon="✈️",
    layout="wide"
)

# Backend System
system = ReservationSystem()

# Admin Credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

# Session State
if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False


# ---------------- HELPER FUNCTION ----------------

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


# ---------------- HOME PAGE ----------------

def home_page():

    st.title("✈️ Flight Reservation System")
    st.write("Welcome! You can view available flights and book your tickets here.")

    st.subheader("Available Flights")

    flights_data = get_flight_data()

    if flights_data:
        st.dataframe(flights_data, width="stretch")
    else:
        st.info("No flights available.")


# ---------------- SEARCH FLIGHTS ----------------

def search_flights_page():

    st.title("Search Flights")

    cities = sorted(
        set(flight.source for flight in system.flights)
        | set(flight.destination for flight in system.flights)
    )

    if not cities:
        st.info("No flights available for searching.")
        return

    source = st.selectbox("Select Departure City", cities)
    destination = st.selectbox("Select Destination City", cities)

    if st.button("Search Flights"):

        if source.lower() == destination.lower():
            st.warning("Departure and destination must be different.")

        else:

            found_flights = []

            for flight in system.flights:

                if (
                    flight.source.lower() == source.lower()
                    and flight.destination.lower() == destination.lower()
                    and flight.available_seats > 0
                ):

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
                st.dataframe(found_flights, width="stretch")

            else:
                st.warning("No flights found for this route.")


# ---------------- BOOK TICKET ----------------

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
        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100,
            step=1
        )
        phone = st.text_input("Phone Number")
        email = st.text_input("Email Address")

        submit = st.form_submit_button("Book Ticket")

    if submit:

        if not name.strip() or not phone.strip() or not email.strip():
            st.warning("Please fill all passenger details.")

        elif not re.fullmatch(r"[A-Za-z ]+", name.strip()):
            st.error("Name should contain only letters and spaces.")

        elif not re.fullmatch(r"03[0-9]{9}", phone.strip()):
            st.error("Phone number must be 11 digits and start with 03.")

        elif not re.fullmatch(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            email.strip()
        ):
            st.error("Please enter a valid email address.")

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
                name.strip(),
                int(age),
                phone.strip(),
                email.strip()
            )

            booking = Booking(
                booking_id,
                passenger,
                selected_flight
            )

            result = system.book_flight(booking)

            if result:
                st.success("Ticket Booked Successfully!")
                st.write("Booking ID:", booking_id)
                st.write("Passenger Name:", name)
                st.write("Flight ID:", selected_flight.flight_id)

            else:
                st.error("Booking could not be completed.")


# ---------------- MY BOOKINGS ----------------

def my_bookings_page():

    st.title("My Bookings")
    st.subheader("Booking History")

    if not system.bookings:
        st.info("No bookings found.")
        return

    for booking in system.bookings:

        with st.container(border=True):

            st.write("Booking ID:", booking.booking_id)
            st.write("Passenger:", booking.passenger.name)
            st.write("Flight ID:", booking.flight.flight_id)

            st.write(
                "Route:",
                booking.flight.source,
                "-",
                booking.flight.destination
            )

            st.write("Status:", booking.status)

            if booking.status == "Confirmed":

                if st.button(
                    "Cancel Booking",
                    key=f"cancel_{booking.booking_id}"
                ):

                    result = system.cancel_booking(booking.booking_id)

                    if result:
                        st.success("Booking Cancelled Successfully!")
                        st.rerun()

                    else:
                        st.error("Booking could not be cancelled.")


# ---------------- ADMIN LOGIN ----------------

def admin_login_page():

    st.title("Admin Login")
    st.write("Please login to access the Admin Panel.")

    with st.form("admin_login_form"):

        username = st.text_input("Admin Username")
        password = st.text_input(
            "Admin Password",
            type="password"
        )

        login = st.form_submit_button("Login")

    if login:

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:

            st.session_state.admin_logged_in = True
            st.success("Admin Login Successful!")

        else:
            st.error("Invalid Username or Password.")


# ---------------- ADMIN DASHBOARD ----------------

def admin_dashboard():

    st.title("Admin Dashboard")

    total_flights = len(system.flights)
    total_bookings = len(system.bookings)

    available_seats = sum(
        flight.available_seats for flight in system.flights
    )

    confirmed_bookings = sum(
        1 for booking in system.bookings
        if booking.status == "Confirmed"
    )

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    col1.metric("Total Flights", total_flights)
    col2.metric("Total Bookings", total_bookings)
    col3.metric("Confirmed Bookings", confirmed_bookings)
    col4.metric("Available Seats", available_seats)


# ---------------- MANAGE FLIGHTS ----------------

def manage_flights_page():

    st.title("Manage Flights")

    action = st.radio(
        "Select Action",
        [
            "Add Flight",
            "View All Flights",
            "Update Flight",
            "Delete Flight"
        ],
        horizontal=True
    )

    # ADD FLIGHT

    if action == "Add Flight":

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

                else:
                    st.error("Flight ID already exists.")

    # VIEW ALL FLIGHTS

    elif action == "View All Flights":

        st.subheader("All Flights")

        flights_data = get_flight_data()

        if flights_data:
            st.dataframe(flights_data, width="stretch")

        else:
            st.info("No flights available.")

    # UPDATE FLIGHT

    elif action == "Update Flight":

        st.subheader("Update Flight Details")

        if not system.flights:
            st.info("No flights available.")
            return

        flight_options = {
            f"{flight.flight_id} - {flight.source} to {flight.destination}": flight
            for flight in system.flights
        }

        selected = st.selectbox(
            "Select Flight",
            list(flight_options.keys())
        )

        selected_flight = flight_options[selected]

        with st.form("update_flight_form"):

            source = st.text_input(
                "Source City",
                value=selected_flight.source
            )

            destination = st.text_input(
                "Destination City",
                value=selected_flight.destination
            )

            date = st.text_input(
                "Flight Date (YYYY-MM-DD)",
                value=selected_flight.date
            )

            time = st.text_input(
                "Flight Time",
                value=selected_flight.time
            )

            price = st.number_input(
                "Ticket Price",
                min_value=1,
                value=int(selected_flight.price)
            )

            total_seats = st.number_input(
                "Total Seats",
                min_value=1,
                value=int(selected_flight.total_seats)
            )

            update = st.form_submit_button("Update Flight")

        if update:

            if not source.strip() or not destination.strip() or not date.strip() or not time.strip():
                st.warning("Please fill all fields.")

            elif source.strip().lower() == destination.strip().lower():
                st.warning("Source and destination must be different.")

            else:

                result = system.update_flight(
                    selected_flight.flight_id,
                    source.strip(),
                    destination.strip(),
                    date.strip(),
                    time.strip(),
                    int(price),
                    int(total_seats)
                )

                if result:
                    st.success("Flight Updated Successfully!")
                    st.rerun()

                else:
                    st.error("Flight could not be updated.")

    # DELETE FLIGHT

    elif action == "Delete Flight":

        st.subheader("Delete Flight")

        if not system.flights:
            st.info("No flights available.")
            return

        flight_options = {
            f"{flight.flight_id} - {flight.source} to {flight.destination}": flight
            for flight in system.flights
        }

        selected = st.selectbox(
            "Select Flight to Delete",
            list(flight_options.keys())
        )

        selected_flight = flight_options[selected]

        st.write("Selected Flight ID:", selected_flight.flight_id)
        st.write(
            "Route:",
            selected_flight.source,
            "to",
            selected_flight.destination
        )

        if st.button("Delete Selected Flight"):

            result = system.delete_flight(selected_flight.flight_id)

            if result:
                st.success("Flight Deleted Successfully!")
                st.rerun()

            else:
                st.error(
                    "Flight cannot be deleted because booking records exist."
                )


# ---------------- ADMIN BOOKINGS ----------------

def admin_bookings_page():

    st.title("All Bookings")

    if not system.bookings:
        st.info("No bookings found.")
        return

    bookings_data = []

    for booking in system.bookings:

        bookings_data.append({
            "Booking ID": booking.booking_id,
            "Passenger": booking.passenger.name,
            "Flight ID": booking.flight.flight_id,
            "Route": (
                booking.flight.source
                + " - "
                + booking.flight.destination
            ),
            "Status": booking.status
        })

    st.dataframe(bookings_data, width="stretch")


# ---------------- MAIN FUNCTION ----------------

def main():

    st.sidebar.title("Navigation")

    page = st.sidebar.radio(
        "Go to",
        [
            "Home",
            "Search Flights",
            "Book Ticket",
            "My Bookings",
            "Admin"
        ]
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

        if not st.session_state.admin_logged_in:

            admin_login_page()

        else:

            st.sidebar.success("Admin Logged In")

            if st.sidebar.button("Admin Logout"):
                st.session_state.admin_logged_in = False
                st.rerun()

            admin_page = st.selectbox(
                "Admin Options",
                [
                    "Dashboard",
                    "Manage Flights",
                    "View All Bookings"
                ]
            )

            if admin_page == "Dashboard":
                admin_dashboard()

            elif admin_page == "Manage Flights":
                manage_flights_page()

            elif admin_page == "View All Bookings":
                admin_bookings_page()


if __name__ == "__main__":
    main()
