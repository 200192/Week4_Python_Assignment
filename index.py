# Ask the user for the file they would like to read
filename = input("Enter the name of the file you want to read: ")

try:
    # Open file and read the content
    with open(filename, "r") as file:
        content = file.read()  # Read everything from the file

    # Modify the content 
    new_content = content.upper()

    # Ask the user for name of the new file
    user_file = input("Enter the name of the new file to save the changes: ")

    # Open new file and write the modified content
    with open(user_file, "w") as file:
        file.write(new_content)

    print("The file has been modified and saved as", user_file)

# If the file does not exist
except FileNotFoundError:
    print("Error: The file does not exist.")

# If the program does not have permission to read or write
except PermissionError:
    print("Error: You don't have permission to access this file.")

# For any other errors
except Exception as e:
    print("An unexpected error occurred:", e)