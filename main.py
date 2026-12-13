
while True:
    movie = input("Available movies:\n1. AAA\n2. BBB\n3. CCC\n")
    if movie == "1":
        print("AAA")
    elif movie == "2":
        print("BBB")
    elif movie == "3":
        print("CCC")
    else:
        print("Invalid movie choice")
        continue
    persons = int(input("Enter number of persons:"))
    total = 0
    for i in range(persons):
        Age = int(input("Enter Age:"))
        if Age < 13:
            print("Kid's Ticket - Rs.100")
            total += 100
        elif Age >= 13 and Age <= 17:
            print("Teen's Ticket - Rs.150")
            total += 150
        else:
            print("Adult's Ticket - Rs.200")
            total += 200
    print("-----MOVIE TICKET------")
    print("MOVIE:",movie)
    print("TOTAL PERSONS:",persons)
    print("Total amt:", total)
    print("-----------------------")
    choice = input("Continue booking? (yes/no): ")
    if choice.lower() == "no":
        break
print("Thank you!")
