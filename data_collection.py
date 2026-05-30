def get_traffic_data():
    north = int(input("Enter vehicles on North Road: "))
    south = int(input("Enter vehicles on South Road: "))
    east = int(input("Enter vehicles on East Road: "))
    west = int(input("Enter vehicles on West Road: "))

    return {
        "North Road": north,
        "South Road": south,
        "East Road": east,
        "West Road": west
    }
