# """
# - needs room number
# - needs room type (single, double, suite...)
# - needs PPN (price per night)
# - needs to show availability status

# - i will use CLASS as a template rather than creating separate variables for each room...

# CLASS DEFINED x 
#
# """

class Room: #defining new class
    def __init__(self, room_number, room_type, room_price_per_night):  #__init__ assigning values to the attributes of the Room class
        self.room_number = room_number #self referring to created object  #room_number receives the room number, number stored as object attribute 
        self.room_type = room_type 
        self.room_price_per_night = room_price_per_night
        self.is_available = True  #room available by default
    def display_details(self): #method display ROOM details... for usage in hotel.py file
        availability_status = "Available" if self.is_available else "Unavailable" #ternary operator to check room availability
        print(f"Room {self.room_number}: Type: {self.room_type}, Price per night: £{self.room_price_per_night:.2f}, Status: {availability_status}") #f-string inserts room nmbr, type, PPN, availability stat into string #.2f, fixed point notation... formatting instruction to set decimal places to 2 for PPN (i.e. £45.00)
    def book_room(self): 
        if self.is_available: 
            self.is_available = False #if room = available, set to False (booked)
            print(f"Room {self.room_number} has been booked.") #f-string inserts room number into the string
        else:
            print(f"Room {self.room_number} has already been booked, and is unavailable.") #if room = not available, print msg
    def release_room(self): #logic to make room available again
        if not self.is_available:
            self.is_available = True #if room is not available, set to True (room released, available)
            print(f"Room {self.room_number} has been released, and is now available to book.")
        else:
            print(f"Room {self.room_number} is already available for booking.") #if room is available, print msg
