"""
# I'm using tkinter for this project :) no further installation required thankfully!

"""
from room import Room
from hotel import Hotel
from bookings import Booking
from currencyconv import convert_currency
import tkinter as tk
from tkinter import messagebox

# hotel logic
hotel = Hotel("Sunrise Hotel")

#adding rooms
hotel.add_room(Room(101, "Single", 45.00))
hotel.add_room(Room(102, "Double", 65.00))
hotel.add_room(Room(103, "Suite", 100.00))

# -------------------------------
# FUNCTIONS SECTION:

# VIEW ALL AVAILABLE ROOMS
def view_available_rooms():  #to display all available rooms...
    room_window = tk.Toplevel(root)
    room_window.title = "Available Rooms!"
    room_window.geometry("400x300")

    #HEADER
    tk.Label(room_window, text="Available Rooms!", font=("Calibri", 15, "bold")).pack(pady=10)
     #displaying room details...
    for room in hotel.rooms:
        if room.is_available:
            tk.Label(
                room_window,
                text=f"Room {room.room_number} - {room.room_type} - £{room.room_price_per_night:.2f} per night"
            ).pack(pady=5)

#hotel booking function
def make_booking(): # to open booking form and collect guest details...
    booking_window = tk.Toplevel(root)
    booking_window.title("Make a Booking")
    booking_window.geometry("400x450")
    #heading
    tk.Label(
        booking_window,
        text="Make a Booking",
        font=("Arial", 16, "bold")
    ).pack(pady=10)
    #guest name
    tk.Label(booking_window, text="Guest Name").pack()
    name_entry = tk.Entry(booking_window)
    name_entry.pack(pady=5)
    #room no.
    tk.Label(booking_window, text="Room Number").pack()
    room_entry = tk.Entry(booking_window)
    room_entry.pack(pady=5)
    #check-in
    tk.Label(booking_window, text="Check-in Date (YYYY-MM-DD)").pack()
    checkin_entry = tk.Entry(booking_window)
    checkin_entry.pack(pady=5)
    #check-out 
    tk.Label(booking_window, text="Check-out Date (YYYY-MM-DD)").pack()
    checkout_entry = tk.Entry(booking_window)
    checkout_entry.pack(pady=5)
    #no. of nights
    tk.Label(booking_window, text="Number of Nights").pack()
    nights_entry = tk.Entry(booking_window)
    nights_entry.pack(pady=5)
    #function to save the booking
        #function to save the booking
    def save_booking(): #stores data, saves newly made booking...
        guest_name = name_entry.get()
        room_number = room_entry.get()
        checkin_date = checkin_entry.get()
        checkout_date = checkout_entry.get()
        number_of_nights = nights_entry.get()
        #check that all fields have been completed
        if not guest_name or not room_number or not checkin_date or not checkout_date or not number_of_nights:
            messagebox.showerror("Error", "Please complete all fields.")
            return
        try:
            room_number = int(room_number)
            number_of_nights = int(number_of_nights)
            #generate new booking ID...
            booking_id = len(hotel.bookings) + 1
            #create new booking...
            booking = Booking(
                booking_id,
                guest_name,
                room_number,
                checkin_date,
                checkout_date,
                number_of_nights
            )
            #check room availability & save booking
            if hotel.book_room_for_guests(booking):
                messagebox.showinfo("Success", "Booking created successfully!")
                booking_window.destroy()
        except ValueError:
            messagebox.showerror("Error", "Room number and nights must be numbers.")
                #button to confirm booking
    tk.Button(
        booking_window,
        text="Confirm Booking",
        command=save_booking,
        width=20
        ).pack(pady=15)
#function to view all hotel bookings
def view_all_bookings():  #to view all created bookings...
    booking_window = tk.Toplevel(root)
    booking_window.title("All Bookings")
    booking_window.geometry("450x400")
    #heading
    tk.Label(
        booking_window,
        text="All Hotel Bookings",
        font=("Arial", 16, "bold")
    ).pack(pady=10)
    #display all bookings
    for booking in hotel.bookings:
        booking_details = (
            f"Booking ID: {booking.booking_id}\n"
            f"Guest: {booking.guest_name}\n"
            f"Room: {booking.room_number}\n"
            f"Check-in: {booking.check_in_date}\n"
            f"Check-out: {booking.check_out_date}\n"
            f"Status: {booking.status}"
        )
        tk.Label(
            booking_window,
            text=booking_details,
            justify="left"
        ).pack(pady=10)
    #msg if there are no bookings
    if not hotel.bookings:
        tk.Label(
            booking_window,
            text="There are currently no bookings."
        ).pack(pady=10)
#function to cancel a hotel booking
def cancel_booking():  #opens booking cancellation window...
    cancel_window = tk.Toplevel(root)
    cancel_window.title("Cancel a Booking")
    cancel_window.geometry("400x300")
    #heading
    tk.Label(
        cancel_window,
        text="Cancel a Booking",
        font=("Arial", 16, "bold")
    ).pack(pady=10)
    #booking ID
    tk.Label(cancel_window, text="Booking ID").pack()
    booking_id_entry = tk.Entry(cancel_window)
    booking_id_entry.pack(pady=5)
    #cancellation reason
    tk.Label(cancel_window, text="Reason for Cancellation").pack()
    reason_entry = tk.Entry(cancel_window)
    reason_entry.pack(pady=5)
    #function: process cancellation
    def confirm_cancellation(): #validates customer cancellation...
        booking_id = booking_id_entry.get()
        reason = reason_entry.get()
        if not booking_id or not reason:
            messagebox.showerror("Error", "Please complete all fields.")  #MESSAGEBOX INSTALLED
            return
        try:
            booking_id = int(booking_id)
            if hotel.cancel_hotel_booking(booking_id, reason):
                messagebox.showinfo("Success", "Booking cancelled successfully!")
                cancel_window.destroy()
            else:
                messagebox.showerror("Error", "Booking ID not found.")
        except ValueError:
            messagebox.showerror("Error", "Booking ID must be a number.")
    #confirmation button
    tk.Button(
        cancel_window,
        text="Confirm Cancellation",
        command=confirm_cancellation,
        width=25
    ).pack(pady=15)
#function to convert currency
def currency_converter():
    currency_window = tk.Toplevel(root)
    currency_window.title("Currency Converter")
    currency_window.geometry("350x300")
    #heading
    tk.Label(
        currency_window,
        text="Currency Converter",
        font=("Arial", 16, "bold")
    ).pack(pady=10)
    #amount to convert
    tk.Label(currency_window, text="Amount in GBP (£)").pack()
    amount_entry = tk.Entry(currency_window)
    amount_entry.pack(pady=5)
    #currency selection
    tk.Label(currency_window, text="Convert to (EUR, USD, etc.)").pack()
    currency_entry = tk.Entry(currency_window)
    currency_entry.pack(pady=5)
    #perform conversion function
    def convert():   #uses ER API to convert currency...
        try:
            amount = float(amount_entry.get())
            currency = currency_entry.get().upper()
            if amount <= 0 or not currency:
                messagebox.showerror("Error", "Please enter a valid amount and currency.")
                return
            result = convert_currency(amount, currency)
            if result is not None:
                messagebox.showinfo(
                    "Conversion Result",
                    f"£{amount:.2f} = {result:.2f} {currency}"
                )
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")
    #conversion bttn
    tk.Button(
        currency_window,
        text="Convert",
        command=convert,
        width=20
    ).pack(pady=15)
    #API attribute...
    tk.Label(
        currency_window,
        text="Exchange rates provided by ExchangeRate-API",
        font=("Arial", 8)
    ).pack(pady=5)

# -------------------------------

#MAIN APPLICATION WINDOW
root = tk.Tk()
root.title("Sunrise Hotel Booking System")
root.geometry("600x550")
#MAIN HEADER
title = tk.Label(root, text="SUNRISE HOTEL BOOKING", font=("Inter", 20, "bold"))
title.pack(pady=15) #vertical space / padding #provides more readability for the text
#SUBHEADER
subtitle = tk.Label(root, text="MANAGEMENT SYSTEM", font=("Inter", 12, "italic"))
subtitle.pack(pady=2.5) 

#AVAILABLE ROOMS BUTTON
rooms_button = tk.Button(root, text="View our Available Rooms!", width=30, command=view_available_rooms)
rooms_button.pack(pady=10)

#BOOKING BUTTON
booking_button = tk.Button(root, text="Make a Booking!", width=30, command=make_booking)
booking_button.pack(pady=10)

#VIEWING ALL BOOKINGS BUTTON
viewing_button = tk.Button(root, text="View all Bookings!", width=30, command=view_all_bookings)
viewing_button.pack(pady=10)

#CANCEL BOOKING BUTTON
cancel_button = tk.Button(root, text="Cancel Booking!", width=30, command=cancel_booking)
cancel_button.pack(pady=10)

#CURRENCY CONVERTER
converter_button = tk.Button(root, text="Convert Currency!", width=30, command=currency_converter)
converter_button.pack(pady=10)

#EXIT BUTTON
exit_button = tk.Button(root, text="Exit.", width=30, command=root.destroy) #to exit interface
exit_button.pack(pady=10)   #ends loop

root.mainloop()  #TO OPEN GUI