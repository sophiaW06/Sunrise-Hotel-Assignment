"""
#THIS IS FOR BOOKINGS

"""

class Booking:
    def __init__(self, booking_id, guest_name, room_number, check_in_date, check_out_date, number_of_nights):
        self.booking_id = booking_id  #UNIQUE REFERENCE
        self.guest_name = guest_name  #storing guest name in the booking object
        self.room_number = room_number #storing room no. in booking object
        self.check_in_date = check_in_date #storing date customer arrives in booking object
        self.check_out_date = check_out_date #storing date customer leaves 
        self.number_of_nights = number_of_nights #storing length of stay
        self.status = "Confirmed Booking" #set to this as default #can change later if customer cancels
    def calculate_bill(self, room_price_per_night): #defining method to accept room PPN as argument
            total_bill = room_price_per_night * self.number_of_nights #total bill = price per night * no. of nights
            return total_bill #returning total to be used in other parts of the program
    def cancel_booking(self, reason): #def method to accept cancellation reason as argument
         if self.status == "Confirmed Booking": #if the booking was confirmed, allow cancellation
              self.status = "Cancelled Booking" #status changed to cancelled when method is called
              print (f"Booking {self.booking_id} has been cancelled. Reason: {reason}. Thank you for your input!") #f-string inserts booking ID and reason into string
         else:
              print(f"Booking {self.booking_id} cannot be cancelled.") #if booking = cancelled, print msg
    def display_details(self): #method displaying booking details
         print(f"Booking ID: {self.booking_id}")
         print(f"Guest Name: {self.guest_name}")
         print(f"Room Number: {self.room_number}")
         print(f"Check-in Date: {self.check_in_date}")
         print(f"Check-out Date: {self.check_out_date}")
         print(f"Number of Nights: {self.number_of_nights}")
         print(f"Status: {self.status}")

#TESTING!!!
# if __name__ == "__main__":
#     booking1 = Booking(1, "John Doe", "12345678910", 102, "2026-12-15", 4)

#     bill = booking1.calculate_bill(65.00)

#     print(f"Total bill: £{bill:.2f}")
#     booking1.cancel_booking("Guest changed their plans")
#     booking1.display_details()