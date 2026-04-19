try:
    note1 = input("Enter a note: ")
    with open("notes.txt", "w") as file:
        file.write(note1 + "\n")

    print("File content:")
    with open("notes.txt", "r") as file:
        print(file.read())

    note2 = input("Enter another note: ")
    with open("notes.txt", "a") as file:
        file.write(note2 + "\n")

    print("Updated content:")
    with open("notes.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("The file was not found.")
except Exception as e:
    print(f"An error occurred: {e}")