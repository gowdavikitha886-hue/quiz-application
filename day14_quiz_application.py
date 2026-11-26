
# Day 14: Quiz Application

questions = [
    {
        "question": "1. Which language is used for Python programming?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
        "answer": "B"
    },
    {
        "question": "2. Which function is used to display output in Python?",
        "options": ["A. input()", "B. print()", "C. display()", "D. show()"],
        "answer": "B"
    },
    {
        "question": "3. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "answer": "C"
    },
    {
        "question": "4. Which data type stores True or False?",
        "options": ["A. String", "B. Integer", "C. List", "D. Boolean"],
        "answer": "D"
    },
    {
        "question": "5. Which loop is used to repeat a block of code?",
        "options": ["A. for", "B. print", "C. input", "D. break"],
        "answer": "A"
    }
]

score = 0

print("===== PYTHON QUIZ APPLICATION =====")
print("Answer the following questions.\n")

for q in questions:

    print(q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        print("Correct answer!\n")
        score += 1

    else:
        print("Wrong answer!")
        print("Correct answer:", q["answer"], "\n")

print("===== QUIZ RESULT =====")
print("Total questions:", len(questions))
print("Correct answers:", score)
print("Wrong answers:", len(questions) - score)
print("Your score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100

print("Percentage:", percentage, "%")

if percentage >= 80:
    print("Excellent performance!")

elif percentage >= 50:
    print("Good job! Keep practicing.")

else:
    print("Keep learning and try again!")
