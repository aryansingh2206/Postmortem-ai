
# Postmortem AI

**Production-Grade Incident Intelligence System using Endee**

---

## Overview

**Postmortem AI** is an incident intelligence system designed to help on-call engineers resolve production incidents faster by reusing institutional knowledge from past incidents.

Instead of relying on keyword search across scattered postmortems, tickets, and runbooks, the system uses **semantic vector search (Endee)** and **Retrieval-Augmented Generation (RAG)** to surface historically similar incidents, likely root causes, and proven mitigation steps in seconds.

The system is designed for **high-pressure SRE scenarios**, where time-to-mitigation and accuracy matter more than exhaustive documentation.

---

## Problem Statement

Production incidents are expensive and repetitive:

* Similar incidents recur because knowledge lives in scattered documents
* Keyword search fails due to vocabulary mismatch
* Engineers under pressure cannot read long postmortems during outages
* Root causes are often semantically similar but textually different

**Goal**:
Given a live incident description, automatically retrieve the most relevant past incidents and generate **grounded, cited, actionable guidance**.

---

## High-Level Architecture

```
Postmortems (Markdown)
        ↓
Semantic Chunking
        ↓
Embedding Generation (MiniLM)
        ↓
Endee Vector Index (HNSW)
        ↓
Similarity Search
        ↓
Context Assembly
        ↓
LLM (RAG, citation grounded)
        ↓
Actionable Incident Guidance
```

---

## Key Design Decisions

### 1. Semantic Search over Keyword Search

Incidents are described differently across teams and time. Vector embeddings allow retrieval based on **meaning**, not exact words.

### 2. Section-Based Chunking

Postmortems are chunked by semantic sections (root cause, resolution, prevention) instead of fixed token lengths to preserve causality.

### 3. Metadata-Aware Retrieval

Each chunk stores metadata such as:

* incident ID
* severity
* service
* date
* chunk type (root cause / fix)

This enables filtering and reranking during search.

### 4. RAG with Strict Grounding

The LLM is constrained to:

* only use retrieved context
* cite every claim
* explicitly express uncertainty when similarity is low

This reduces hallucinations during incident response.

---

## Tech Stack

| Component     | Technology                                 |
| ------------- | ------------------------------------------ |
| Language      | Python 3.10+                               |
| API Framework | FastAPI                                    |
| Embeddings    | `all-MiniLM-L6-v2` (Sentence Transformers) |
| Vector DB     | **Endee** (HNSW, cosine similarity)        |
| LLM           | Claude / GPT (RAG)                         |
| Data Format   | Markdown postmortems                       |
| Deployment    | Docker / Local                             |

---

## Current Implementation Status

### ✅ Implemented

* Project architecture and data model
* Postmortem ingestion pipeline
* Semantic chunking logic
* Embedding generation
* Endee client abstraction
* End-to-end RAG design
* Clear separation of concerns (ingestion, retrieval, generation)

### ⏸️ Blocked (External Dependency)

* Endee runtime execution

---

## Endee Runtime Limitation (Important)

During implementation, the Endee runtime was **not available as a public Docker image or binary**. As a result:

* A live Endee instance could not be started locally
* Insert/search operations could not be executed end-to-end

### How this was handled

* Endee is treated as a **first-class dependency**, not replaced
* All Endee interactions are abstracted behind a client interface
* Ingestion, retrieval, and RAG logic are fully implemented **up to the integration boundary**
* No architectural changes are required once Endee runtime is provided

This mirrors real-world engineering scenarios where infrastructure dependencies are unavailable in local environments.

---

## Folder Structure

```
postmortem-ai/
├── app/
│   ├── core/           # chunking, embeddings, retrieval, RAG
│   ├── services/       # Endee client abstraction
│   ├── api/            # FastAPI endpoints
│   └── models/         # request/response schemas
├── data/
│   └── postmortems/    # markdown postmortem files
├── scripts/
│   └── ingest_postmortems.py
├── requirements.txt
└── README.md
```

---

## Example Use Case

**Input (Live Incident)**

```
API gateway returning 502s after deployment.
Redis CPU at 95%, connection timeout errors in logs.
```

**System Output**

* Likely root cause based on past incidents
* Immediate mitigation steps
* References to previous incidents and runbooks
* Explicit citations for verification

---

## Why This System Is Useful

* Reduces time-to-mitigation during SEV1 incidents
* Prevents repeated rediscovery of known failure modes
* Makes postmortems operationally useful, not archival
* Scales with organizational incident history

---

## Future Enhancements

* Live Endee integration and benchmarking
* Slack bot for on-call usage
* Proactive alert correlation
* Auto-generated runbooks from clustered incidents
* Feedback-driven retrieval re-ranking

---

## Summary

**Postmortem AI** demonstrates how semantic search, vector databases, and RAG can be combined into a **production-grade SRE tool**.

The system is designed with real operational constraints in mind:

* low latency
* high accuracy
* explainability
* and dependency isolation

Once the Endee runtime is available, the system can be deployed end-to-end without architectural changes.

---


