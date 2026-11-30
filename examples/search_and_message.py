"""Search for people and send messages via the Linkkey SDK."""

import os

import linkkey

API_KEY = os.environ.get("LINKKEY_API_KEY", "lk_your_api_key")


def main():
    with linkkey.Client(API_KEY) as client:
        # Search for CTOs in tech
        results = client.search.people(
            query="CTO",
            industry="Technology",
            limit=10,
        )
        print(f"Found {len(results.get('data', []))} people")

        for person in results.get("data", []):
            print(f"  {person.get('name')} at {person.get('company')}")

        # Find people at a specific company
        team = client.search.people_at_company(company="google", title="Engineer")
        print(f"\nEngineers at Google: {len(team.get('data', []))}")

        # Send a message (careful with rate limits)
        # client.messaging.send(
        #     to="person-id",
        #     text="Hi! I'd love to connect about...",
        # )

        # Check InMail balance
        balance = client.messaging.inmail_balance()
        print(f"\nInMail credits: {balance}")


if __name__ == "__main__":
    main()
