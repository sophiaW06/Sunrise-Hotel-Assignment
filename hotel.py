"""
introducing my hotel class system now...
this will encapsulate all rooms, rather than focusing on a singular room
"""

from room import Room #to import the room class from my room.py file
#allows me to work with objects of the Room class in this file
class Hotel: #defining new Hotel class
    def __init__ (self, name): #assigning values to attributes of Hotel class
        self.name = name #to store hotel name
        self.rooms = [] #empty list... will store all room objects
        self.bookings = [] #empty list... will store all booking objects
    def add_room(self, room):
        self.rooms.append(room) #append room (object) to room list 
    def show_available_rooms(self): #method displaying avaiable rooms
        print(f"Available rooms in {self.name}:") #f-string inserts hotel name into string...
        for room in self.rooms:
            if room.is_available: #room = available, print(room nmbr, price per night, type...)
                room.display_details() #calling display_details method from room.py files to show room details
    def show_all_rooms(self): #method displaying every room
        print(f"All rooms in {self.name}:") #self.name to display Sunshine Hotel's name
        for room in self.rooms: #looping through room objects contained in rooms list
            room.display_details() #calling display_details method from room.py to show details of avaiable/unavailable rooms


# TEST SECTION!!!
if __name__ == "__main__":
    hotel = Hotel("Sunrise Hotel")

    room1 = Room(101, "Single", 45.00)
    room2 = Room(102, "Double", 65.00)
    room3 = Room(103, "Suite", 100.00)
    hotel.add_room(room1)
    hotel.add_room(room2)
    hotel.add_room(room3)

    # Test available rooms
    room2.book_room()  # Book room 102
    hotel.show_available_rooms()

    # Test all rooms
    print("\n--- ALL ROOMS ---")
    hotel.show_all_rooms()
   