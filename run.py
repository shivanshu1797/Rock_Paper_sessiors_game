from conditon import conditioning
from data import computer
print("WELCOME TO THE GAME ")


while True:
  select = input("Enter Rock , Paper or Sessiors : ").strip().lower()
  print(f"\nYou choose {select} and computer choose {computer}\n")

  conditioning(select,computer)     

