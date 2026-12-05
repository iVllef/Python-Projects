import time


contacts = []
contact_id = 1


def add_contact(name, phone, email):
    global contact_id

    if isinstance(name, str):
        name = name.strip()

        if not name:
            print('Invalid name!\n')
            return
    else:
        print('Invalid name!\n')
        return

    if isinstance(phone, str):
        phone = phone.strip()

        if not phone:
            print('Invalid phone number!\n')
            return
    else:
        print('Invalid phone number!\n')
        return

    if isinstance(email, str):
        email = email.strip()

        if not email:
            print('Invalid email address!\n')
            return
    else:
        print('Invalid email address!\n')
        return

    for contact in contacts:
        if phone == contact['phone']:
            print('Phone number already exists!\n')
            return

    contacts.append({
        'id': contact_id,
        'name': name,
        'phone': phone,
        'email': email
    })

    contact_id += 1
    print('\nContact added successfully!\n')


def view_contacts():
    if contacts:
        print()

        for contact in contacts:
            print(
                f"ID: {contact['id']} | "
                f"Name: {contact['name']} | "
                f"Phone: {contact['phone']} | "
                f"Email: {contact['email']}"
            )

    else:
        print('\nNo contacts found!\n')


def search_contact(search_term):
    found = False

    if isinstance(search_term, str):
        search_term = search_term.strip().lower()

        if not search_term:
            print('\nInvalid search term!\n')
            return
    else:
        print('\nInvalid search term!\n')
        return

    for contact in contacts:
        if (
            search_term in contact['name'].lower()
            or search_term in contact['phone'].lower()
        ):
            print(
                f"ID: {contact['id']} | "
                f"Name: {contact['name']} | "
                f"Phone: {contact['phone']} | "
                f"Email: {contact['email']}"
            )

            found = True

    if not found:
        print('\nContact not found!\n')
        return

    print()


def edit_contact(contact_id, new_name=None, new_phone=None, new_email=None):
    found = False

    if not isinstance(contact_id, int) or isinstance(contact_id, bool) or contact_id <= 0:
        print('\nInvalid contact ID!\n')
        return

    if new_name is not None:
        if isinstance(new_name, str):
            new_name = new_name.strip()

            if not new_name:
                print('\nInvalid name!\n')
                return
        else:
            print('\nInvalid name!\n')
            return

    if new_phone is not None:
        if isinstance(new_phone, str):
            new_phone = new_phone.strip()

            if not new_phone:
                print('\nInvalid phone number!\n')
                return
        else:
            print('\nInvalid phone number!\n')
            return

    if new_email is not None:
        if isinstance(new_email, str):
            new_email = new_email.strip()

            if not new_email:
                print('\nInvalid email address!\n')
                return
        else:
            print('\nInvalid email address!\n')
            return

    if new_name is None and new_phone is None and new_email is None:
        print('\nNo changes provided!\n')
        return

    for contact in contacts:
        if (
            new_phone == contact['phone']
            and new_phone is not None
            and contact_id != contact['id']
        ):
            print('\nPhone number already exists!\n')
            return

        if contact_id == contact['id']:
            if new_name is not None:
                contact['name'] = new_name

            if new_phone is not None:
                contact['phone'] = new_phone

            if new_email is not None:
                contact['email'] = new_email

            found = True
            print('\nContact updated successfully!\n')
            return

    if not found:
        print('\nContact not found!\n')


def delete_contact(contact_id):
    found = False

    if not isinstance(contact_id, int) or isinstance(contact_id, bool) or contact_id <= 0:
        print('\nInvalid contact ID!\n')
        return

    for contact in contacts:
        if contact_id == contact['id']:
            found = True

            while True:
                answer = input(
                    '\nAre you sure you want to delete this contact? (y/n): '
                )
                answer = answer.strip().lower()

                if answer == 'y':
                    contacts.remove(contact)
                    print('\nContact deleted successfully!\n')
                    break

                elif answer == 'n':
                    print('\nContact deletion cancelled!\n')
                    break

                else:
                    print('\nInvalid choice! Please enter y or n\n')
                    continue

            return

    if not found:
        print('\nContact not found!\n')


def main():
    while True:
        print('=' * 35)
        print('          CONTACT BOOK\n')
        print('1. Add contact')
        print('2. View contacts')
        print('3. Search contact')
        print('4. Edit contact')
        print('5. Delete contact')
        print('6. Exit')
        print('=' * 35)

        answer = input('Enter your choice (1-6): ').strip()

        if answer == '1':
            name = input('Enter contact name: ')
            phone = input('Enter contact phone: ')
            email = input('Enter contact email: ')

            add_contact(name, phone, email)
            time.sleep(3)

        elif answer == '2':
            view_contacts()
            time.sleep(3)

        elif answer == '3':
            search_term = input('Enter name or phone number to search: ')
            search_contact(search_term)
            time.sleep(3)

        elif answer == '4':
            try:
                contact_id = int(input('Enter contact ID to edit: '))

            except ValueError:
                print('\nInvalid contact ID!\n')
                time.sleep(2)
                continue

            new_name = input('Enter new name (press Enter to skip): ')
            new_phone = input('Enter new phone number (press Enter to skip): ')
            new_email = input('Enter new email address (press Enter to skip): ')

            new_name = new_name if new_name else None
            new_phone = new_phone if new_phone else None
            new_email = new_email if new_email else None

            edit_contact(contact_id, new_name, new_phone, new_email)
            time.sleep(3)

        elif answer == '5':
            try:
                contact_id = int(input('Enter contact ID to delete: '))

            except ValueError:
                print('\nInvalid contact ID!\n')
                time.sleep(2)
                continue

            delete_contact(contact_id)
            time.sleep(3)

        elif answer == '6':
            print('\nThank you for using Contact Book. Goodbye!')
            break

        else:
            print('\nInvalid choice! Please enter a number between 1 and 6\n')
            time.sleep(2)


if __name__ == '__main__':
    main()
