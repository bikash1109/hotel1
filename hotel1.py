
indian = ["Biryani","Butter chiken"]
chinese = ("Fried Rice","Chow mein")
drink = ["water","pepsi","sprit"]


bill = 0

print("Well Come to Hotel Bhadranee")
print("=========================")
print("----MENU----")
print("1.Biryani - rs.120")
print("2.Butter Chiken - rs.150")
print("3.Fried Rice - rs.130")
print("4.Chow mein - rs.75")
print("5.Water - rs.20")
print("6.Pepsi - rs.45")
print("7.Sprit - rs.50")
print("0.for Exit.....")


while True:
        choice = int(input("Enter your choice:"))
        if choice == 1:
                print("You Ordered :",indian[0])
                bill += 120
        elif choice == 2:
                print("You Ordered :",indian[1])
                bill += 150
        elif choice == 3:
                print("You Ordered :",chinese[0])
                bill += 130
        elif choice == 4:
                print("You Ordered :",chinese[1])
                bill += 75
        elif choice == 5:
                print("You Ordered :",drink[0])
                bill += 20
        elif choice == 6:
                print("You Ordered :",drink[1])
                bill += 45
        elif choice == 7:
                print("You Ordered:",drink[2])
                bill += 50
        elif choice == 0:
                break
        else :
                print("Invalid choice")

print("Now your Total bill = rs.",bill)
print("Vist again")

~            