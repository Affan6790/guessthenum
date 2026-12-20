guess=int(input("Guess the number that I have selected (you have three chances) : "))
secret=53

if guess<10 or guess >100:
    print("Ice Cold")
elif guess <30 or guess > 70:
    print("Cold")
elif guess <50 or guess >60:
    print("Warm")
    
elif guess <55 or guess >50:
    print("hot")

for i in range(3):
    guess=int(input("Guess the number that I have selected (you have three chances) : "))
    if not guess==secret:
        print("💓💓💓")
    elif guess==secret:
        print("💓💓")
    else:
        print("You guessed it right! The secret number is 53.")

   


