# 🎬 Clipper: AI Highlight Pipeline

An automated clipping service. It watches selected Twitch streamers, finds the moments worth clipping, scores them with LLMs, renders vertical 9:16 Shorts, and uploads them to YouTube after a human approves them in one click. Performance data flows back in, so the scoring learns each channel's taste.

**3 workflows · 42 nodes** · [`workflows/`](workflows/)

## Pipeline

```mermaid
flowchart TD
    subgraph W1["1 · Stream Watcher (every minute)"]
        A[Twitch API: live streams] --> B{Live in target game?}
        B -- yes --> C[Recent viewer clips<br/>= hype signal] --> D[Worker: start / update recorder]
        B -- no --> E[Worker: stop recorder]
    end

    subgraph W2["2 · Highlight Pipeline (webhook from worker)"]
        F[Candidate moment] --> G[Dedupe & cooldown] --> H[Worker: cut + transcribe]
        H --> I[Claude Haiku: cheap text triage]
        I -- pass --> J[Worker: extract frames]
        J --> K[Claude Sonnet: vision scoring<br/>+ past review history]
        K -- good & safe --> L[Worker: render 9:16]
        L --> M[Email review with preview<br/>Approve / Reject form]
        M --> N{Approved?}
        N -- yes --> O[YouTube: upload Short private] --> P[(Log: approved)]
        N -- no --> Q[(Log: rejected)]
        I -- fail --> R[(Log: skipped)]
        K -- fail --> R
    end

    subgraph W3["3 · Performance Sync (every 6 hours)"]
        S[(Approved clips, last 7 days)] --> T[YouTube stats] --> U[(Update views / likes)]
    end

    D -. highlight webhook .-> F
    P --> S
    U -. taste signal .-> K
```

## Engineering Highlights

- **Two-stage LLM ranking controls cost.** A fast, cheap model reads only the transcript to reject most candidates. Only survivors get the expensive multimodal pass on video frames.
- **Learning from feedback.** The final scoring prompt includes the reviewer's past approve/reject decisions. YouTube views and likes are synced back to the same table, so later scoring can draw on what actually performed.
- **Human in the loop.** One email contains the preview and a decision form. The workflow pauses on a Wait node until the reviewer answers, and nothing is ever published unreviewed.
- **Separation of concerns.** Heavy media work (recording, cutting, transcription, frame extraction, rendering) runs in a separate worker service, which is not part of this repository. n8n handles orchestration, model calls and state.
