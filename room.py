# """
# - needs room number
# - needs room type (single, double, suite...)
# - needs PPN (price per night)
# - needs to show availability status

# - i will use CLASS as a template rather than creating separate variables for each room...

# """

class Room: #defining new class
    def __init__(self, room_number, room_type, room_price_per_night):  #__init__ assigning values to the attributes of the Room class
        self.room_number = room_number #self referring to created object  #room_number receives the room number, number stored as object attribute 
        self.room_type = room_type 
        self.room_price_per_night = room_price_per_night
        self.is_available = True  #room available by default
    def book_room(self): 
        if self.is_available: 
            self.is_available = False #if room = available, set to False (booked)
            print(f"Room {self.room_number} has been booked.") #f-string inserts room number into the string
        else:
            print(f"Room {self.room_number} has already been booked, and is unavailable.") #if room = not available, print msg
