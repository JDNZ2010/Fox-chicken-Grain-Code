# Fox, Chicken and Grain Puzzle

fox = 0
chicken = 0
grain = 0
farmer = 0

game_over = False


def check():
    def output(farmer,chicken,grain,fox):
        if choice == "farmer" and farmer == 0:
            farmer == 1
            print(farmer)
        elif "chicken" and farmer == 0:
             chicken == 1
            print(chicken)
        elif "fox" and farmer == 0:
             fox == 1
            print (fox)
        else:
            "grain" == 0
            "grain" == 1
            print(grain)

        if chicken == 1 and fox == 1:
            print("fox ate the chicken")
            if chicken == 1 and grain == 1:
                print("chicken ate the grain")

                if fox == 1 and chicken == 1 and grain == 1:
                    output("you have solved the puzzle")

print("The fox chicken and Grain are trying to cross the river")
print("Which item will you take in the rowboat")
choice = input("fox, chicken and grain: ")
print("You have chocien",choice)
int = "chicken"
int = "fox"
int = "grain"
int = "farmer"
