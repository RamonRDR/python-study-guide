event = ("move", 3, 8)

match event:
    case ("login", name):
        print("Login:", name)
    case ("logout", name):
        print("Logout:", name)
    case ("move", x, y):
        print("Move:", x, y)
    case _:
        print("Unknown event")

option = 2

match option:
    case 1 | 2 | 3:
        print("Valid option")
    case _:
        print("Invalid option")
