'''
 
1 IS FOR SNAKE
2 IS FOR WATER
3 IS FOR GUN

'''
 



computer = 1
youstr = input("Enter your choice (S, W, G): ")

youdict = {"S":1, "W":2, "G":3}

you = youdict[youstr]
if(computer == you):
    print("it's a draw")
 
else:
    if(computer == 1 and you ==2):
        print("computer won")

    elif(computer == 1 and you == 3):
        print("you won")


    elif(computer == 2 and you == 3):
        print("computer won")

    elif(computer == 2 and you == 1):
        print("you won")

    elif(computer== 3 and you == 1):
        print("you won")

     
    else:
     print("Something went wrong")


