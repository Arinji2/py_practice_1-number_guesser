#Random Number Guesser
import random
def main():
    randomNumber = abs(random.randint(1, 100))
    print(randomNumber)

    userAnswer = 0;

    while True:
        try:
            userAnswer = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if userAnswer > randomNumber: 
            print("Your answer is high, go lower :D")
        elif userAnswer < randomNumber: 
            print("Your Answer is low, go higher :)")
        else:
            print("Answer Matched <3. Good shit")
            break

if __name__ == "__main__":
    main()


