print('-'*25)
print("| Daily Expense Manager |")
print('-'*25)
print()

Date_expense_list = []
expenses = []

from datetime import date

while True:

    user_date_input = input("Enter the date to be registered (YYYY-MM-DD):\n")

    try:
        Date_obj = date.strptime(user_date_input, "%Y-%m-%d")

        if True:

            current_date = date.today()

            if Date_obj > current_date :
                print("Future dates are not stored, please enter the past date or present date!\n")

            else :
                Date_obj = str(Date_obj)
                Date_expense_list.append(Date_obj)
                break

    except ValueError:
        print("Please enter the valid date in format!\n")

while True:

    try:
        opn_blnce = int(input("Enter the opening balance for the day:\n"))
        break

    except ValueError:
        print("\nPlease enter the valid input!\n")
        continue


while True:



    try:
        ask = input("Do you have any expenses? Enter 'yes' or 'no'.\n")

        if ask == 'yes':
            stuff = input("Enter the expense:\n")
            price = input("Enter the price:\n")

            expenses.append ({
                "item" : stuff,
                "price" : price
            })

            Date_expense_list = {
                Date_obj :
                [
                    {"opening balance" : opn_blnce},
                    {"Expense" : expenses}
                ]
            }
                
        elif ask == 'no':
            break

        else:
            print("\nPlease enter 'yes' or 'no'!\n")
            continue


    except ValueError:
        print("\nPlease enter 'yes' or 'no'!\n")
        continue

print(Date_expense_list)
