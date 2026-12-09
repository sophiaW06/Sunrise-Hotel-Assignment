# """
# - needs room number
# - needs room type (single, double, suite...)
# - needs PPN (price per night)
# - needs to show availability status

# - i will use CLASS as a template rather than creating separate variables for each room

# """

class Room: #defining new class
    def __init__(self, room_number, room_type, room_PPN):  #__init__ assigning values to the attributes of the Room class
        self.room_number = room_number #self referring to created object  #room_number receives the room number, number stored as object attribute 
        self.room_type = room_type 
        self.room_PPN = room_PPN
        self.is_available = True  #room available by default

room1 = Room(101, "Single", 45.00) #creating objects from class
room2 = Room(102, "Double", 65.00)
room3 = Room(103, "Suite", 100.00)

print(room1.room_number, room1.room_type, room1.room_PPN, room1.is_available) #printing the attributes of the object
print(room2.room_number, room2.room_type, room2.room_PPN, room2.is_available)
print(room3.room_number, room3.room_type, room3.room_PPN, room3.is_available)