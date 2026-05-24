# Gmail Generator - Termux Version
# Save as: gmail_gen.py

import os

def generate_emails():
    base_email = input("Enter Gmail: ").strip()

    if "@" not in base_email:
        print("Invalid Gmail!")
        return

    username, domain = base_email.split("@")

    tag = input("Enter Tag (example: myanmar): ").strip()

    amount = int(input("How many emails to generate: "))

    output_file = "generated_emails.txt"

    generated = []

    for i in range(amount + 1):
        if i == 0:
            new_email = f"{username}+{tag}@{domain}"
        else:
            new_email = f"{username}+{tag}{i}@{domain}"

        print(new_email)
        generated.append(new_email)

    # Save to txt
    with open(output_file, "w") as f:
        for email in generated:
            f.write(email + "\n")

    # Move file to Download folder (Termux)
    download_path = "/sdcard/Download/generated_emails.txt"

    try:
        os.system(f"cp {output_file} {download_path}")
        print(f"\nSaved to: {download_path}")
    except:
        print("\nCould not move file to Download folder.")

generate_emails()
