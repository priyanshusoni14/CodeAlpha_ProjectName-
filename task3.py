import re

file = open("input.txt", "r")
text = file.read()
file.close()

emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

out = open("emails.txt", "w")

for mail in emails:
    out.write(mail + "\n")

out.close()

print("Email extraction completed")
print("Total emails found:", len(emails))
