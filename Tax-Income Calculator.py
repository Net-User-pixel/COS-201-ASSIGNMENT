"""
Name : Yusuf Emmanuel Oluwaniifemi
Department : Software Engineering
Course Code : COS 201
Assignment : Income Tax Calculator
"""

def calculate_tax(status, income):
    # Tax brackets and rates for 2009
    tax_data = {
        0: [  # Single
            (8350, 0.10),
            (33950, 0.15),
            (82250, 0.25),
            (171550, 0.28),
            (372950, 0.33),
            (float("inf"), 0.35)
        ],
        1: [  # Married Filing Jointly
            (16700, 0.10),
            (67900, 0.15),
            (137050, 0.25),
            (208850, 0.28),
            (372950, 0.33),
            (float("inf"), 0.35)
        ],
        2: [  # Married Filing Separately
            (8350, 0.10),
            (33950, 0.15),
            (68525, 0.25),
            (104425, 0.28),
            (186475, 0.33),
            (float("inf"), 0.35)
        ],
        3: [  # Head of Household
            (11950, 0.10),
            (45500, 0.15),
            (117450, 0.25),
            (190200, 0.28),
            (372950, 0.33),
            (float("inf"), 0.35)
        ]
    }

    tax = 0
    previous_limit = 0

    for limit, rate in tax_data[status]:
        if income > limit:
            tax += (limit - previous_limit) * rate
            previous_limit = limit
        else:
            tax += (income - previous_limit) * rate
            break

    return tax


def main():
    fullname = input("Enter your full name (last name first): ")
    print(f"\nGood day {fullname}!")
    print("This program calculates your US Federal Personal Income Tax (2009)\n")

    print("Filing Status Options:")
    print("0 - Single")
    print("1 - Married Filing Jointly / Qualified Widow(er)")
    print("2 - Married Filing Separately")
    print("3 - Head of Household")

    try:
        status = int(input("Enter filing status (0-3): "))
        income = float(input("Enter taxable income: "))

        if status not in [0, 1, 2, 3]:
            print("Invalid filing status selected.")
            return

        if income <= 0:
            print("Income must be greater than zero.")
            return

        tax = calculate_tax(status, income)
        print(f"\nTotal personal income tax is: ${tax:.2f}")

    except ValueError:
        print("Invalid input! Please enter numeric values only.")


main()
