email_raw = "   nir@gmail.com"

email_clean = email_raw.strip().lower()

at_index = email_clean.find("@")

username = email_clean[:at_index]

domain = email_clean[at_index+1:]

print(f"cleaned email: {email_clean}")
print(f"USername: {username}")
print(f"Domain: {domain}")