mawts_names = ["zihad", "shoudo", "ruhan", "pranto", "mahim", "jisan", "srijon"]
mawts_rolls = ["101", "102", "103", "104", "105", "106", "107"]

name  = input("Enter your name or roll: ").lower()

if name  in mawts_names or name in mawts_rolls:
    print(name , "is a student of mawts")
else:
    print("sorry", name , "is not a student of mawts!")

print("-_+")
