import csv
import re

email_re = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
phone_re = r"^\+375(25|29|33|44)\d{7}$"

with open("users.csv", "r", encoding="utf-8") as f:
    data = csv.reader(f)
    next(data)

    for row in data:
        name = row[0].strip()
        email = row[1].strip()
        phone = row[2].strip()

        bad_email = not re.match(email_re, email)
        bad_phone = not re.match(phone_re, phone)

        if bad_email or bad_phone:
            print(name, email, phone)
