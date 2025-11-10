size=input("What size of pizza you want(S/M/L)?")
bill=0
if size=='S'or size=='s':
    bill+=100
    print("Small Pizza price is Ksh 100.")
elif size=='M'or size=='m':
    bill+=200
    print("Medium Pizza price is Ksh 200.")
else:
    bill+=300
    print("Large Pizza price is Ksh 300.")
add_pepperoni=input("Do you want pepperoni(Y/N)?")
if add_pepperoni=='Y' or add_pepperoni=='y':
  if size=='S' or size=='s':
      bill+=30
  else:
      bill+=50
extra_cheese=input("Do you want extra_cheese(Y/N)?")    
if extra_cheese=='Y' or extra_cheese=='y':
    bill+=20
print(f"Your final bill is{bill}")







