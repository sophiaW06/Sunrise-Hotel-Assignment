"""
introducing my hotel class system now...
this will encapsulate all rooms, rather than focusing on a singular room
"""

from room import Room #to import the room class from my room.py file
from bookings import Booking #to import the booking class from my bookings.py file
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
    def show_all_bookings(self): #method displaying all bookings
        print(f"All bookings in {self.name}:")
        for booking in self.bookings: #looping through booking objs contained in bookings list
            booking.display_details() #calling display_details method from bookings.py to show details of all bookings
            print("--------------------------------") #to separate booking visually 
    def make_booking(self, booking): #method for making a booking
        self.bookings.append(booking) #appends booking obj to list #accepts booking obj as argument
    def book_room_for_guests(self, booking): #method for booking guest rooms
            for room in self.rooms: #loop through room objs in room list
                if room.room_number == booking.room_number: #if room num. in room obj = room num. in booking obj, book room
                    if room.is_available: #if room = available, book room
                        room.book_room() #book_room method called from room.py
                        self.make_booking(booking) #make_booking method called... adds booking obj to bookings list
                        return True #if booking is successful
                    else:
                        print(f"Room {booking.room_number} is unavailable for booking.") #if room num. in room obj != room num. in booking obj, print msg
                        return False #booking unsuccessful 
            print(f"Room {booking.room_number} does not exist.")
            return False
    def cancel_hotel_booking(self, booking_id, reason): #method for cancelling bookings
        for booking in self.bookings: #loops through bookings list
            if booking.booking_id == booking_id:
                booking.cancel_booking(reason) #calls cancel_booking method from bookings.py
                for room in self.rooms: #debated doing self.bookings.remove(booking) here but decided to keep the booking in the list for record keeping...
                    if room.room_number == booking.room_number: #if room num. in room obj = room num. in booking obj, release room
                        room.release_room() #calls release_room method from room.py
                        return True #if cancellation successful
        print(f"Booking {booking_id} was not found.") #if booking ID in booking obj != booking ID in bookings list, print msg
        return False #cancellation unsuccessful

# TEST SECTION!!!


if __name__ == "__main__":
    hotel = Hotel("Sunrise Hotel")

    room1 = Room(101, "Single", 45.00)
    room2 = Room(102, "Double", 65.00)
    room3 = Room(103, "Suite", 100.00)

    hotel.add_room(room1)
    hotel.add_room(room2)
    hotel.add_room(room3)

    booking1 = Booking(1, "John Doe", 102, "2026-12-15", "2026-12-19", 4)

    hotel.book_room_for_guests(booking1)

    print("\n--- ALL ROOMS ---")
    hotel.show_all_rooms()

    print("\n--- CANCELLING BOOKING ---")
hotel.cancel_hotel_booking(1, "Guest changed their plans")

print("\n--- UPDATED BOOKINGS ---")
hotel.show_all_bookings()

print("\n--- UPDATED ROOMS ---")
hotel.show_all_rooms()