import time


questions = [
    {
        'question': 'Which function is used to calculate the length of a list in Python?',
        'options': ['A) count()', 'B) len()', 'C) size()', 'D) length()'],
        'answer': 'B',
        'score': 10
    },
    {
        'question': 'Which keyword is used to define a function in Python?',
        'options': ['A) function', 'B) def', 'C) func', 'D) define'],
        'answer': 'B',
        'score': 10
    },
    {
        'question': 'Which data type is used to store multiple items in an ordered collection?',
        'options': ['A) int', 'B) bool', 'C) list', 'D) float'],
        'answer': 'C',
        'score': 10
    },
    {
        'question': 'What is the output of len("Python")?',
        'options': ['A) 5', 'B) 6', 'C) 7', 'D) 8'],
        'answer': 'B',
        'score': 10
    },
    {
        'question': 'Which symbol is used for comments in Python?',
        'options': ['A) //', 'B) /*', 'C) #', 'D) --'],
        'answer': 'C',
        'score': 10
    },
    {
        'question': 'Which method adds an item to the end of a list?',
        'options': ['A) add()', 'B) insert()', 'C) append()', 'D) extend()'],
        'answer': 'C',
        'score': 10
    },
    {
        'question': 'What is the result of 10 // 3?',
        'options': ['A) 3.33', 'B) 3', 'C) 1', 'D) 4'],
        'answer': 'B',
        'score': 10
    },
    {
        'question': 'Which keyword is used to handle exceptions in Python?',
        'options': ['A) catch', 'B) error', 'C) try', 'D) excepts'],
        'answer': 'C',
        'score': 10
    },
    {
        'question': 'Which data type stores key-value pairs?',
        'options': ['A) tuple', 'B) set', 'C) list', 'D) dictionary'],
        'answer': 'D',
        'score': 10
    },
    {
        'question': 'What does the break statement do in a loop?',
        'options': ['A) Skips the current iteration', 'B) Stops the loop', 'C) Restarts the loop', 'D) Pauses the loop'],
        'answer': 'B',
        'score': 10
    }
]


def get_name():
    while True:
        name = input('Enter Your Name: ').strip()

        if name:
            return name

        print('Name cannot be empty')


def run_quiz(name):
    score = 0
    question_number = 0
    correct_answer = 0
    wrong_answer = 0
    without_answer = 0

    max_score = sum(question['score'] for question in questions)

    print(f'\nGood Luck {name}!')

    for question in questions:
        question_number += 1

        print('=' * 35)
        print(f"{question_number}. {question['question']}\n")

        for option in question['options']:
            print(option)

        print('=' * 35)

        while True:
            answer = input('Enter correct answer: ').strip().upper()

            if answer == question['answer']:
                score += question['score']
                correct_answer += 1

                print('\nCorrect Answer!!')
                time.sleep(2)
                break

            elif answer in ['A', 'B', 'C', 'D']:
                wrong_answer += 1

                print(f"\nWrong Answer!! | Correct Answer: {question['answer']}")
                time.sleep(2)
                break

            elif not answer:
                without_answer += 1
                break

            else:
                print('\nInvalid Answer\n')
                time.sleep(2)

        print('=' * 35, '\n')

    percentage = (correct_answer / question_number) * 100

    if 90 <= percentage <= 100:
        last_msg = 'Excellent!'

    elif 70 <= percentage < 90:
        last_msg = 'Good job!'

    elif 50 <= percentage < 70:
        last_msg = 'You passed!'

    else:
        last_msg = 'You failed!'

    print(
        f"""           FINAL RESULT

        Name: {name}
        Final Score: {score}/{max_score}

        Correct Answers: {correct_answer}
        Wrong Answers: {wrong_answer}
        Questions Without Answer: {without_answer}

        Final Result: {percentage:.2f}%
        {last_msg} {name}
        """
    )


def main():
    print('=' * 35)
    print('             QUIZ\n')

    while True:
        name = get_name()
        run_quiz(name)

        while True:
            start_again = input(
                '\nWould you like to start again? (y/n): '
            ).strip().lower()

            if start_again == 'y':
                print('\nRestarting the quiz...\n')
                print(f"Let's try again, {name}! Good luck!\n")
                break

            elif start_again == 'n':
                print(f'\nThanks for participating, {name}! Goodbye!')
                return

            else:
                print("\nInvalid choice! Please enter 'y' or 'n'.")


if __name__ == '__main__':
    main()
