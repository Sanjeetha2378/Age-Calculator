
from datetime import date
import calendar

def calculate_age(dob):
    today = date.today()

    if dob > today:
        return "Date of birth cannot be in the future!"

    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    if days < 0:
        prev_month = today.month - 1
        prev_year = today.year

        if prev_month == 0:
            prev_month = 12
            prev_year -= 1

        days += calendar.monthrange(prev_year, prev_month)[1]
        months -= 1

    if months < 0:
        months += 12
        years -= 1

    return f"Your Age: {years} Years, {months} Months, {days} Days"


print("===== AGE CALCULATOR =====")

try:
    dob_input = input("Enter your Date of Birth (DD-MM-YYYY): ")
    day, month, year = map(int, dob_input.split("-"))
    dob = date(year, month, day)

    print(calculate_age(dob))

except ValueError:
    print("Invalid date! Please enter DD-MM-YYYY format.")
