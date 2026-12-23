
import datetime
import os

FILE_NAME = "journal.txt"


def write_entry():
    date = datetime.date.today()

    print("\nNew entry")
    title = input("Title: ")

    mood = input("Rate your mood from 1-10: ")
    while not mood.isdigit() or not 1 <= int(mood) <= 10:
        mood = input("Enter a number between 1 and 10: ")

    print("Write about your day:")
    entry = input("> ")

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
            content = file.read()

        if content:
            print(content)
        else:
            print("No entries yet.")
    else:
        print("No entries yet.")


def get_entries():
    entries = []

    if not os.path.exists(FILE_NAME):
        return entries

    with open(FILE_NAME, "r") as file:
        content = file.read()

    blocks = content.split("-------------------------")

    for block in blocks:
        lines = block.strip().splitlines()

        if len(lines) < 2:
            continue

        try:
            date_text, title = lines[0].split(" - ", 1)
            date = datetime.date.fromisoformat(date_text)

            mood = int(lines[1].replace("Mood: ", "").replace("/10", ""))

            entries.append({
                "date": date,
                "title": title,
                "mood": mood
            })

        except (ValueError, IndexError):
            continue

    return entries


def statistics():
    entries = get_entries()

    if not entries:
        print("\nNo data available yet.")
        return

    moods = [entry["mood"] for entry in entries]

    average = sum(moods) / len(moods)

    best = max(entries, key=lambda x: x["mood"])
    worst = min(entries, key=lambda x: x["mood"])

    dates = sorted(set(entry["date"] for entry in entries), reverse=True)

    streak = 0
    today = datetime.date.today()

    if dates and (today - dates[0]).days <= 1:
        expected_date = dates[0]

        for date in dates:
            if date == expected_date:
                streak += 1
                expected_date -= datetime.timedelta(days=1)
            elif date < expected_date:
                break

    print("\nJournal Statistics")
    print("-------------------------")
    print("Total entries:", len(entries))
    print("Average mood:", round(average, 2), "/10")
    print("Best day:", best["date"], "-", best["title"])
    print("Highest mood:", best["mood"], "/10")
    print("Worst day:", worst["date"], "-", worst["title"])
    print("Lowest mood:", worst["mood"], "/10")
    print("Writing streak:", streak, "days")

    print("\nMood history")

    for entry in entries:
        print(
            entry["date"],
            "|",
            entry["title"],
            "|",
            entry["mood"],
            "/10"
        )


def main():
    while True:
        print("\nMy Journal")
        print("1. New entry")
        print("2. View entries")
        print("3. Statistics and insights")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            write_entry()

        elif choice == "2":
            view_entries()

        elif choice == "3":
            statistics()

        elif choice == "4":
            print("Bye.")
            break

        else:
            print("Invalid choice.")


main()
