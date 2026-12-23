def summarize_order(order_id, *items, **details):
    print("Order:", order_id)

    for item in items:
        print(item)

    for name, value in details.items():
        print(f"{name}: {value}")


summarize_order("A-104", "notebook", "pen", priority="normal", channel="online")
