
import requests
import sys

# API endpoint
url = "https://api.github.com/users/octocat"

try:
    # Send GET request with a 10-second timeout
    response = requests.get(url, timeout=10)

    # Check HTTP response status
    if response.status_code != 200:
        print(f"API request failed!")
        print(f"Status Code: {response.status_code}")
        print(f"Reason: {response.reason}")
        sys.exit(1)

    # Parse JSON response
    data = response.json()

    # Extract five specific fields
    username = data.get("login", "N/A")
    user_id = data.get("id", "N/A")
    name = data.get("name") or "N/A"
    location = data.get("location") or "N/A"
    public_repos = data.get("public_repos", "N/A")

    # Display structured report
    print("\n========== GITHUB USER REPORT ==========")
    print(f"Username          : {username}")
    print(f"User ID           : {user_id}")
    print(f"Name              : {name}")
    print(f"Location          : {location}")
    print(f"Public Repositories: {public_repos}")
    print("========================================")

except requests.exceptions.Timeout:
    print("Error: The API request timed out.")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to the API server.")

except requests.exceptions.RequestException as error:
    print(f"Request Error: {error}")

except ValueError:
    print("Error: Unable to decode the JSON response.")
