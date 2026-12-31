# Model Card: The Unofficial Guide RAG System

[README](README.md) | [AI Bill of Materials](AI_BOM.md) | [Model Card](MODEL_CARD.md) | [Evaluation](EVALUATION.md)


## System identity

- **Name:** The Unofficial Guide
- **Type:** Retrieval-augmented question-answering system, not a newly trained foundation model.
- **Corpus:** `city_guides` (14 Markdown documents).
- **Embeddings:** `all-MiniLM-L6-v2` (384-dimensional vectors).
- **Generator:** Configured default `gemini-3.5-flash-lite`; runtime override through `AI201_MODEL` is possible and must be checked before claiming the deployed model.
- **Retriever:** ChromaDB cosine distance, top-k 5.
- **Relevance gate:** Best distance must be below 0.6132.

## Intended uses

Answer practical questions grounded in the provided city guides, such as transit frequency, visitor facilities, food areas and walking routes. Present source filenames and refuse clearly unsupported questions.

## Out-of-scope uses

Medical, legal or financial decisions; real-time transport or business hours; navigation safety; factual questions not documented in the corpus; confidential-document analysis without a separate privacy assessment.

## Architecture

`Markdown documents → section-aware chunks → local embeddings → ChromaDB retrieval → distance gate → grounded Gemini answer → Flask UI`

## Evaluation evidence

The user reported five in-corpus best distances: `0.2080, 0.3211, 0.4238, 0.3015, 0.2665` and five out-of-scope distances: `0.8026, 0.8881, 0.9753, 0.8350, 0.8365`. The midpoint cutoff was set to `0.6132`.

Two generated answers were checked: Marchwood trains every 40 minutes until 11pm, and Northgate as the recommended restaurant district. Both cited source filenames. One diesel-maintenance question was refused before model generation. This is a **small, non-independent test set**, not a general accuracy estimate.

See [Evaluation](EVALUATION.md) for criterion-by-criterion status and remaining checks.

## Limitations and failure modes

- Semantic similarity can retrieve relevant-looking but insufficient text.
- Threshold calibration on ten selected questions may not generalize.
- A generated answer can omit, misinterpret or invent details despite grounding instructions.
- Source citations are model-produced; filename validation alone does not validate claim-level evidence.
- Guides are static and may be outdated or fictional; do not treat them as live service information.
- Multi-part questions and prompt injection require additional testing.

## Safety and human oversight

Reject low-relevance questions; use only retrieved text for answers; show citations; treat generated responses as informational and subject to verification. Keep API keys server-side and avoid unsafe HTML rendering. Human review is recommended before relying on travel-critical details.

## Reproducibility

1. Build the `city_guides` index with `python app.py --corpus city_guides index`.
2. Run `python calibrate.py` to record retrieval distances.
3. Run `python -m unittest test_milestone4.py -v` if the regression test file has been added.
4. Run five in-corpus and five out-of-scope questions; record actual generated answers, citations and refusals.
5. Record the runtime model ID, dependency versions and evaluation date.

[README](README.md) | [AI Bill of Materials](AI_BOM.md) | [Model Card](MODEL_CARD.md) | [Evaluation](EVALUATION.md)
