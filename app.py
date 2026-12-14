import streamlit as st

st.set_page_config(
    page_title="Flight Reservation System",
    page_icon="✈️",
    layout="wide"
)

flights = [
    {"Flight ID": "PK301", "Airline": "PIA", "From": "Lahore", "To": "Karachi", "Date": "2026-12-15", "Price": 18000},
    {"Flight ID": "PK302", "Airline": "PIA", "From": "Karachi", "To": "Islamabad", "Date": "2026-12-16", "Price": 20000},
    {"Flight ID": "AB210", "Airline": "AirBlue", "From": "Islamabad", "To": "Lahore", "Date": "2026-12-17", "Price": 12000},
]

cities = ["All", "Lahore", "Karachi", "Islamabad"]


def home_page():
    st.title("✈️ Flight Reservation System")
    st.write("Welcome! Yahan se aap flights dekh kar ticket book kar sakte hain.")

    st.subheader("Available Flights")
    st.dataframe(flights, use_container_width=True)


def search_flights_page():
    st.title("Search Flights")

    source = st.selectbox(
        "Select Departure City",
        cities[1:]
    )

    destination = st.selectbox(
        "Select Destination City",
        cities[1:]
    )

    if st.button("Search Flights"):
        if source == destination:
            st.warning("Departure aur destination city different honi chahiye.")
        else:
            found_flights = []

            for flight in flights:
                if flight["From"] == source and flight["To"] == destination:
                    found_flights.append(flight)

            if found_flights:
                st.success("Flights Found!")
                st.dataframe(found_flights, use_container_width=True)
            else:
                st.warning("No flights found for this route.")


def book_ticket_page():
    st.title("Book Your Ticket")

    flight_ids = [flight["Flight ID"] for flight in flights]

    selected_flight = st.selectbox(
        "Select Flight",
        flight_ids
    )

    st.subheader("Passenger Details")

    name = st.text_input("Passenger Name")
    age = st.number_input("Age", min_value=1, max_value=100, step=1)
    phone = st.text_input("Phone Number")
    email = st.text_input("Email Address")

    if st.button("Book Ticket"):
        if not name or not phone or not email:
            st.warning("Please fill all passenger details.")
        else:
            st.success("Booking request submitted successfully!")
            st.write("Flight ID:", selected_flight)
            st.write("Passenger Name:", name)

def my_bookings_page():
    st.title("My Bookings")
    st.write("View your flight booking details here.")

    bookings = [
        {
            "Booking ID": "BK1001",
            "Passenger": "Ali",
            "Flight ID": "PK301",
            "Route": "Lahore - Karachi",
            "Status": "Confirmed"
        },
        {
            "Booking ID": "BK1002",
            "Passenger": "Sara",
            "Flight ID": "PK302",
            "Route": "Karachi - Islamabad",
            "Status": "Confirmed"
        }
    ]

    st.subheader("Booking History")

    for booking in bookings:
        with st.container(border=True):
            st.write("Booking ID:", booking["Booking ID"])
            st.write("Passenger:", booking["Passenger"])
            st.write("Flight ID:", booking["Flight ID"])
            st.write("Route:", booking["Route"])
            st.write("Status:", booking["Status"])

            if st.button(
                "Cancel Booking",
                key=booking["Booking ID"]
            ):
                st.warning("Cancellation request submitted.")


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
        st.info("Admin Panel coming soon.")


if __name__ == "__main__":
    main()