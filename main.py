def read_order_count():
    while True:
        user_input = input("Enter number of orders: ").strip()
        try:
            count = int(user_input)
            if count < 0:
                print("Please enter zero or a positive number.")
            else:
                return count
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def collect_orders(count):
    
    orders = []
    for i in range(1, count + 1):
        while True:
            food = input(f"Enter order {i}: ").strip()
            if not food:
                print("Order cannot be blank. Please enter a food name.")
            else:
                orders.append(food)
                break
    return orders

def complete_first_order(orders):
    
    if orders:
        completed_order = orders.pop(0)
        print(f"Completed order: {completed_order}")
    else:
        print("No order to complete.")

def display_remaining_orders(orders):
    
    if orders:
        print(f"Remaining orders: {', '.join(orders)}")
    else:
        print("No remaining orders.")

def main():
    print("College Canteen Order Queue")
    count = read_order_count()
    orders = collect_orders(count)

    if orders:
        print(f"Queue: {', '.join(orders)}")

    complete_first_order(orders)
    display_remaining_orders(orders)

if __name__ == "__main__":
    main()