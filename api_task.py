# ==========================================
# Internship Task 2
# API Integration and JSON Handling
# ==========================================

import requests

try:
    # API URL
    url = "https://jsonplaceholder.typicode.com/users"

    print("Fetching data from API...\n")

    # Send GET request
    response = requests.get(url)

    # Check if request was successful
    response.raise_for_status()

    # Convert JSON response to Python object
    users = response.json()

    print("All Users:\n")

    # Display user details
    for user in users:
        print(f"ID: {user['id']}")
        print(f"Name: {user['name']}")
        print(f"Email: {user['email']}")
        print("-" * 30)

    # ---------------------------------
    # Search Logic
    # ---------------------------------
    search_name = input("\nEnter name to search: ")

    found = False

    for user in users:
        if search_name.lower() in user['name'].lower():
            print("\nUser Found:")
            print("ID:", user['id'])
            print("Name:", user['name'])
            print("Email:", user['email'])
            found = True

    if not found:
        print("No matching user found.")

# Handle connection errors
except requests.exceptions.ConnectionError:
    print("Internet connection error.")

# Handle invalid URL
except requests.exceptions.HTTPError:
    print("API request failed.")

# Handle any other error
except Exception as e:
    print("Error:", e)

finally:
    print("\nProgram completed.")