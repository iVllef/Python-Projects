import time


expenses = []
expense_id = 1


def add_expense(title, amount, category):
    global expense_id

    if isinstance(title, str):
        title = title.strip()

        if not title:
            print('Invalid expense title!')
            return
    else:
        print('Invalid expense title!')
        return

    if (
        not isinstance(amount, (int, float))
        or isinstance(amount, bool)
        or amount <= 0
    ):
        print('Invalid expense amount!')
        return

    if isinstance(category, str):
        category = category.strip()

        if not category:
            print('Invalid expense category!\n')
            return
    else:
        print('Invalid expense category!\n')
        return

    expenses.append({
        'id': expense_id,
        'title': title,
        'amount': amount,
        'category': category
    })

    expense_id += 1
    print('Expense added successfully!\n')


def view_expenses():
    if not expenses:
        print('No expenses found!\n')
        return

    for expense in expenses:
        print(
            f"ID: {expense['id']} | "
            f"Title: {expense['title']} | "
            f"Amount: {expense['amount']} | "
            f"Category: {expense['category']}"
        )


def delete_expense(expense_id):
    found = False

    if (
        not isinstance(expense_id, int)
        or isinstance(expense_id, bool)
        or expense_id <= 0
    ):
        print('\nInvalid expense ID!\n')
        return

    for expense in expenses:
        if expense_id == expense['id']:
            found = True

            while True:
                answer = input(
                    '\nAre you sure you want to delete this expense? (y/n): '
                )
                answer = answer.strip().lower()

                if answer == 'y':
                    expenses.remove(expense)
                    print('\nExpense deleted successfully!\n')
                    break

                elif answer == 'n':
                    print('\nExpense deletion cancelled!\n')
                    break

                else:
                    print('\nInvalid choice! Please enter y or n\n')

            return

    if not found:
        print('\nExpense not found!\n')


def total_expenses():
    total = 0

    if not expenses:
        print('No expenses found!\n')
        return

    for expense in expenses:
        total += expense['amount']

    print(f"Total expenses: {total}")


def category_summary():
    categories = []

    if not expenses:
        print('No expenses found!\n')
        return

    for expense in expenses:
        if expense['category'] not in [
            category['category'] for category in categories
        ]:
            total = expense['amount']

            categories.append({
                'category': expense['category'],
                'total': total
            })

        else:
            for category in categories:
                if expense['category'] == category['category']:
                    category['total'] += expense['amount']

    for category in categories:
        print(f"{category['category']} : {category['total']}")


def main():
    while True:
        print('=' * 35)
        print('          EXPENSE TRACKER\n')
        print('1. Add Expense')
        print('2. View Expenses')
        print('3. Delete Expense')
        print('4. Total Expenses')
        print('5. Category Summary')
        print('6. Exit')
        print('=' * 35)

        answer = input('Choose an option (1-6): ').strip()

        if answer == '1':
            title = input('Enter expense title: ')

            try:
                amount = float(input('Enter expense amount: '))

            except ValueError:
                print('Invalid expense amount!\n')
                time.sleep(2)
                continue

            category = input('Enter expense category: ')

            add_expense(title, amount, category)
            time.sleep(3)

        elif answer == '2':
            view_expenses()
            time.sleep(3)

        elif answer == '3':
            try:
                expense_id = int(input('Enter expense ID to delete: '))

            except ValueError:
                print('Invalid expense ID!\n')
                time.sleep(2)
                continue

            delete_expense(expense_id)
            time.sleep(3)

        elif answer == '4':
            total_expenses()
            time.sleep(3)

        elif answer == '5':
            category_summary()
            time.sleep(3)

        elif answer == '6':
            print('Thank you for using Expense Tracker. Goodbye!\n')
            break

        else:
            print('Invalid choice! Please enter a number between 1 and 6\n')
            time.sleep(2)


if __name__ == '__main__':
    main()
