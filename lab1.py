class Star():
    def __init__(self, name, constellation, distance, weight):
        self.name = name
        self.constellation = constellation
        self.distance = distance
        self.weight = weight

def star_print(stars):
    if len(stars) == 0:
        print("The catalog is empty")
        input()
        return

    print(f"| {'Name':<15} | {'Constellation':<18} | {'Distance (ly)':<15} | {'Mass':<10} |")

    for star in stars:
        print(f"| {star.name:<15} | {star.constellation:<18} | "
              f"{star.distance:<15.2f} | {star.weight:<10.2f} |")

    input()
    return


def add_star(stars):
    if len(stars) >= 12:
        print("Unable to add: limit of 12 reached")
        return

    try:
        name = input("Enter the star's name: ")
        constellation = input("Enter the constellation: ")
        distance = float(input("Enter the distance: "))
        weight = float(input("Enter the weight: "))
        stars.append(Star(name, constellation, distance, weight))
        print("Added successfully")
    except ValueError:
        print("Distance and weight must be numbers")

    input()
    return 

def remove_star(stars):
    if len(stars) == 0:
        print("Unable to remove")
        return

    name_to_remove = input("Enter the name to remove ")

    for i, star in enumerate(stars):
        if star.name.lower() == name_to_remove.lower():
            remove_star = stars.pop(i)
            print(f"Successfully deleted {remove_star.name}")
            return stars

    print("Star not found.")
    input()
    return stars

def sorting_star(stars):
    print("Choose the sort field")
    print("0. Name")
    print("1. Constellation")
    print("2. Distance")
    print("3. Weight")

    cmd = input()

    if cmd < "0" or cmd > "3":
        print("Invalid choice")
        input()
        return stars

    cmd = int(cmd)
    if 0 <= cmd <= 3:
        stars.sort(key=lambda x: [
            x.name,
            x.constellation,
            x.distance,
            x.weight
        ][cmd])

    star_print(stars)
    input()
    return stars

def filter_star(stars):
    try:
        val = float(input("Enter max weight: "))
        filtered = [star for star in stars if star.weight <= val]
        star_print(filtered)
    except ValueError:
        print("Must be a number")

    input()
    return

def distance_in_parsecs(stars):
    if len(stars) == 0:
        print("The catalog is empty")
        return
    
    print(f"| {'Name':<15} | {'Constellation':<18} | {'Distance (pc)':<15} | {'Mass':<10} |")

    for star in stars:
        distance_pc = star.distance / 3.26156
        print(f"| {star.name:<15} | {star.constellation:<18} | "
              f"{distance_pc:<15.2f} | {star.weight:<10.2f} |")

    input()
    return

def main():
    stars = [
        Star("Sirius", "Canis Major", 8.6, 2.02),
        Star("Vega", "Lyra", 25.0, 2.14),
        Star("Polaris", "Ursa Minor", 433.0, 5.4),
        Star("Betelgeuse", "Orion", 642.5, 16.5),
        Star("Sun", "—", 0, 1.0)
    ]

    while True:
        print("1. Show all stars")
        print("2. Exit")
        print("3. Add star")
        print("4. Remove star")
        print("5. Sort stars")
        print("6. Filter stars")
        print("7. Distance in parsecs")

        cmd = input("Choose: ")

        if cmd == "1":
            star_print(stars)
        elif cmd == "2":
            break
        elif cmd == "3":
            add_star(stars)
        elif cmd == "4":
            remove_star(stars)
        elif cmd == "5":
            sorting_star(stars)
        elif cmd == "6":
            filter_star(stars)
        elif cmd == "7":
            distance_in_parsecs(stars)
        else:
            print("Unknown option")

if __name__ == "__main__":
    main()