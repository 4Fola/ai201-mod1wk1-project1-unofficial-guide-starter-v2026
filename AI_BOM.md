# AI Bill of Materials (AI-BOM)

[README](README.md) | [AI Bill of Materials](AI_BOM.md) | [Model Card](MODEL_CARD.md) | [Evaluation](EVALUATION.md)


## Purpose and scope
Inventory for **The Unofficial Guide**, a local-first retrieval-augmented generation application using the `city_guides` corpus. This inventory describes the inspected starter code and reported configuration, not an independent production deployment audit.

## AI components

| Component | Technology | Role | Provenance / verification |
|---|---|---|---|
| Embedding model | `all-MiniLM-L6-v2` | Text-to-vector embedding; 384 dimensions | Chroma bundled ONNX model, configured in `config.py` and `store.py` |
| Vector database | ChromaDB | Local persistent cosine-distance index | `store.py`; local index at `chroma_db/` |
| Generation model | `gemini-3.5-flash-lite` **configured default** | Generate grounded answers from retrieved chunks | `config.py` default; actual runtime model may be overridden by `AI201_MODEL` |
| Generation provider | Google Gemini API | External inference | `generate.py`; model calls use API credentials in environment |
| Relevance gate | Local cosine-distance cutoff `0.6132` | Reject weak matches before generation | User-reported calibration; `gate.py` |
| Chunking | Section-aware Markdown chunking | Preserve guide context | Milestone 3 `chunker.py` |
| Web layer | Flask + HTML/CSS/JavaScript | Question interface and JSON API | `serve.py`, `templates/`, `static/` |

## Data inventory

- **Corpus:** `city_guides`, 14 Markdown documents supplied for the project.
- **Contents:** fictional/local-style destination guides, regional transportation, eating, walking, accessibility, seasons and practical travel notes.
- **Source location:** `corpora/city_guides/documents/`.
- **Derived data:** chunk text, embeddings and local Chroma index. Do not commit the generated database or secrets.
- **License and redistribution:** confirm from the corpus's repository license before redistributing independently.
- **Personal data:** no formal PII audit performed; do not add private documents without reviewing data handling.

## Software and deployment inventory

| Item | Purpose | Version status |
|---|---|---|
| Python | Runtime | Verify with `python --version` |
| Flask | HTTP API and UI | Verify installed version against `requirements.txt` |
| chromadb | Embeddings/vector retrieval | Verify installed version against `requirements.txt` |
| google-genai | Generation API client | Verify installed version against `requirements.txt` |
| python-dotenv | Local configuration | Verify installed version against `requirements.txt` |

**Supply-chain check:** Run `python -m pip freeze > installed-dependencies.txt` locally for an environment snapshot; review before committing. The exact installed package versions and transitive dependencies have not been independently verified here.

## Data flow and trust boundaries

1. Local Markdown files are ingested, chunked and embedded.
2. ChromaDB stores vectors and returns matching chunks with distances.
3. A local relevance gate decides whether generation may proceed.
4. Retrieved text and the user's question are sent to the configured external Gemini model for accepted requests.
5. Flask returns answer text and source filenames; the browser displays them as text.

**External disclosure:** Accepted questions and retrieved passages may leave the local machine for generation. The local embedding step does not require sending documents to Gemini.

## Controls and residual risks

- Environment-based API keys; do not commit `.env`.
- Question length and request body limits in Flask; check rate limits before public deployment.
- Output rendered with `textContent`, not `innerHTML`.
- Relevance gating reduces unsupported answers but is not a factuality guarantee.
- Source-name matching proves a cited filename was retrieved, **not** that every factual claim is supported.
- Prompt injection inside retrieved documents remains a risk; test before public deployment.
- Production controls still needed: HTTPS, request-rate limits, dependency scans, operational logging and access policies.

## Maintenance checklist

- [ ] Record deployed Gemini model ID and API version.
- [ ] Capture installed dependency versions and scan for vulnerabilities.
- [ ] Confirm corpus license and source integrity.
- [ ] Recalibrate threshold after changing corpus, chunking or embeddings.
- [ ] Update this inventory when dependencies or providers change.

[README](README.md) | [AI Bill of Materials](AI_BOM.md) | [Model Card](MODEL_CARD.md) | [Evaluation](EVALUATION.md)
