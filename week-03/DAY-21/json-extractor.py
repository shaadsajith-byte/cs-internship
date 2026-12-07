
import requests


API_URL = "https://jsonplaceholder.typicode.com/users/2"


def extract_nested_value(data, path):
    """Extract values dynamically using JSON paths."""

    current = data

    for key in path.split("."):
        if not isinstance(current, dict):
            raise KeyError(f"Invalid structure at: {key}")

        if key not in current:
            raise KeyError(f"Missing field: {key}")

        current = current[key]

    return current


def main():

    try:
        # Send GET request to the API
        response = requests.get(API_URL, timeout=10)

        # Check HTTP response status
        response.raise_for_status()

        # Convert JSON response into Python dictionary
        data = response.json()

        if not isinstance(data, dict) or not data:
            raise ValueError("Invalid API response.")

        # Define required fields and their JSON paths
        required_fields = {
            "User ID": "id",
            "Name": "name",
            "Email": "email",
            "City": "address.city",
            "Company": "company.name"
        }

        print("\n======= USER INFORMATION REPORT =======")

        # Extract each field dynamically
        for label, path in required_fields.items():

            value = extract_nested_value(data, path)

            print(f"{label:<12}: {value}")

        print("=======================================")

    except requests.exceptions.Timeout:
        print("Error: API request timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to API.")

    except requests.exceptions.HTTPError as error:
        print(f"HTTP Error: {error}")

    except requests.exceptions.RequestException as error:
        print(f"Request Error: {error}")

    except (ValueError, KeyError) as error:
        print(f"Data processing error: {error}")


if __name__ == "__main__":
    main()
