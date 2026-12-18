# 🛍️ Messenger & Instagram Sales Agent

An AI sales assistant for small businesses that sell through Facebook and Instagram. It replies to DMs the way a trained salesperson would: it knows the product catalogue, understands photos and voice notes, records orders, and follows up with customers who went quiet.

**Status:** in production for [Surge Solutions](https://surgesolutions.io) clients · **49 nodes** · [`workflow.json`](workflow.json)

## Flow

```mermaid
flowchart TD
    WH[Meta webhook<br/>Messenger / Instagram] --> ACK[Acknowledge immediately]
    ACK --> ATT{Attachment?}
    ATT -- image --> IMG[Download → OpenAI vision<br/>describe product in photo]
    ATT -- audio --> AUD[Download → speech-to-text]
    ATT -- text --> AG
    IMG --> AG
    AUD --> AG
    AG[AI Agent] <--> TOOLS[Tools: Products sheet · Orders sheet · Calculator]
    AG <--> MEM[(Postgres chat memory<br/>per customer)]
    AG --> ROUTE{Platform}
    ROUTE --> MS[Reply via Messenger Send API]
    ROUTE --> IG[Reply via Instagram Graph API]
    AG --> LOG[(Log conversation)]

    CRON[Every 4 hours] --> PEND[Pending conversations] --> FILT[Not converted,<br/>12–23h since last message]
    FILT --> FU[Personalised follow-up] --> ROUTE2{Platform} --> MS & IG
```

## How It Works

- **One pipeline for both channels.** Messenger and Instagram events arrive through Meta webhooks (including the verification handshake). The webhook is acknowledged at once, so Meta never retries while the agent is thinking.
- **Multimodal understanding.** A customer can send a screenshot of a product or a voice note in Bangla. Images go to an OpenAI vision model and audio to speech-to-text. Information Extractor nodes turn the result into structured text for the agent.
- **Tool-using agent.** The agent looks up live stock and prices in a Products sheet, writes confirmed orders (name, phone, address, items, bill) to an Orders sheet, and uses a calculator for totals and delivery charges, so it never invents prices.
- **Long-term memory.** Each customer has a conversation history in Postgres, keyed by platform and sender ID, so a customer can come back days later and the agent still has context.
- **Re-engagement that respects platform rules.** Every 4 hours, customers who chatted but didn't order get one follow-up. It goes out only between 12 and 23 hours after their last message, inside Meta's 24-hour messaging window. Expired or failed sends are marked in the sheet so nobody is messaged twice.
