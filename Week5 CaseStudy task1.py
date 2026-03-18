# Starting ID number
item_counter = 1000

def add_inventory_item():
    global item_counter
    
    print("Adding Inventory Item")
    
    # Get user input for item details
    name = input("Enter Item Name: ")
    qty = int(input("Enter Quantity: "))
    price = float(input("Enter Price per Item: "))
    
    # Set the current ID and increment the counter for next time
    current_id = item_counter
    item_counter += 1
    
    # Display the results
    print(f"\nItem Name: {name}")
    print(f"Item ID: {current_id}")
    print(f"Quantity: {qty}")
    print(f"Price per Item: ${price}")
    
    # Return data as a list
    return [name, current_id, qty, price]
add_inventory_item()


