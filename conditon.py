from data import computer

def conditioning(select,computer):
    if select=="stone" or select== "paper" or select== "sessiors":
      if select == computer:
         print("OOPS !! try again ")

      elif select == "stone" and computer =="paper":
         print("YOU LOSE !!!")

      elif select =="stone" and computer =="sessiors":
         print("Hurray ! You won the game ")

      elif select == "paper" and computer=="sessiors":
         print("YOU LOSE !!")

      elif select == "paper" and computer == "stone":
         print("You LOSE !!")

      elif select == "sessiors" and computer == "paper":
         print("Hurray ! You won the game ")    

      elif select == "sessiors" and computer== "stone":
        print("YOU LOSE !!!")

    else:
     print("invalid format")

     