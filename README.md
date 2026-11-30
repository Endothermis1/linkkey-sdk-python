# linkkey-sdk-python

Python SDK for the [Linkkey](https://linkkey.io) LinkedIn API. Covers all 80 API operations with typed methods, automatic pagination, retry with back-off, job polling and event streaming.

## Installation

```bash
pip install linkkey
```

Or from source:

```bash
pip install git+https://github.com/Endothermis1/linkkey-sdk-python.git
```

## Quick Start

```python
import linkkey

client = linkkey.Client("lk_your_api_key")

# Get account info
account = client.account.get()
print(account)

# Search your network
for person in client.network.search_iter(query="engineer"):
    print(person["name"], person.get("title"))

# Search for people
results = client.search.people(query="CTO", location="San Francisco")

# Get a profile
profile = client.profiles.get("john-doe")

# Send a message
client.messaging.send(to="person-id", text="Hello!")

# Create a post
client.posts.create(text="Excited to announce...")

# Close when done (or use as context manager)
client.close()
```

## Context Manager

```python
with linkkey.Client("lk_your_api_key") as client:
    me = client.profiles.me()
    print(me["name"])
```

## Resources

The client exposes these resource namespaces:

| Resource | Description |
|----------|-------------|
| `client.account` | Account info, sync, health, usage, events, jobs |
| `client.network` | Connections, network map, changes, annotations, tags, import/export |
| `client.search` | People, companies, posts, jobs, URL lookup, find |
| `client.profiles` | Profiles, companies, contact info, email finder, viewers |
| `client.posts` | Create/list posts, comments, reactions |
| `client.messaging` | Conversations, messages, InMail |
| `client.invitations` | Send, accept, ignore, withdraw invitations |
| `client.outbox` | Queue, list, cancel, pause scheduled actions |
| `client.monitors` | Create, list, update, delete monitors and matches |
| `client.lists` | Manage lists and members |
| `client.engagement` | Follow, visit profiles, endorse skills |
| `client.guide` | How-to queries, raw LinkedIn requests, interface status |

## Pagination

Every list endpoint has an `_iter` variant that auto-paginates:

```python
# Manual pagination
page = client.network.search(query="designer", limit=50)
people = page["data"]
next_cursor = page["pagination"]["next_cursor"]

# Auto-pagination (yields individual items)
for person in client.network.search_iter(query="designer"):
    print(person["name"])
```

## Job Polling

Long-running operations return a job ID. Poll until complete:

```python
result = client.account.sync()
job_id = result["job_id"]

# Poll manually
status = client.account.job_status(id=job_id)

# Or wait automatically (polls every 2s, times out at 5min)
completed = client.account.wait_for_job(job_id)
```

## Event Streaming

Stream account events in real-time:

```python
for event in client.stream_events():
    print(event["type"], event.get("data"))
```

## Error Handling

```python
from linkkey import (
    LinkkeyError,
    AuthenticationError,
    RateLimitError,
    NotFoundError,
)

try:
    profile = client.profiles.get("nonexistent")
except NotFoundError:
    print("Profile not found")
except RateLimitError as e:
    print(f"Rate limited, retry after {e.retry_after}s")
except AuthenticationError:
    print("Invalid API key")
except LinkkeyError as e:
    print(f"API error: {e.type} - {e.message}")
```

## Retries

The client retries transient errors (408, 429, 500, 502, 503, 504) up to 3 times with exponential back-off. Rate limit responses use the `Retry-After` header when available.

```python
# Custom retry settings
client = linkkey.Client(
    "lk_your_api_key",
    max_retries=5,
    timeout=60.0,
)
```

## License

MIT
