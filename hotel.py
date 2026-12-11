"""
introducing my hotel class system now...
this will encapsulate all rooms, rather than focusing on a singular room
"""
from datetime import datetime #for checking booking availability for specific dates... implementing date measurements 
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
    def check_room_availability(self, room_number, check_in_date, check_out_date):
        #convert date strings into date objects
        new_check_in = datetime.strptime(check_in_date, "%Y-%m-%d")
        new_check_out = datetime.strptime(check_out_date, "%Y-%m-%d")
        #ensure check-out is after check-in
        if new_check_in >= new_check_out:
            print("Check-out date must be AFTER check-in date. Please try again.")
            return False
        #check whether the room exists
        room_exists = False
        for room in self.rooms:
            if room.room_number == room_number:
                room_exists = True
                break
        if not room_exists:
            print(f"Room {room_number} does not exist.")
            return False
        #check for overlapping dates
        for booking in self.bookings:
            if booking.room_number == room_number and booking.status == "Confirmed Booking":
                existing_check_in = datetime.strptime(booking.check_in_date, "%Y-%m-%d")
                existing_check_out = datetime.strptime(booking.check_out_date, "%Y-%m-%d")
                if new_check_in < existing_check_out and new_check_out > existing_check_in:
                    print(f"Sorry, Room {room_number} has already been booked for the selected dates.")
                    return False
        return True
    def book_room_for_guests(self, booking): #method for booking guest rooms
        #check whether the requested dates are available
        if not self.check_room_availability(
            booking.room_number,
            booking.check_in_date,
            booking.check_out_date
        ):
            return False
        #add the booking to the hotel's booking list
        self.make_booking(booking)
        #display booking confirmation
        print(f"Room {booking.room_number} has been booked successfully!")
        return True
    def cancel_hotel_booking(self, booking_id, reason): #method for cancelling bookings
        for booking in self.bookings: #loops through bookings list
            if booking.booking_id == booking_id:
                booking.cancel_booking(reason) #calls cancel_booking method from bookings.py
                for room in self.rooms: #debated doing self.bookings.remove(booking) here but decided to keep the booking in the list for record keeping...
                    if room.room_number == booking.room_number: #if room num. in room obj = room num. in booking obj, release room
                        return True #if cancellation successful
        print(f"Booking {booking_id} was not found.") #if booking ID in booking obj != booking ID in bookings list, print msg
        return False #cancellation unsuccessful

# TEST SECTION!!!


# if __name__ == "__main__":
#     hotel = Hotel("Sunrise Hotel")

#     room1 = Room(101, "Single", 45.00)
#     room2 = Room(102, "Double", 65.00)
#     room3 = Room(103, "Suite", 100.00)

#     hotel.add_room(room1)
#     hotel.add_room(room2)
#     hotel.add_room(room3)

#     booking1 = Booking(1, "John Doe", 102, "2026-12-15", "2026-12-19", 4)

#     #testing multiple bookings for the same room...
#     booking2 = Booking(2, "Jane Doe", 102, "2026-12-17", "2026-12-20", 3)

#     booking3 = Booking(3, "Apple Smith", 102, "2026-12-20", "2026-12-25", 5)
#     hotel.book_room_for_guests(booking1)
#     hotel.book_room_for_guests(booking2)  # this SHOULD fail due to overlapping dates for room 102, and this is also taking place BEFORE the cancellation.
#     hotel.book_room_for_guests(booking3)  # this SHOULD succeed as it does not overlap with booking1
#     print("\n--- ALL ROOMS ---")
#     hotel.show_all_rooms()

#     print("\n--- DATE AVAILABILITY TESTS ---")

#     print("Test 1: Different dates")
#     print(hotel.check_room_availability(102, "2026-12-19", "2026-12-23"))

#     print("\nTest 2: Overlapping dates")
#     print(hotel.check_room_availability(102, "2026-12-17", "2026-12-20"))

#     print("\nTest 3: Different room")
#     print(hotel.check_room_availability(101, "2026-12-15", "2026-12-19"))

#     print("\n--- CANCELLING BOOKING ---")
#     hotel.cancel_hotel_booking(1, "Guest changed their plans")

#     print("\n--- UPDATED BOOKINGS ---")
#     hotel.show_all_bookings()

#     print("\n--- UPDATED ROOMS ---")
#     hotel.show_all_rooms()

