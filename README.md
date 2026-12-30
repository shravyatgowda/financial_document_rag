# Financial document retrieval

Compares fixed-size chunking with table-row chunking, using BM25 written in plain Python.

## Run

    python src/make_data.py
    python src/rag.py

## Results

| Chunking | recall@5 (40 questions) |
|---|---|
| Fixed size with overlap | 100.0% |
| Structure-aware | 100.0% |

## Limitations

The data is synthetic, small and very regular, so these scores do not predict performance on real filings.
There is no LLM answer step, vector store or reranker yet.

Built with AI assistance.
