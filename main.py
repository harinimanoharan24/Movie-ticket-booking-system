
while True:
    movie = input("Available movies:\n1. AAA\n2. BBB\n3. CCC\n")
    if movie == "1":
        print("Movie: AAA")
    elif movie == "2":
        print("Movie: BBB")
    elif movie == "3":
        print("Movie: CCC")
    else:
        print("Invalid movie choice")
        continue
    persons = int(input("Enter number of persons:"))
    total = 0
    for i in range(persons):
        Age = int(input("Enter Age:"))
        if Age < 13:
            print("Kid's Ticket - Rs.100")
            price = 100
        elif Age <= 17:
            print("Teen's Ticket - Rs.150")
            price = 150
        else:
            print("Adult's Ticket - Rs.200")
            price = 200
        print("\nChoose your seat:")
        print("1. Silver - Rs.50")
        print("2. Gold - Rs.100")
        print("3. Platinum - Rs.150")
        seat = int(input("Enter seat choice:"))
        if seat == 1:
            print("Silver Seat Selected")
            price += 50
        elif seat == 2:
            print("Gold Seat Selected")
            price += 100
        elif seat == 3:
            print("Platinum Seat Selected")
            price += 150
        else:
            print("Invalid seat! Silver selected.")
            price += 50
        print("Ticket Amount: Rs.", price)
        total += price
    print("\n----- MOVIE TICKET -----")
    print("MOVIE:", movie)
    print("TOTAL PERSONS:", persons)
    print("TOTAL AMOUNT: Rs.", total)
    print("------------------------")
    choice = input("Continue booking? (yes/no):")
    if choice.lower() == "no":
        break
print("Thank you for booking!")

