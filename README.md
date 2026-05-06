# VeriAgent

> Multi-agent identity verification system — a LangGraph orchestrator routes uploaded documents through OCR, validation, cross-reference, fraud-detection, and report-generation agents, exposed over FastAPI and MCP.

## Pitch

_TODO — one paragraph that frames the problem (manual ID verification is slow and brittle), the approach (specialized agents per concern, orchestrated rather than monolithic), and the outcome (a structured verdict with provenance for every claim)._

## Architecture

_TODO — diagram showing FastAPI → LangGraph → 5 agents → ChromaDB / Groq, plus the MCP surface. Reference `docs/architecture.md`._

## Tech Stack

- **Orchestration:** LangGraph state machine over 5 specialized agents
- **LLM:** Groq Llama 3.3 70B (free tier, low-latency inference)
- **OCR:** Tesseract + LayoutLMv3 for text + spatial layout
- **RAG:** BGE embeddings (`BAAI/bge-small-en-v1.5`) + ChromaDB for cross-document field comparison
- **Fraud detection:** OpenCV anomaly checks (copy-move, font/colour inconsistency) with LLM reasoning over signals
- **API:** FastAPI + Pydantic v2
- **Reporting:** ReportLab for PDF, native JSON for machine consumption
- **MCP:** Model Context Protocol server so the verification toolkit plugs into Claude Desktop or any MCP client
- **Tooling:** uv, ruff, mypy (strict), pytest, structlog

## Quick Start

_TODO — fill in once the verification pipeline lands. Outline:_

```bash
uv sync --extra dev
cp .env.example .env  # add GROQ_API_KEY
uv run veriagent serve --reload
```

## API

`POST /verify` — multipart upload of one or more documents. Returns a `VerificationReport` (JSON). _TODO — add example request/response once the pipeline returns real data._

## MCP Integration

_TODO — show the `claude_desktop_config.json` snippet pointing to `veriagent.mcp_server` and list the exposed tools._

## Roadmap

- [ ] OCR Agent (Tesseract + LayoutLMv3)
- [ ] Validator Agent (regex/checksum + LLM semantic checks)
- [ ] Cross-Reference Agent (BGE + ChromaDB)
- [ ] Fraud Detection Agent (OpenCV + LLM reasoning)
- [ ] Report Generator Agent (JSON + PDF)
- [ ] LangGraph orchestrator wiring
- [ ] MCP server entry point
- [ ] Docker + docker-compose deployment
- [ ] Stretch: selective disclosure via Merkle commitments
