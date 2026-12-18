<div align="center">

# ⚡ n8n Automation Workflows

**Production AI agents and automation pipelines built in n8n: LLM agents, RAG, a realtime voice agent, a multimodal content pipeline and event-driven monitoring bots.**

![n8n](https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white)
![Claude](https://img.shields.io/badge/Anthropic%20Claude-D97757?style=flat-square&logo=anthropic&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Google Cloud](https://img.shields.io/badge/Google%20APIs-4285F4?style=flat-square&logo=google&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=flat-square&logo=telegram&logoColor=white)
![Meta](https://img.shields.io/badge/Messenger%20%26%20Instagram-0866FF?style=flat-square&logo=meta&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

</div>

These are workflows I designed and run for [Surge Solutions](https://surgesolutions.io), my AI automation agency for SMEs, plus personal automation projects. Each one is published as a **structure-only export**: the nodes and how they connect, with no node configuration, prompts, code or credentials.

## Systems

| System | What it does | Key techniques | Nodes |
| --- | --- | --- | --- |
| [🛍️ Messenger & Instagram Sales Agent](messenger-instagram-sales-agent/) | Answers customers on Facebook Messenger and Instagram DMs, understands photos and voice notes, takes orders and follows up on leads that didn't convert | AI agent with tools, multimodal input (vision + speech-to-text), Postgres chat memory, Google Sheets as product and order DB, scheduled re-engagement inside Meta's 24h window | 49 |
| [🎙️ AI Voice Receptionist](ai-voice-receptionist/) | A website voice agent that checks availability and books meetings with Google Meet links | OpenAI Realtime over WebRTC, ephemeral key minting, function-calling tools, Google Calendar slot computation, Supabase auth verification | 22 |
| [💬 Website RAG Chatbot](website-rag-chatbot/) | Public support chatbot for surgesolutions.io in English, Bangla and Banglish | Retrieval-augmented generation over FAQs, OpenAI embeddings, vector store refreshed hourly, lead capture and human handoff | 15 |
| [🎬 Clipper: AI Highlight Pipeline](clipper-ai-highlights/) | Watches live Twitch streams, detects highlights, scores them with LLMs and publishes vertical Shorts to YouTube after a one-click human review | Event-driven multi-workflow pipeline, two-stage LLM ranking (Claude Haiku triage → Claude Sonnet vision scoring), human-in-the-loop approval, feedback loop from YouTube performance | 42 (3 workflows) |
| [🎟️ Seat Alert](seat-alert/) | Telegram bot that watches cinema seat maps and alerts customers the moment adjacent seats free up | Polling with rate limits, dedupe and cooldowns, seat-block matching algorithm, Telegram command bot, n8n Data Tables | 33 (3 workflows) |

## Architecture at a Glance

```mermaid
flowchart LR
    subgraph Channels
        M[Messenger] & I[Instagram] & W[Website chat] & V[Browser voice] & T[Telegram] & TW[Twitch]
    end
    subgraph n8n
        SA[Sales agent]
        RC[RAG chatbot]
        VR[Voice receptionist]
        CL[Clipper pipeline]
        SE[Seat Alert]
    end
    subgraph Models & Data
        OAI[OpenAI: chat, vision, transcription, realtime, embeddings]
        CLA[Claude Haiku / Sonnet]
        PG[(Postgres memory)]
        GS[(Google Sheets)]
        DT[(n8n Data Tables)]
        GC[Google Calendar]
        YT[YouTube]
    end
    M & I --> SA
    W --> RC
    V --> VR
    TW --> CL
    T --> SE
    SA & RC --> OAI & PG & GS
    VR --> OAI & GC & GS
    CL --> CLA & DT & YT
    SE --> DT
```

## What the Files Contain

Each `.json` file can be imported into n8n (**Workflows → Import from File**) to view the full node graph on the canvas. The nodes are deliberately left unconfigured: parameters, prompts, code, credentials and settings are not included. The READMEs explain what each system does and how its parts fit together.

The exports are produced with [`scripts/export_structure.py`](scripts/export_structure.py), which keeps only each node's name, type, version and position, plus the connections.

## Repository Layout

```
.
├── messenger-instagram-sales-agent/
├── ai-voice-receptionist/
├── website-rag-chatbot/
├── clipper-ai-highlights/workflows/   # 1-stream-watcher, 2-highlight-pipeline, 3-performance-sync
├── seat-alert/workflows/              # a-show-discovery, b-seat-watcher, c-telegram-bot
└── scripts/export_structure.py         # structure-only exporter
```

## License

Released under the [MIT License](LICENSE).
