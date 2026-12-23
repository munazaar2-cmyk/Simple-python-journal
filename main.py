import datetime
import os

FILE_NAME = "journal.txt"

hi=1
def write_entry():
    date = datetime.date.today()

    print("\nNew entry")
    title = input("Title: ")
    
    mood = input("Rate your mood from 1-10: ")
    while not mood.isdigit() or not 1 <= int(mood) <= 10:
        mood = input("Enter a number between 1 and 10: ")

    entry = input("Write about your day: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"\n{date} - {title}\n")
        file.write(f"Mood: {mood}/10\n")
        file.write(entry + "\n")
        file.write("-------------------------\n")

    print("Entry saved.")


def view_entries():
    print("\nPrevious entries")

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            print(file.read())
    else:
        print("No entries yet.")


def main():
    while True:
        print("\nMy Journal")
        print("1. New entry")
        print("2. View entries")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            write_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            print("Bye.")
            break
        else:
            print("Invalid choice.")


main()
