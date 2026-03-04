def age_group(age):
    if age < 13:
        return "child"
    elif age < 20:
        return "teen"
    elif age < 65:
        return "adult"
    else:
        return "senior"

while True:
    age_text = input("How old are you? Type 'quit' if you would like to quit ").strip()
    if age_text.lower() == "quit":
        print("Goodbye!")
        break

    if not age_text.isdigit():
        print("Please enter a whole number (like 25).")
        continue

    age = int(age_text)
    print(f"Next year you will be {age + 1}")
    
    group = age_group(age)
    print(f"You are a {group}.")

    again = input("Do you want to try again? (yes/no) ").strip().lower()
    if again not in ("yes", "y"):
        print("Goodbye!")
        break

    