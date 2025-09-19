# Create and manage farmers/buyers
from abc import ABC, abstractmethod #this help us to create abstract classes

class User(ABC):
    def __init__(self, name, phone, location):
        self.name = name
        self.phone = phone
        self.location = location

        @abstractmethod
        def to_dict(self):
            pass # This means subclasses must implent this method

# Farmer class that inherits from User
class Farmer(User):
    def __init__(self, name, phone, location, farm_size, crops, pin):
        # Call the parent User class constructor
        super().__init__(name, phone, location)
        self.farm_size = farm_size
        self.crops = crops
        self.pin = pin

    # Convert the farmer object to a dictionary for saving to file

    def to_dict(self):
        return {
            "type": "farmer",
            "name": self.name,
            "phone": self.phone,
            "location": self.location,
            "farm_size": self.farm_size,
            "crops": self.crops,
            "pin": self.pin
        }
    

# Create a Farmer object from a saved dictionary (for login)
@staticmethod

def from_dict(data):
    return Farmer(
    
        name=data["name"],
        phone=data["phone"],
        location=data["location"],
        farm_size=data["farm_size"],
        crops=data["crops"],
        pin=data["pin"]
    )