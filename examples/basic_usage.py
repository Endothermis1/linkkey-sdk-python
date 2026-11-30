"""Basic usage of the Linkkey Python SDK."""

import os

import linkkey

API_KEY = os.environ.get("LINKKEY_API_KEY", "lk_your_api_key")


def main():
    with linkkey.Client(API_KEY) as client:
        # Account info
        account = client.account.get()
        print("Account:", account)

        # Your profile
        me = client.profiles.me()
        print(f"Logged in as: {me.get('name')}")

        # Search network
        print("\nFirst 5 connections:")
        for i, person in enumerate(client.network.search_iter(limit=5)):
            print(f"  {person.get('name')} - {person.get('title')}")
            if i >= 4:
                break

        # Usage stats
        usage = client.account.usage()
        print(f"\nAPI usage: {usage}")


if __name__ == "__main__":
    main()
