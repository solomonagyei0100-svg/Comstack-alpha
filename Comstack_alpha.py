print("======================================")
print("           COMSTACK ALPHA             ")
print("======================================")
input("Press Enter to continue...")

name = input("Enter your name: ").strip()
print(f"\nHello, {name}! Ready to learn something new today?")
print("Let's get started with some general knowledge questions.\n")

# Initialize score to prevent a NameError crash
total_score = 0

# Question 1
print("1. A group of crows is known as:")
print("A. A murder")
print("B. A parliament")
print("C. A wisdom")
print("D. A flock")

while True:
    answer = input("Enter your answer (A, B, C, or D): ").strip().upper()
    if answer in ["A", "B", "C", "D"]:
        break
    else:
        print("Invalid input. Please enter only A, B, C, or D.")

if answer == "A":
    print("Correct!\n")
    total_score += 1
else:
    print("Incorrect. The correct answer is A.\n")

# Question 2
print("2. Who was Theodosia Salome Okoh?")
print("A. A Nigerian politician")
print("B. A British actress")
print("C. A Ghanaian Designer")
print("D. An American musician")

while True:
    answer = input("Enter your answer (A, B, C, or D): ").strip().upper()
    if answer in ["A", "B", "C", "D"]:
        break
    else:
        print("Invalid input. Please enter only A, B, C, or D.")

if answer == "C":
    print("Correct!\n")
    total_score += 1
else:
    print("Incorrect. The correct answer is C.\n")

# Question 3
print("3. Who is the Father of Computer Science?")
print("A. Bill Gates")
print("B. Charles Babbage")
print("C. John von Neumann")
print("D. Alan Turing")

while True:
    answer = input("Enter your answer (A, B, C, or D): ").strip().upper()
    if answer in ["A", "B", "C", "D"]:
        break
    else:
        print("Invalid input. Please enter only A, B, C, or D.")

if answer == "D":
    print("Correct!\n")
    total_score += 1
else:
    print("Incorrect. The correct answer is D.\n")

# Question 4
print("4. Who Co-founded the Non-Profit Organization, 'Because She Can' in 2020?")
print("A. Michelle Obama")
print("B. Malala Yousafzai")
print("C. Emma Watson")
print("D. Otema Yirenkyi")

while True:
    answer = input("Enter your answer (A, B, C, or D): ").strip().upper()
    if answer in ["A", "B", "C", "D"]:
        break
    else:
        print("Invalid input. Please enter only A, B, C, or D.")

if answer == "D":
    print("Correct!\n")
    total_score += 1
else:
    print("Incorrect. The correct answer is D.\n")

# Question 5
print("5. Who is the President of Ashesi University?")
print("A. Dr. Kofi Annan")
print("B. Dr. Ernest Aryeetey")
print("C. Dr. Patrick Awuah")
print("D. Dr. Kwame Nkrumah")

while True:
    answer = input("Enter your answer (A, B, C, or D): ").strip().upper()
    if answer in ["A", "B", "C", "D"]:
        break
    else:
        print("Invalid input. Please enter only A, B, C, or D.")

if answer == "C":
    print("Correct!\n")
    total_score += 1
else:
    print("Incorrect. The correct answer is C.\n")

# Final Score
print("======================================")
if total_score == 5:
    print(f"Score: 100%\nExcellent, {name}! You got all the answers correct.")
elif total_score == 4:
    print(f"Score: 80%\nGreat job, {name}! You got 4 out of 5 correct.")
elif total_score == 3:
    print(f"Score: 60%\nGood effort, {name}! You got 3 out of 5 correct.")
elif total_score == 2:
    print(f"Score: 40%\nKeep trying, {name}! You got 2 out of 5 correct.")
elif total_score == 1:
    print(f"Score: 20%\nYou got 1 out of 5 correct. Better luck next time!")
else:
    print(f"Score: 0%\nYou didn't get any correct answers. Don't give up, try again!")
