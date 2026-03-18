# ID starts at 1000
id_counter = 1000

# Task 1: Function to add item
def add_inventory_item():
    global id_counter
    
    print(" Adding Inventory Item")
    
    # Get user inputs
    name = input("Item Name: ")
    qty = int(input("Quantity: "))
    price = float(input("Price per Item: "))
    
    # Set the ID and add 1 for the next item
    current_id = id_counter
    id_counter += 1
    
    # Show the inputs
    print(f"\nItem Name: {name}")
    print(f"Item ID: {current_id}")
    print(f"Quantity: {qty}")
    print(f"Price per Item: ${price:}")
    
    # Return all data in a list
    return [name, current_id, qty, price]

# Task 2: Function to calculate total value
def calculate_total_value():
    
    item_data = add_inventory_item()
    
    # Get qty from position 2 and price from position 3
    qty = item_data[2]
    price = item_data[3]
    
    # Multiply qty by price
    total = qty * price
    
    # Show the final total
    print(f"Total Value: ${total: }")
    
    # Return the total
    return total

calculate_total_value()
