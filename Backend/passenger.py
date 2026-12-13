
class Passenger:

    def __init__(self, passenger_id, name, age, phone, email):
        self.passenger_id = passenger_id
        self.name = name
        self.age = age
        self.phone = phone
        self.email = email

    def display_passenger(self):
        print("Passenger ID:", self.passenger_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Phone:", self.phone)
        print("Email:", self.email)