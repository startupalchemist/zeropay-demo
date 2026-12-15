# Solution brief

## Business scenario

An operator checks a sample payroll calculation. Amounts are synthetic and do not implement tax withholding.

## Workflow

Gross amount + deductions → validation → net amount

## Acceptance criteria

- The evaluation endpoint accepts a JSON request and returns a decision or calculated result.
- Invalid input returns HTTP 400.
- Business logic is isolated in app.py and covered by unit tests.

## Local API demonstration

Run `python3 server.py`, then in another terminal run

```bash
curl -X POST http://127.0.0.1:8080/evaluate -H 'Content-Type: application/json' -d '{"gross":2500,"deductions":[400,100]}'
```

## Delivery considerations

This local demonstration has no authentication or persistent storage. Production implementation would require access controls, audit logging, integration tests and stakeholder acceptance.
