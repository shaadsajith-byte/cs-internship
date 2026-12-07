
import argparse
import requests
import sys


API_URL = "https://jsonplaceholder.typicode.com/users"


def positive_integer(value):
    """Validate that the supplied ID is a positive integer."""
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(
            "User ID must be an integer."
        )

    if number <= 0:
        raise argparse.ArgumentTypeError(
            "User ID must be greater than zero."
        )

    return number


def get_user(user_id):
    """Retrieve user information from the API."""
    url = f"{API_URL}/{user_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if not isinstance(data, dict) or not data:
            raise ValueError("API returned invalid user data.")

        return data

    except requests.exceptions.Timeout:
        print("Error: API request timed out.", file=sys.stderr)
        sys.exit(1)

    except requests.exceptions.ConnectionError:
        print("Error: Unable to connect to the API.", file=sys.stderr)
        sys.exit(1)

    except requests.exceptions.HTTPError as error:
        print(f"Error: HTTP request failed: {error}",
              file=sys.stderr)
        sys.exit(1)

    except requests.exceptions.RequestException as error:
        print(f"Error: API request failed: {error}",
              file=sys.stderr)
        sys.exit(1)

    except ValueError as error:
        print(f"Error: Invalid API response: {error}",
              file=sys.stderr)
        sys.exit(1)


def generate_report(data):
    """Display the retrieved information."""
    print("\n========== API USER REPORT ==========")
    print(f"Name       : {data.get('name', 'N/A')}")
    print(f"Username   : {data.get('username', 'N/A')}")
    print(f"Email      : {data.get('email', 'N/A')}")

    address = data.get("address", {})
    geo = address.get("geo", {})
    company = data.get("company", {})

    print(f"City       : {address.get('city', 'N/A')}")
    print(f"Latitude   : {geo.get('lat', 'N/A')}")
    print(f"Company    : {company.get('name', 'N/A')}")

    print("=====================================\n")


def main():
    parser = argparse.ArgumentParser(
        description="Retrieve user information from a REST API."
    )

    parser.add_argument(
        "--user-id",
        type=positive_integer,
        required=True,
        help="Positive integer representing the user ID."
    )

    args = parser.parse_args()

    user_data = get_user(args.user_id)
    generate_report(user_data)


if __name__ == "__main__":
    main()
