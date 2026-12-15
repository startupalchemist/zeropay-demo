# ZeroPay — payroll workflow controls

Demonstrate a synthetic gross-to-net workflow with explicit deduction checks. Educational only, not a tax engine.

## Portfolio context

This independent demonstration uses synthetic data. It illustrates solution design, business requirements and delivery controls. It is not a production deployment.

## Run

Requires Python 3.9 or later. No external dependencies.

```bash
python3 app.py
python3 -m unittest discover -s .
```

## Review notes

Read `app.py` for the decision logic and `test_app.py` for acceptance examples. Extend the workflow with authenticated integrations, audit storage and stakeholder review before considering production use.

See [WALKTHROUGH.md](WALKTHROUGH.md) for a client presentation, NotebookLM slide outline and optional AI integration setup.
