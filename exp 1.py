import re

text = "My email is test123@gmail.com and phone is 9876543210"

# Match email
email_pattern = r'\S+@\S+'
email = re.findall(email_pattern, text)

# Match phone number (10 digits)
phone_pattern = r'\d{10}'
phone = re.findall(phone_pattern, text)

print("Emails found:", email)
print("Phone numbers found:", phone)

# Search example
if re.search(r'gmail', text):
    print("Found 'gmail' in text")
