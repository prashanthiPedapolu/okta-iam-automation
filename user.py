import requests
from dotenv import load_dotenv
import os
import csv

load_dotenv("secrets.env")

OKTA_DOMAIN = os.getenv("OKTA_DOMAIN")
OKTA_API_TOKEN = os.getenv("OKTA_API_TOKEN")

headers = {
    "Authorization": f"SSWS {OKTA_API_TOKEN}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

def create_user(first_name, last_name, email):
    url = f"{OKTA_DOMAIN}/api/v1/users?activate=true"
    payload = {
        "profile": {
            "firstName": first_name,
            "lastName": last_name,
            "email": email,
            "login": email
        },
        "credentials": {
            "password": {"value": "TempPass123!"}
        }
    }
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 200:
        print(f"✅ User created: {email}")
    else:
        print(f"❌ Failed to create {email}: {response.status_code} - {response.text}")

def add_user_to_group(user_id, group_id):
    url = f"{OKTA_DOMAIN}/api/v1/groups/{group_id}/users/{user_id}"
    response = requests.put(url, headers=headers)
    if response.status_code == 204:
        print(f"✅ User {user_id} added to group {group_id}")
    else:
        print(f"❌ Failed to add {user_id} to group: {response.status_code} - {response.text}")

def deactivate_user(user_id):
    url = f"{OKTA_DOMAIN}/api/v1/users/{user_id}/lifecycle/deactivate"
    response = requests.post(url, headers=headers)
    if response.status_code == 200:
        print(f"✅ User {user_id} deactivated")
    else:
        print(f"❌ Failed to deactivate {user_id}: {response.status_code} - {response.text}")

def bulk_create_users(csv_file):
    with open(csv_file, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            create_user(row['first_name'], row['last_name'], row['email'])

if __name__ == "__main__":
    # Bulk create users from CSV
    bulk_create_users("users.csv")

    # Example: add a specific user to a group (uncomment and fill in real IDs to use)
    # add_user_to_group("USER_ID_HERE", "GROUP_ID_HERE")

    # Example: deactivate a specific user (uncomment and fill in real ID to use)
    # deactivate_user("USER_ID_HERE")
