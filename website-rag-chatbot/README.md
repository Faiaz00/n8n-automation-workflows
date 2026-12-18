# 💬 Website RAG Chatbot

The public chat assistant on [surgesolutions.io](https://surgesolutions.io). It helps visitors find their way around the site, answers FAQs from a knowledge base, walks new clients through service onboarding, captures leads and hands off to a human when needed. It understands English, Bangla and Banglish (Bangla written in Latin script).

**Status:** in production · **15 nodes** · [`workflow.json`](workflow.json)

## Flow

```mermaid
flowchart LR
    subgraph Ingestion
        T1[Manual trigger] --> SRC
        T2[Every hour] --> SRC[FAQ source]
        SRC --> LD[Document loader] --> EMB1[OpenAI embeddings] --> VS[(Vector store)]
    end
    subgraph Chat
        CH[Website chat widget] --> AG[AI Agent]
        AG <--> FAQ[FAQ retrieval tool]
        FAQ --> EMB2[OpenAI embeddings] --> VS
        AG <--> P[Products sheet]
        AG <--> O[Orders sheet]
        AG <--> C[Calculator]
        AG <--> MEM[(Postgres memory)]
    end
```

## Design Notes

- **Retrieval-augmented generation:** the agent answers from the FAQ knowledge base through a vector-search tool instead of guessing. The index is rebuilt every hour, so FAQ edits go live without redeploying.
- **Shared brain with the DM agent:** it uses the same prompt, model, memory and Products / Orders / Calculator tools as the [Messenger & Instagram Sales Agent](../messenger-instagram-sales-agent/). Website orders are logged with `platform = website`, so all channels feed one order sheet.
- **Session memory in Postgres** keeps the context of each visitor's conversation.
