import datetime

JOURNAL_FILE = "journal.txt"


def add_entry():
    """Add a new journal entry with timestamp"""
    entry = input("\nWrite your journal entry:\n")

    if not entry.strip():
        print("Entry cannot be empty!")
        return

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(JOURNAL_FILE, "a", encoding="utf-8") as file:
        file.write(f"\n[{timestamp}]\n")
        file.write(entry + "\n")
        file.write("-" * 40 + "\n")

    print("Journal entry saved successfully!")


def view_entries():
    """View all past journal entries"""
    try:
        with open(JOURNAL_FILE, "r", encoding="utf-8") as file:
            content = file.read()

            if not content.strip():
                print("\nNo journal entries found.")
            else:
                print("\n--- Your Journal Entries ---")
                print(content)
    except FileNotFoundError:
        print("\nNo journal file found. Start by adding an entry!")


def main():
    while True:
        print("\n=== Daily Journal Logger ===")
        print("1. Add a new entry")
        print("2. View past entries")
        print("3. Exit")

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            print("Goodbye! Keep journaling ✨")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()