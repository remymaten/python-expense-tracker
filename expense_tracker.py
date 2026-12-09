
# EXPENSE TRACKER APPLICATION

# Step 1: Initialise variables
total = 0
expenses = []
expense_count = 0

# Step 2: Collect expenses
while True:
    expense = input("Enter expense amount (or type 'quit' to finish): ")

    # Check if the user wants to exit
    if expense.lower() == "quit":
        break

    # Step 3: Validate and convert input
    try:
        expense = float(expense)

    except ValueError:
        print("Invalid input. Please enter a valid number.")
        continue

    # Step 4: Calculate and store expenses
    total = total + expense
    expenses.append(expense)
    expense_count = expense_count + 1

    print("Current Total:", total)

# Step 5: Display final summary
print("\n========== EXPENSE SUMMARY ==========")

print("Final Total Spent: ₦{:.2f}".format(total))
print("Number of Expenses:", expense_count)

# Step 6: Calculate average expense
if expense_count > 0:
    average = total / expense_count
    print("Average Expense: ₦{:.2f}".format(average))
else:
    print("No expenses were recorded.")

# Step 7: Display expense history
print("\n========== EXPENSE HISTORY ==========")

for number, expense in enumerate(expenses, start=1):
    print("{}. ₦{:.2f}".format(number, expense))

# Step 8: Save expenses to a text file
with open("expenses.txt", "w") as file:
    for expense in expenses:
        file.write("{:.2f}\n".format(expense))

print("\nExpenses saved successfully!")


    