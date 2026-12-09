# Production readiness review: the checklist as code

A production readiness checklist for an AI agent: which checks pass, which required ones block the launch, and
the share of the checklist that passes.

- `readiness.py`: `readiness_score`, `blocking` and `review`.
- `tests/test_readiness.py`: the checklist's rules as tests.

## Run it

```
pip install -r requirements.txt
pytest
```

Pinned to Python 3.12 and pytest 9.2.0; the code uses the standard library only.

Data as of 3 February 2027.
