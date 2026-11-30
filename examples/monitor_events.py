"""Stream events and use monitors with the Linkkey SDK."""

import os

import linkkey

API_KEY = os.environ.get("LINKKEY_API_KEY", "lk_your_api_key")


def main():
    with linkkey.Client(API_KEY) as client:
        # Create a monitor for job changes at target companies
        monitor = client.monitors.create(
            type="job_change",
            filter={"companies": ["google", "meta", "apple"]},
            name="Big Tech Job Changes",
        )
        print(f"Created monitor: {monitor.get('id')}")

        # List existing monitors
        monitors = client.monitors.list()
        for m in monitors.get("data", []):
            print(f"  Monitor: {m.get('name')} ({m.get('id')})")

        # Stream events (runs forever)
        print("\nStreaming events (Ctrl+C to stop)...")
        try:
            for event in client.stream_events():
                print(f"  [{event.get('type')}] {event.get('data', {}).get('summary', '')}")
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
