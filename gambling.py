import random

print("Hai bro, You're gonna explore a Gambling game")

ready = input("Are you ready to explore bro? ")
if ready.lower() != "yes":
    print("oops bro! Come when you are ready to play!")
    quit()
print(" ")
print("\033[31mNB: This game involves financial risk, so play at your own risks\033[0m")
print(" ")
print("The Rules are simple")
print("You need to Guess 1 number from 1 to 10")
print("You need to first bid initially some amont")
print("If your guess is equal to computers guess in first attempt you will get double your amount")
print("If your guess is equal to computers guess in second attempt you will get your amount + half of it")
print("If your guess is equal to computers guess in third attempt you will get your amount + quater of it")
print("If your guess is equal to computers guess in fourth attempt you will get your amount")
print("If your guess is equal to computers guess in fifth attempt you will get half your amount")
print("If your guess is equal to computers guess in sixth attempt you will get quater your amount")
print("If you didn't guess in six attempt your whole money will be lost")

while True:
    amount = input("Enter the amount you need to bid: ")
    if amount.isdigit():
        amount = int(amount)
        break;
    else:
        continue


count =1
comp_guess = random.randint(1,10)

while True:
    print("attempt: ",count)
    guess = input(f"Make your {count} guess bro!")
    if guess.isdigit():
        guess = int(guess)
    else:
        print("Please Enter a Integer")
        continue

    if guess == comp_guess:
        print("Yeah you got it bro!")
        break;
    else:
        print("Your guess is wrong")
        count+=1
    
    if count == 7:
        print("You Reached The maximum Guess!")
        print("Your whole money is lost!")
        print(f"Now the net total amount of {amount} belong to company")
        print(f"The Number Guessed by computer was {comp_guess}")
        quit()


if(count==1):
    print("Yah bro! You got it in first attempt.")
    print("You Won the Jackpot!")
    print(f"You got a total price money of {amount*2}")
    print("send the screen shot of your victory to xx62xxxxxx to get your price money")
    print("Congrats Dude!,see you later")
elif(count == 2):
    print("Yah bro! You got it in second attempt.")
    print("You Won the mini jackpot!")
    print(f"You got a total price money of {int(amount*1.5)}")
    print("send the screen shot of your victory to xx62xxxxxx to get your price money")
    print("Congrats Dude!,see you later")
elif(count == 3):
    print("Yah bro! You got it in third attempt.")
    print("You Won bro!")
    print(f"You got a total price money of {amount*1.25}")
    print("send the screen shot of your victory to xx62xxxxxx to get your price money")
    print("Congrats Dude!,see you later")
elif(count == 4):
    print("Yah bro! You got it in fourth attempt.")
    print("You Won your money back bro!")
    print(f"You got a total price money of {amount}")
    print("send the screen shot of your victory to xx62xxxxxx to get your price money")
    print("Congrats Dude!,see you later")
elif(count == 5):
    print("Yah bro! You got it in fifth attempt.")
    print("You Won half of your money back bro!")
    print(f"You got a total price money of {amount*0.5}")
    print("send the screen shot of your victory to xx62xxxxxx to get your price money")
    print("Congrats Dude!,see you later")
elif(count == 6):
    print("Yah bro! You got it in sixth and last attempt.")
    print("You Won your quater of your money back bro!")
    print(f"You got a total price money of {amount*0.25}")
    print("send the screen shot of your victory to xx62xxxxxx to get your price money")
    print("Congrats Dude!,see you later")