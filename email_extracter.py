import re

# Get text from user
text = input("Enter your text: ")

# Email pattern
pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

# Extract emails
emails = re.findall(pattern, text)

# Remove duplicates
unique_emails = list(dict.fromkeys(emails))

print("\nExtracted Email Addresses:")
print("--------------------------")

if unique_emails:

    for email in unique_emails:
        print(email)

    print("--------------------------")
    print("Total emails found:", len(emails))
    print("Unique emails:", len(unique_emails))

    # Save emails into text file
    with open("extracted_emails.txt", "w") as file:

        for email in unique_emails:
            file.write(email + "\n")

    print("\nEmails saved successfully!")
    print("File name: extracted_emails.txt")

else:
    print("No email addresses found!")
