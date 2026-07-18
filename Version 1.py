# Fox, Chicken and Grain Puzzle
def puzzle_sucess():
    if fox == 1 and chicken == 1 and grain == 1:
            puzzle_success = True

fox = 0
chicken = 0
grain = 0
farmer = 0
puzzle_success = False
fail = False


if farmer == 1 and fox == 0 and chicken == 0 or farmer == 0 and fox == 1 and chicken == 1:
    print("fox ate the chicken")
    return True
elif farmer == 1 and grain == 0 and chicken == 0 and grain == 1 and chicken == 1:
    print("chicken ate the grain")
    return True
    else:
        return False

    
        print("The fox chicken and Grain are trying to cross the river")
    print("Which item will you take in the rowboat")
    choice = input("fox, chicken, grain or none : ")
    print("You have chocien",choice)
    
    if choice == "none" and farmer == 0:
           farmer = 1
    elif choice == "none" and farmer == 1:
            farmer = 0
    if choice == "chicken" and chicken == 0 and farmer == 0:
            chicken = 1
            farmer = 1
    elif choice == "chicken" and chicken == 1 and farmer == 1:
            chicken = 0
            farmer = 0
    if choice == "fox" and fox == 0 and farmer == 0:
           fox = 1
           farmer = 1
    elif choice == "fox" and fox == 1 and farmer == 1:
            fox = 0
            farmer = 0
    if choice == "grain" and grain == 0 and farmer == 0:
           fox = 1
           farmer = 1
    elif choice == "grain" and grain == 1 and farmer == 1:
            grain = 0
            farmer = 0

    else:
            print("Youe are unable to do it")
            
    if fox == 1 and chicken == 1 and grain == 1:
            print("you have solved the puzzle")

    print("--------------")
    print("This side of the river")
    
    if farmer == 0:
        print("farmer")
            
    if fox ==0:
        print("fox")
            
    if chicken ==0:
        print("chicken")
                  
    if grain ==0: 
        print("grain")
                  
        print("--------------")

        
    print("__________________")
    print("The other side of the river")
    
    if farmer == 1:
        print("farmer")
        
    if fox ==1:
        print("fox")
        
    if chicken ==1:
         print("chicken")
                  
    if grain ==1:
         print("grain")
                  
    print("--------------")
    

    fail = check()
    
    if farmer == 1:
        print("farmer")
    if fox ==1:
        print("fox")
    if chicken ==1:
        print("chicken")
    if grain ==1:
        print("grain")
        print("--------------")

        

if puzzle_sucess == True:
    print("You completed the puzzle, congratulation")
if  fail == True:
    print("You Lost")
