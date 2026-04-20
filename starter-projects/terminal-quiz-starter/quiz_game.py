score = 0

print("Welcome to the terminal quiz game.")
answer = input("What command shows your current directory? ")

if answer.strip() == "pwd":
    print("Correct!")
    score += 1
else:
    print("Not quite. A common answer is: pwd")

print(f"Final score: {score}/1")
