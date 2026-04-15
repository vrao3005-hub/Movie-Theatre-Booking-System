# Constants
TOTAL_SEATS = 350
MIN_AGE = 12
MAX_TICKETS_PER_BOOKING = 15

# Variables
remaining_seats = TOTAL_SEATS
total_bookings = 0
total_tickets_sold = 0
rejected_bookings = 0

# Main booking loop
while remaining_seats > 0:
    # Ask user for number of tickets
    tickets = int(input("Enter number of tickets to book (0 to exit): "))

    # Exit condition
    if tickets == 0:
        print("\nBooking session ended by user.\n")
        break

    # Validate number of tickets
    if tickets < 1 or tickets > MAX_TICKETS_PER_BOOKING:
        print("Invalid number of tickets (must be 1–15). Try again.")
        continue  # skip to next loop iteration

    # Check if enough seats remain
    if tickets > remaining_seats:
        print(f"Only {remaining_seats} seats remaining — cannot book {tickets}.")
        continue

    # Process ages
    valid_booking = True
    ages = []
    for i in range(tickets):
        age = int(input(f"Enter age of person {i+1}: "))
        if age < MIN_AGE:
            valid_booking = False
        ages.append(age)

    # Validate age restriction
    if not valid_booking:
        print("BOOKING REJECTED - Age restriction (12+ only).")
        rejected_bookings += 1
        continue

    # Confirm booking
    total_bookings += 1
    total_tickets_sold += tickets
    remaining_seats -= tickets
    print(f"BOOKING CONFIRMED - {tickets} tickets booked.\n")

    # Stop if theatre full
    if remaining_seats == 0:
        print("\nTheatre is now FULL!\n")
        break

# Final report
print("----- FINAL REPORT -----")
print(f"Total Bookings: {total_bookings}")
print(f"Total Tickets Sold: {total_tickets_sold}")
print(f"Rejected Bookings: {rejected_bookings}")
print(f"Remaining Seats: {remaining_seats}")
