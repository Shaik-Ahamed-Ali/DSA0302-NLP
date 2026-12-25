import re

# Question 1: Email Validation
email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

emails = [
    "student@gmail.com",
    "user123@yahoo.com",
    "invalid-email@",
    "admin@company"
]

print("QUESTION 1: EMAIL VALIDATION")

for email in emails:
    if re.fullmatch(email_pattern, email):
        print(f"{email} : Valid")
    else:
        print(f"{email} : Invalid")


# Question 2: Mobile Number Validation
mobile_pattern = r'^[6-9][0-9]{9}$'

mobile_numbers = [
    "9876543210",
    "5123456789"
]

print("\nQUESTION 2: MOBILE NUMBER VALIDATION")

for mobile in mobile_numbers:
    if re.fullmatch(mobile_pattern, mobile):
        print(f"{mobile} : Valid mobile number")
    else:
        print(f"{mobile} : Invalid mobile number")


# Question 2: Customer ID Validation
customer_id_pattern = r'^CUST[0-9]{4}$'

customer_ids = [
    "CUST1025",
    "CUST123"
]

print("\nQUESTION 2: CUSTOMER ID VALIDATION")

for customer_id in customer_ids:
    if re.fullmatch(customer_id_pattern, customer_id):
        print(f"{customer_id} : Valid customer ID")
    else:
        print(f"{customer_id} : Invalid customer ID")