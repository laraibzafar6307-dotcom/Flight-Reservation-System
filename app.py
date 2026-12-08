import streamlit as st

flights = [
    {"Flight ID": "PK301", "Airline": "PIA", "From": "Lahore", "To": "Karachi", "Date": "2026-12-05", "Price": 18000},
    {"Flight ID": "PK302", "Airline": "PIA", "From": "Karachi", "To": "Islamabad", "Date": "2026-12-06", "Price": 20000},
    {"Flight ID": "AB210", "Airline": "AirBlue", "From": "Islamabad", "To": "Lahore", "Date": "2026-12-07", "Price": 12000},
]

cities = ["All", "Lahore", "Karachi", "Islamabad"]


def home_page():
    st.title("Flight Reservation System")
    st.write("Welcome! Yahan se aap flights dekh kar ticket book kar sakte hain.")
    st.subheader("Available Flights")
    st.dataframe(flights)


def search_page():
    st.title("Search Flights")
    source = st.selectbox("From", cities)
    destination = st.selectbox("To", cities)

    results = []
    for flight in flights:
        if source != "All" and flight["From"] != source:
            continue
        if destination != "All" and flight["To"] != destination:
            continue
        results.append(flight)

    if len(results) > 0:
        st.success(f"{len(results)} flight(s) mili")
        st.dataframe(results)
    else:
        st.warning("Is route par koi flight nahi mili")


def book_page():
    st.title("Book Ticket")
    st.write("Coming soon")


def bookings_page():
    st.title("My Bookings")
    st.write("Coming soon")


def admin_page():
    st.title("Admin Panel")
    st.write("Coming soon")


st.sidebar.title("Menu")
page = st.sidebar.radio("Go to", ["Home", "Search Flights", "Book Ticket", "My Bookings", "Admin"])

if page == "Home":
    home_page()
elif page == "Search Flights":
    search_page()
elif page == "Book Ticket":
    book_page()
elif page == "My Bookings":
    bookings_page()
else:
    admin_page()
