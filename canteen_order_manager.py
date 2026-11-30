order = []
food = ""

for i in range (1,6):
    food = input(f"Enter Order {i}: ")
    order.append(food)

print(f"Original Orders: \n{order}")

add_order = input("Enter Additional Order: ")
order.append(add_order)

print(f"Updated Orders: \n{order}")
priority = input("Enter priority order: ")
order.insert(0, priority)
print(f"Updated Orders: \n{order}")

search = input("\nSearch for an order: ")
if search in order:
    print(f"Number of Occurrences: {order.count(search)}")
    print(f"First Index: {order.index(search)}")
else:
    print("Order not found.")

cancel = input("\nEnter order to cancel: ")
if cancel in order:
    order.remove(cancel)
    print(f"Updated Orders: \n{order}")

print(f"Last Order Removed: {order.pop(-1)}")

final_order = order.sort()
print("===== FINAL ORDER REPORT =====")
print(f"Orders: {order}")
print(f"Total Remaining Orders: {len(order)}")
