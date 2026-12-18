# 🎙️ AI Voice Receptionist

A voice agent for websites: a visitor clicks a mic button, talks naturally, and the receptionist answers questions, checks real calendar availability and books a meeting with a Google Meet link.

**Status:** in production · **22 nodes** · [`workflow.json`](workflow.json)

## Architecture

The browser streams audio straight to the **OpenAI Realtime API over WebRTC**, which keeps latency low. n8n never touches the audio stream. It does two things: it mints short-lived session keys, and it runs the tools the model calls.

```mermaid
sequenceDiagram
    participant B as Browser
    participant N as n8n
    participant S as Supabase Auth
    participant O as OpenAI Realtime
    participant G as Google Calendar

    B->>N: POST /session (user JWT)
    N->>S: verify user
    N->>O: create ephemeral client secret<br/>(instructions, voice, tool schemas)
    N-->>B: client secret
    B->>O: WebRTC audio session
    O-->>B: function call: get_availability(date)
    B->>N: POST /tool
    N->>S: verify user
    N->>G: list events for the day
    N-->>B: free 30-min slots
    O-->>B: function call: book_appointment(...)
    B->>N: POST /tool
    N->>G: create event + Meet link
    N-->>B: confirmation
```

## Tools Exposed to the Model

| Tool | Behaviour |
| --- | --- |
| `get_availability` | Reads the day's calendar events and computes free 30-minute slots inside business hours (10:00–18:00, Asia/Dhaka) |
| `book_appointment` | Re-checks that the slot is still free, then creates the calendar event with a Google Meet conference and the visitor's details |
| Current time | Returns the current date and time so the model can resolve "tomorrow" or "next Monday" correctly |
| Products | Reads the product and service list from Google Sheets so the agent can answer pricing questions |

Both webhooks check the caller's Supabase session first, so only signed-in users can open a voice session or book.
