booked_rooms = set()
customers = []

def display_main_menu():
    print("\n==================== Hotel Management System ====================")
    print("1. Book a Room")
    print("2. Calculate Room Rent")
    print("3. Order Food")
    print("4. Show Food Bill")
    print("5. Show Total Bill")
    print("6. View Booked Rooms")
    print("7. Exit")
    print("=================================================================\n")

def book_room():
    customer = {}
    print("\n--- Room Booking ---")
    customer['name'] = input("Enter your Name       : ")
    customer['address'] = input("Enter your Address    : ")
    room_no = int(input("Enter Room Number     : "))

    if room_no in booked_rooms:
        print(f"Room {room_no} is already booked. Choose another.")
        return

    customer['room_number'] = room_no
    booked_rooms.add(room_no)

    print("\nRoom Types:")
    print("1. AC Large (₹6000/day)")
    print("2. AC Small (₹5000/day)")
    print("3. Non-AC Large (₹4000/day)")
    print("4. Non-AC Small (₹3000/day)")

    room_type = int(input("Choose room type (1-4): "))
    days = int(input("Number of days to stay: "))

    rates = {1: 6000, 2: 5000, 3: 4000, 4: 3000}
    customer['room_rent'] = rates.get(room_type, 0) * days
    customer['food_bill'] = 0
    customer['extra_charge'] = 500

    customers.append(customer)
    print(f"Room {room_no} booked successfully!\n")

def calculate_room_rent():
    if not customers:
        print("No customer data found.")
        return
    print(f"Room Rent: ₹{customers[-1]['room_rent']}")

def order_food():
    if not customers:
        print("No customer found. Book a room first.")
        return

    menu = {
        1: ("Water", 20),
        2: ("Tea", 10),
        3: ("Breakfast Combo", 90),
        4: ("Lunch", 110),
        5: ("Dinner", 150)
    }

    print("\n--- Restaurant Menu ---")
    for k, v in menu.items():
        print(f"{k}. {v[0]} - ₹{v[1]}")

    while True:
        choice = int(input("Choose item (1-5), 6 to exit: "))
        if choice == 6:
            break
        elif choice in menu:
            qty = int(input("Quantity: "))
            customers[-1]['food_bill'] += menu[choice][1] * qty
        else:
            print("Invalid choice.")

    print("Food ordered successfully!")

def show_food_bill():
    if not customers:
        print("No customer data found.")
        return
    print(f"Food Bill: ₹{customers[-1]['food_bill']}")

def show_total_bill():
    if not customers:
        print("No customer data found.")
        return
    c = customers[-1]
    total = c['room_rent'] + c['food_bill'] + c['extra_charge']
    print("\n--- Final Bill Receipt ---")
    print(f"Name           : {c['name']}")
    print(f"Room Number    : {c['room_number']}")
    print(f"Room Rent      : ₹{c['room_rent']}")
    print(f"Food Bill      : ₹{c['food_bill']}")
    print(f"Extra Charges  : ₹{c['extra_charge']}")
    print(f"Total Amount   : ₹{total}")

def view_booked_rooms():
    if booked_rooms:
        print("Booked Rooms:", booked_rooms)
    else:
        print("No rooms booked yet.")

def main():
    while True:
        display_main_menu()
        choice = int(input("Enter your choice: "))

        if choice == 1:
            book_room()
        elif choice == 2:
            calculate_room_rent()
        elif choice == 3:
            order_food()
        elif choice == 4:
            show_food_bill()
        elif choice == 5:
            show_total_bill()
        elif choice == 6:
            view_booked_rooms()
        elif choice == 7:
            print("Thank you for using the Hotel Management System!")
            break
        else:
            print("Invalid choice.")

main()
