print("Odd or Even Helper")

number = input("Does the last digit of the number end in 0, 2, 4, 6, or 8? (yes/no):  ").lower()
if number == "no":
    print("The number you have is odd as it ends in 1,3,5,7, or 9")
elif number == "yes":
    print("The number you have is even as it ends in 0, 2, 4, 6, or 8")