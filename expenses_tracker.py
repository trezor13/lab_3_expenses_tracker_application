#!/usr/bin/env python3
import os
from datetime import datetime

BALANCE_FILE = 'balance.txt'
EXPENSE_PREFIX = 'expenses_'



def read_balance():
    if not os.path.exists(BALANCE_FILE):
        with open(BALANCE_FILE, 'w') as f:
            f.write('0.00')
        return 0.0
    try:
        with open(BALANCE_FILE, 'r') as f:
            return float(f.read().strip() or 0)
    except Exception:
        return 0.0


def write_balance(amount):
    with open(BALANCE_FILE, 'w') as f:
        f.write(f"{amount:.2f}")


def get_expense_files():
    return [f for f in os.listdir('.') if f.startswith(EXPENSE_PREFIX) and f.endswith('.txt')]


def parse_expense_line(line):
    parts = line.strip().split('|')
    if len(parts) != 4:
        return None
    try:
        return {
            'id': int(parts[0]),
            'timestamp': parts[1],
            'item': parts[2],
            'amount': float(parts[3]),
        }
    except Exception:
        return None


def total_expenses():
    total = 0.0
    for fname in get_expense_files():
        with open(fname, 'r', encoding='utf-8') as f:
            for line in f:
                e = parse_expense_line(line)
                if e:
                    total += e['amount']
    return total


def display_balance_report():
    current = read_balance()
    total = total_expenses()
    initial = current + total
    print('\n--- Balance Report ---')
    print(f"Initial balance:     {initial:.2f}")
    print(f"Total expenses to date: {total:.2f}")
    print(f"Available balance:   {current:.2f}")
    print('----------------------\n')

    while True:
        choice = input('Do you want to add money to your balance? (y/n): ').strip().lower()
        if choice == 'y':
            amt_s = input('Enter amount to add: ').strip()
            try:
                amt = float(amt_s)
                if amt <= 0:
                    print('Amount must be positive.')
                    continue
                new = current + amt
                write_balance(new)
                print(f'Balance updated. New balance: {new:.2f}\n')
                return
            except ValueError:
                print('Invalid amount. Try again.')
        elif choice == 'n':
            return
        else:
            print('Please enter y or n.')


def add_new_expense():
    current = read_balance()
    print(f"\nAvailable balance: {current:.2f}\n")

    date_str = input('Enter date (YYYY-MM-DD): ').strip()
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
    except Exception:
        print('Invalid date format. Returning to menu.')
        return

    filename = f"{EXPENSE_PREFIX}{date_str}.txt"
    item = input('Enter item name: ').strip()
    if not item:
        print('Item name cannot be empty. Returning to menu.')
        return

    amt_s = input('Enter amount paid: ').strip()
    try:
        amt = float(amt_s)
        if amt <= 0:
            print('Amount must be positive. Returning to menu.')
            return
    except ValueError:
        print('Invalid amount. Returning to menu.')
        return

    print('\nYou entered:')
    print(f' Date: {date_str}')
    print(f' Item: {item}')
    print(f' Amount: {amt:.2f}')
    confirm = input('Save this expense? (y/n): ').strip().lower()
    if confirm != 'y':
        print('Expense not saved. Returning to menu.')
        return

    if amt > current:
        print('\nInsufficient balance! Cannot save expense.\n')
        return

    next_id = 1
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            lines = [l for l in f if l.strip()]
            next_id = len(lines) + 1

    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    line = f"{next_id}|{timestamp}|{item}|{amt:.2f}\n"
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(line)

    new_balance = current - amt
    write_balance(new_balance)
    print(f'Expense saved. Remaining balance: {new_balance:.2f}\n')


def view_expenses():
    while True:
        print('\n-- View Expenses --')
        print('1. Search by item name')
        print('2. Search by amount')
        print('3. Back to main menu')
        choice = input('Choose an option: ').strip()
        if choice == '1':
            keyword = input('Enter item keyword (case-insensitive): ').strip().lower()
            if not keyword:
                print('Empty keyword. Try again.')
                continue
            found = False
            for fname in get_expense_files():
                with open(fname, 'r', encoding='utf-8') as f:
                    for line in f:
                        e = parse_expense_line(line)
                        if e and keyword in e['item'].lower():
                            print(f"{fname}: {e['id']} | {e['timestamp']} | {e['item']} | {e['amount']:.2f}")
                            found = True
            if not found:
                print('No matching expenses found.')
        elif choice == '2':
            amt_s = input('Enter amount to search for (exact match): ').strip()
            try:
                target = float(amt_s)
            except ValueError:
                print('Invalid amount. Try again.')
                continue
            found = False
            for fname in get_expense_files():
                with open(fname, 'r', encoding='utf-8') as f:
                    for line in f:
                        e = parse_expense_line(line)
                        if e and abs(e['amount'] - target) < 0.0001:
                            print(f"{fname}: {e['id']} | {e['timestamp']} | {e['item']} | {e['amount']:.2f}")
                            found = True
            if not found:
                print('No matching expenses found.')
        elif choice == '3':
            return
        else:
            print('Invalid choice. Try again.')


def main_menu():
    print('Welcome to Personal Finance Tracker (simple version)')
    while True:
        print('\nMain Menu:')
        print('1. Check Remaining Balance')
        print('2. View Expenses')
        print('3. Add New Expense')
        print('4. Exit')
        choice = input('Choose an option (1-4): ').strip()
        if choice == '1':
            display_balance_report()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            add_new_expense()
        elif choice == '4':
            print('Saving data and exiting. Goodbye!')
            return
        else:
            print('Invalid choice. Please pick 1-4.')


if __name__ == '__main__':
    main_menu()
