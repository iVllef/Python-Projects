from functools import reduce


next_account_id = 1001


def create_account(owner, initial_balance):

    if not isinstance(owner, str):
        return 'Owner must be a string'

    elif not owner.strip():
        return 'Owner cannot be empty'

    if type(initial_balance) is not int:
        return 'Initial balance must be an integer'

    elif initial_balance < 0:
        return 'Invalid initial balance'

    global next_account_id

    account_id = next_account_id
    next_account_id += 1

    balance = initial_balance
    transactions = []
    is_active = True
    transaction_limit = 10000000
    is_deleted = False

    def validate_transaction(amount):

        if is_deleted:
            return 'Account is deleted'

        elif not is_active:
            return 'Account is inactive'

        elif type(amount) is not int:
            return 'Amount must be an integer'

        elif amount <= 0:
            return 'Invalid amount'

        elif amount > transaction_limit:
            return 'Transaction limit exceeded'

    def deposit(amount):

        nonlocal balance

        error = validate_transaction(amount)

        if error is None:
            balance += amount
            transactions.append(('deposit', amount))
            return balance

        else:
            transactions.append(('deposit_failed', amount, error))
            return error

    def withdraw(amount):

        nonlocal balance

        error = validate_transaction(amount)

        if error is None:

            if amount > balance:
                transactions.append(
                    ('withdraw_failed', amount, 'Insufficient balance')
                )
                return 'Insufficient balance'

            else:
                balance -= amount
                transactions.append(('withdraw', amount))
                return balance

        else:
            transactions.append(('withdraw_failed', amount, error))
            return error

    def get_balance():
        return balance

    def get_transactions():
        return transactions.copy()

    def close_account():

        nonlocal is_active

        if not is_deleted:

            if is_active:
                is_active = False
                return 'Account closed successfully'

            else:
                return 'Account is already closed'

        else:
            return 'Account is deleted'

    def change_limit(new_limit):

        nonlocal transaction_limit

        if is_deleted:
            return 'Account is deleted'

        elif not is_active:
            return 'Account is closed'

        elif type(new_limit) is not int:
            return 'Limit must be an integer'

        elif new_limit <= 0:
            return 'Invalid limit'

        transaction_limit = new_limit
        return 'Limit changed successfully'

    def get_status():

        if is_deleted:
            return ('Account is deleted', False)

        elif is_active:
            return ('Account is active', is_active)

        else:
            return ('Account is closed', is_active)

    def get_limit():
        return transaction_limit

    def receive_transfer(amount):

        nonlocal balance

        error = validate_transaction(amount)

        if error is None:
            balance += amount
            transactions.append(('transfer_in', amount))
            return balance

        else:
            transactions.append(('transfer_failed', amount, error))
            return error

    def transfer(target_account, amount):

        nonlocal balance

        if is_deleted:
            transactions.append(
                ('transfer_failed', amount, 'Account is deleted')
            )
            return 'Account is deleted'

        elif not is_active:
            transactions.append(
                ('transfer_failed', amount, 'Account is inactive')
            )
            return 'Account is inactive'

        error = validate_transaction(amount)

        if error is None:

            if not isinstance(target_account, dict) or 'account_id' not in target_account:
                transactions.append(
                    ('transfer_failed', amount, 'Invalid target account')
                )
                return 'Invalid target account'

            elif 'get_limit' not in target_account or not callable(target_account['get_limit']):
                transactions.append(
                    ('transfer_failed', amount, 'Invalid transaction limit')
                )
                return 'Invalid transaction limit'

            elif 'receive_transfer' not in target_account or not callable(target_account['receive_transfer']):
                transactions.append(
                    ('transfer_failed', amount, 'Invalid target account')
                )
                return 'Invalid target account'

            elif target_account['account_id'] == account_id:
                transactions.append(
                    ('transfer_failed', amount, 'Cannot transfer to the same account')
                )
                return 'Cannot transfer to the same account'

            elif amount > balance:
                transactions.append(
                    ('transfer_failed', amount, 'Insufficient balance')
                )
                return 'Insufficient balance'

            else:

                try:

                    result = target_account['receive_transfer'](amount)

                except Exception:
                    transactions.append(
                        ('transfer_failed', amount, 'Transfer failed due to an unexpected error')
                    )
                    return 'Transfer failed due to an unexpected error'

                if type(result) is int:
                    balance -= amount
                    transactions.append(('transfer_out', amount))
                    return 'Transfer successful'

                else:
                    transactions.append(('transfer_failed', amount, result))
                    return result

        else:
            transactions.append(('transfer_failed', amount, error))
            return error

    def get_account_info():

        return {
            'owner': owner,
            'account_id': account_id,
            'balance': get_balance(),
            'is_deleted': is_deleted,
            'is_active': is_active,
            'transaction_limit': transaction_limit,
            'transaction_count': len(transactions)
        }

    def mark_as_deleted():

        nonlocal is_deleted, is_active

        is_deleted = True
        is_active = False
        return is_deleted

    return {
        'deposit': deposit,
        'withdraw': withdraw,
        'get_balance': get_balance,
        'get_transactions': get_transactions,
        'close_account': close_account,
        'change_limit': change_limit,
        'get_status': get_status,
        'get_limit': get_limit,
        'owner': owner,
        'receive_transfer': receive_transfer,
        'transfer': transfer,
        'account_id': account_id,
        'get_account_info': get_account_info,
        'mark_as_deleted': mark_as_deleted
    }


def create_bank():

    accounts = {}

    def register_account(owner, initial_balance):

        account = create_account(owner, initial_balance)

        if isinstance(account, dict):
            account_id = account['account_id']
            accounts[account_id] = account
            return account

        else:
            return account

    def get_account(account_id):
        return accounts.get(account_id)

    def delete_account(account_id):

        valid = accounts.get(account_id)

        if valid:
            valid['mark_as_deleted']()
            accounts.pop(account_id)
            return 'Account is deleted'

        else:
            return 'Account is not found'

    def list_accounts():
        return accounts.copy()

    def get_bank_summary():

        account_count = len(accounts)
        total_balance = 0
        total_transactions = 0

        for account in accounts.values():
            total_balance += account['get_balance']()
            total_transactions += len(account['get_transactions']())

        return {
            'account_count': account_count,
            'total_balance': total_balance,
            'total_transactions': total_transactions
        }

    def get_accounts_by_owner(owner):

        found_accounts = []

        for account in accounts.values():

            if account['owner'] == owner:
                found_accounts.append(account)

        return found_accounts

    return {
        'register_account': register_account,
        'get_account': get_account,
        'delete_account': delete_account,
        'list_accounts': list_accounts,
        'get_bank_summary': get_bank_summary,
        'get_accounts_by_owner': get_accounts_by_owner
    }


def filter_transactions(transactions, condition):
    return list(filter(condition, transactions))


def get_failed_transfers(transactions):

    return filter_transactions(
        transactions,
        lambda transaction: True if transaction[0] == 'transfer_failed' else False
    )


def get_failed_transfers_by_reason(transactions, error):

    return filter_transactions(
        transactions,
        lambda transaction: True if transaction[0] == 'transfer_failed' and transaction[2] == error else False
    )


def count_failed_transfers_by_reason(filtered_transactions):

    def count(total, transaction):
        total += 1
        return total

    return reduce(count, filtered_transactions, 0)


def get_failed_transfer_report(transactions):

    def update_report(report, transaction):

        if transaction[0] == 'transfer_failed':

            reason = transaction[2]

            if reason in report:
                report[reason] += 1

            else:
                report[reason] = 1

        return report

    return reduce(update_report, transactions, {})


def calculate_total(transactions, operation):
    return reduce(operation, transactions, 0)


def operation(total, transaction):
    total += transaction[1]
    return total


def sum_deposits(total, transaction):

    if transaction[0] == 'deposit':
        total += transaction[1]
        return total

    return total


def sum_withdraws(total, transaction):

    if transaction[0] == 'withdraw':
        total += transaction[1]
        return total

    return total


def sum_transfer_in(total, transaction):

    if transaction[0] == 'transfer_in':
        total += transaction[1]
        return total

    return total


def sum_transfer_out(total, transaction):

    if transaction[0] == 'transfer_out':
        total += transaction[1]
        return total

    return total


def sum_transfer_failed(total, transaction):

    if transaction[0] == 'transfer_failed':
        total += transaction[1]
        return total

    return total


def get_transaction_summary(transactions):

    total = {
        'deposit_count': 0,
        'withdraw_count': 0,
        'transfer_in_count': 0,
        'transfer_out_count': 0,
        'transfer_failed_count': 0
    }

    def count_transactions(total, transaction):

        if transaction[0] == 'deposit':
            total['deposit_count'] += 1

        elif transaction[0] == 'withdraw':
            total['withdraw_count'] += 1

        elif transaction[0] == 'transfer_in':
            total['transfer_in_count'] += 1

        elif transaction[0] == 'transfer_out':
            total['transfer_out_count'] += 1

        elif transaction[0] == 'transfer_failed':
            total['transfer_failed_count'] += 1

        return total

    deposit_total = reduce(sum_deposits, transactions, 0)
    total['deposit_total'] = deposit_total

    withdraw_total = reduce(sum_withdraws, transactions, 0)
    total['withdraw_total'] = withdraw_total

    transfer_in_total = reduce(sum_transfer_in, transactions, 0)
    total['transfer_in_total'] = transfer_in_total

    transfer_out_total = reduce(sum_transfer_out, transactions, 0)
    total['transfer_out_total'] = transfer_out_total

    transfer_failed_total = reduce(sum_transfer_failed, transactions, 0)
    total['transfer_failed_total'] = transfer_failed_total

    return reduce(count_transactions, transactions, total)


def display_account_info(account_info):

    if account_info['is_deleted']:
        status = 'Deleted'

    elif account_info['is_active']:
        status = 'Active'

    else:
        status = 'Closed'

    return (
        f"\n========== ACCOUNT INFO ==========\n"
        f"Owner: {account_info['owner']}\n"
        f"Account ID: {account_info['account_id']}\n"
        f"Balance: {account_info['balance']}\n"
        f"Status: {status}\n"
        f"Transaction Limit: {account_info['transaction_limit']}\n"
        f"Transaction Count: {account_info['transaction_count']}\n"
        f"==================================\n"
    )


def display_bank_summary(bank_summary):

    return (
        f"\n========== BANK SUMMARY ==========\n"
        f"Account Count: {bank_summary['account_count']}\n"
        f"Total Balance: {bank_summary['total_balance']}\n"
        f"Total Transactions: {bank_summary['total_transactions']}\n"
        f"==================================\n"
    )



def get_integer_input(message):

    while True:

        try:
            return int(input(message))

        except ValueError:
            print('Enter a valid integer')


def get_confirmation(message):

    while True:

        result = input(message).strip().lower()

        if result == 'y':
            return True

        elif result == 'n':
            return False

        else:
            print('Enter y or n')


def show_accounts(accounts):

    if not accounts:
        print('No accounts found!')
        return

    print('\n========== ACCOUNTS ==========')

    for account in accounts.values():
        print(
            f"ID: {account['account_id']} | "
            f"Owner: {account['owner']} | "
            f"Balance: {account['get_balance']()}"
        )

    print('=' * 30)


def show_transactions(transactions):

    if not transactions:
        print('No transactions found!')
        return

    print('\n========== TRANSACTIONS ==========')

    for transaction in transactions:
        print(transaction)

    print('=' * 35)


def show_transaction_summary(transactions):

    if not transactions:
        print('No transactions found!')
        return

    summary = get_transaction_summary(transactions)

    print('\n========== TRANSACTION SUMMARY ==========')

    for key, value in summary.items():
        print(f'{key.replace("_", " ").title()}: {value}')

    print('=' * 42)


def show_failed_transfer_report(transactions):

    failed_transfers = get_failed_transfers(transactions)

    if not failed_transfers:
        print('No failed transfers found!')
        return

    report = get_failed_transfer_report(transactions)

    print('\n========== FAILED TRANSFER REPORT ==========')

    for reason, count in report.items():
        print(f'{reason}: {count}')

    print(
        f"\nTotal Failed Transfers: "
        f"{count_failed_transfers_by_reason(failed_transfers)}"
    )

    print('=' * 45)


def account_menu(bank, account):

    while True:

        print('\n' + '=' * 35)
        print('          ACCOUNT MENU')
        print('=' * 35)

        print('1. Deposit')
        print('2. Withdraw')
        print('3. Transfer')
        print('4. View Balance')
        print('5. View Transactions')
        print('6. Transaction Summary')
        print('7. Failed Transfer Report')
        print('8. Change Transaction Limit')
        print('9. Close Account')
        print('10. Account Information')
        print('0. Back to Main Menu')

        print('=' * 35)

        choice = input('Choose an option: ').strip()

        if choice == '1':

            amount = get_integer_input('Enter deposit amount: ')
            print(account['deposit'](amount))
            input('\nPress Enter to continue...')

        elif choice == '2':

            amount = get_integer_input('Enter withdrawal amount: ')
            print(account['withdraw'](amount))
            input('\nPress Enter to continue...')

        elif choice == '3':

            target_id = get_integer_input('Enter target account ID: ')
            target_account = bank['get_account'](target_id)

            if target_account is None:
                print('Target account not found!')

            else:
                amount = get_integer_input('Enter transfer amount: ')
                print(account['transfer'](target_account, amount))
            input('\nPress Enter to continue...')

        elif choice == '4':

            print(f"Current Balance: {account['get_balance']()}")
            input('\nPress Enter to continue...')

        elif choice == '5':

            transactions = account['get_transactions']()
            show_transactions(transactions)
            input('\nPress Enter to continue...')

        elif choice == '6':

            transactions = account['get_transactions']()
            show_transaction_summary(transactions)
            input('\nPress Enter to continue...')

        elif choice == '7':

            transactions = account['get_transactions']()
            show_failed_transfer_report(transactions)
            input('\nPress Enter to continue...')

        elif choice == '8':

            new_limit = get_integer_input('Enter new transaction limit: ')
            print(account['change_limit'](new_limit))
            input('\nPress Enter to continue...')

        elif choice == '9':

            confirm = get_confirmation(
                'Are you sure you want to close this account? (y/n): '
            )

            if confirm:
                print(account['close_account']())
            input('\nPress Enter to continue...')

        elif choice == '10':

            account_info = account['get_account_info']()
            print(display_account_info(account_info))
            input('\nPress Enter to continue...')

        elif choice == '0':
            break

        else:
            print('Invalid option')


def main():

    bank = create_bank()

    while True:

        print('\n' + '=' * 35)
        print('       BANK MANAGEMENT SYSTEM\n')

        print('1. Create Account')
        print('2. Access Account')
        print('3. List Accounts')
        print('4. Search Accounts by Owner')
        print('5. Bank Summary')
        print('6. Delete Account')
        print('0. Exit')

        print('=' * 35)

        choice = input('Choose an option (0-6): ').strip()

        if choice == '1':

            owner = input('Enter account owner name: ')
            initial_balance = get_integer_input('Enter initial balance: ')

            account = bank['register_account'](owner, initial_balance)

            if isinstance(account, dict):
                print('Account created successfully!')
                print(f"Account ID: {account['account_id']}")

            else:
                print(account)
            input('\nPress Enter to continue...')

        elif choice == '2':

            account_id = get_integer_input('Enter account ID: ')
            account = bank['get_account'](account_id)

            if account is None:
                print('Account not found!')

            else:
                account_menu(bank, account)
            input('\nPress Enter to continue...')

        elif choice == '3':

            accounts = bank['list_accounts']()
            show_accounts(accounts)
            input('\nPress Enter to continue...')

        elif choice == '4':

            owner = input('Enter owner name: ').strip()
            accounts = bank['get_accounts_by_owner'](owner)
            if not accounts:
                print('No accounts found for this owner!')

            else:
                for account in accounts:
                    account_info = account['get_account_info']()
                    print(display_account_info(account_info))
                    input('\nPress Enter to continue...')

        elif choice == '5':

            bank_summary = bank['get_bank_summary']()
            print(display_bank_summary(bank_summary))
            input('\nPress Enter to continue...')

        elif choice == '6':

            account_id = get_integer_input('Enter account ID: ')
            account = bank['get_account'](account_id)

            if account is None:
                print('Account not found!')

            else:
                confirm = get_confirmation(
                    'Are you sure you want to delete this account? (y/n): '
                )

                if confirm:
                    print(bank['delete_account'](account_id))
            input('\nPress Enter to continue...')
            
        elif choice == '0':

            print('Thank you for using Bank Management System!')
            break

        else:
            print('Invalid option')


if __name__ == '__main__':
    main()
