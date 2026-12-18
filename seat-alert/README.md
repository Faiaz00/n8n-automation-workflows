# 🎟️ Seat Alert

A Telegram bot for moviegoers in Dhaka. Popular shows at Star Cineplex sell out fast, and good seats reappear when other people's checkout holds expire. Seat Alert watches the live seat maps and messages you the moment a block of adjacent seats that fits your request becomes free.

**3 workflows · 33 nodes** · [`workflows/`](workflows/) · read-only: it never logs in, selects seats or books

## How the Three Workflows Fit Together

```mermaid
flowchart LR
    U((Customer)) -- /watch /list /stop --> C
    subgraph C["C · Telegram Bot"]
        C1[Parse command] --> C2{Route}
        C2 --> C3[Validate show → save watch]
        C2 --> C4[List watches]
        C2 --> C5[Stop watches]
    end
    C3 --> WATCH[(seat_watches)]

    subgraph A["A · Show Discovery · every 10 min"]
        A1[Movies being watched] --> A2[Fetch shows] --> A3[Only new shows] --> A4[Bookings-open alert]
    end
    WATCH --> A1
    A3 --> SHOWS[(seat_shows)]

    subgraph B["B · Seat Watcher · every 45 s"]
        B1[Plan checks<br/>max 25 / run, 300 ms apart] --> B2[Fetch live seat map] --> B3[Match best adjacent block] --> B4[Seat alert]
    end
    WATCH --> B1
    SHOWS --> B1
    B4 --> U
    A4 --> U
```

## Bot Commands

```
/watch <seat-page link> <seats>
/watch <movie> <branch> <date> <time window> <seats> [premium|recliner] [split]
/list
/stop
```

Example: `/watch doomsday BSC 2026-12-18 18:00-23:00 5 recliner` watches every evening show of that movie at Bashundhara for 5 recliner seats together.

## Engineering Details

- **Seat matching:** finds the best block of N adjacent available seats in the requested class. With `split` it also accepts seats that are not side by side.
- **Early warning:** seats held in someone else's checkout are flagged about 2 minutes before the hold expires, giving the customer a head start.
- **Polite polling:** each run checks at most 25 shows with a 300 ms delay between requests. The same seats are not re-alerted for 10 minutes, and alerts are recorded in the watch row.
- **State in n8n Data Tables:** `seat_watches` stores customer requests and `seat_shows` stores discovered shows, so no external database is needed.
