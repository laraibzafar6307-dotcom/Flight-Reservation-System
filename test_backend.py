from Backend.flight import Flight
from Backend.reservation_system import ReservationSystem

system = ReservationSystem()

flight = Flight(
    101,
    "Lahore",
    "Karachi",
    "2026-12-20",
    "10:00 AM",
    15000,
    50
)

print("\n--- Duplicate Flight Test ---")

system.add_flight(flight)