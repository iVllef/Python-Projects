to_do = []
work_id = 1


def add_task(title):
    global work_id

    if not isinstance(title, str) or not title:
        print('Invalid task title')
        return

    title = title.strip()
    if not title:
        print('Invalid task title')
        return

    to_do.append({
        'id': work_id,
        'title': title,
        'completed': False
    })

    work_id += 1
    print('Task added successfully')


def view_tasks():
    if to_do:
        print('\n' + '=' * 35)
        print('          YOUR TASKS')
        print('=' * 35)

        for task in to_do:
            status = 'Completed' if task['completed'] else 'Pending'
            print(f"ID: {task['id']} | {task['title']} | {status}")

        print('=' * 35)
    else:
        print('No tasks found')


def delete_task(work_id):
    if not isinstance(work_id, int) or isinstance(work_id, bool):
        print('Invalid task ID')
        return

    for task in to_do:
        if task['id'] == work_id:
            answer = input('Are you sure you want to delete this task? (y/n): ')
            answer = answer.lower().strip()

            if answer == 'y':
                to_do.remove(task)
                print('Task deleted successfully')
                return
            elif answer == 'n':
                print('Task deletion cancelled')
                return
            else:
                print('Invalid choice')
                return

    print('Task not found')


def complete_task(work_id):
    if not isinstance(work_id, int) or isinstance(work_id, bool):
        print('Invalid task ID')
        return

    for task in to_do:
        if task['id'] == work_id:
            if task['completed']:
                print('Task already completed')
                return
            else:
                task['completed'] = True
                print('Task completed successfully')
                return

    print('Task not found')


def edit_task(work_id, new_title):
    if not isinstance(work_id, int) or isinstance(work_id, bool):
        print('Invalid task ID')
        return

    if isinstance(new_title, str) and new_title:
        new_title = new_title.strip()

        if new_title:
            for task in to_do:
                if task['id'] == work_id:
                    task['title'] = new_title
                    print('Task updated successfully')
                    return

            print('Task not found')
        else:
            print('Invalid task title')
    else:
        print('Invalid task title')


def get_work_id():
    try:
        work_id = int(input('Enter Task ID: '))

        if work_id <= 0:
            print('Invalid task ID')
            return None

        return work_id

    except ValueError:
        print('Invalid task ID')
        return None


def main():
    while True:
        print('\n' + '=' * 35)
        print('            TO-DO LIST\n')
        print('1. Add Task')
        print('2. View Tasks')
        print('3. Delete Task')
        print('4. Complete Task')
        print('5. Edit Task')
        print('6. Exit')
        print('=' * 35)

        choice = input('Choose an option (1-6): ').strip()

        if choice == '1':
            title = input('Enter task title: ')
            add_task(title)
            input('\nPress Enter to continue...')

        elif choice == '2':
            view_tasks()
            input('\nPress Enter to continue...')

        elif choice == '3':
            work_id = get_work_id()
            if work_id is not None:
                delete_task(work_id)
            input('\nPress Enter to continue...')

        elif choice == '4':
            work_id = get_work_id()
            if work_id is not None:
                complete_task(work_id)
            input('\nPress Enter to continue...')

        elif choice == '5':
            work_id = get_work_id()
            if work_id is not None:
                new_title = input('Enter new title: ')
                edit_task(work_id, new_title)
            input('\nPress Enter to continue...')

        elif choice == '6':
            break

        else:
            print('Invalid choice')


if __name__ == '__main__':
    main()
