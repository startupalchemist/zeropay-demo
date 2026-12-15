# Payroll workflow controls — walkthrough

## Business discovery

Which deductions are supplied by the payroll system, and who validates them?

## Architecture and workflow

The calculation validates synthetic amounts and subtracts deductions using decimal arithmetic.

## Two-minute presentation

1. Introduce the business problem and ask the discovery question above.
2. Run `python3 server.py` and use the request in SOLUTION.md.
3. Calculate net pay, then show rejection when deductions exceed gross pay.
4. Review the automated acceptance tests with `python3 -m unittest discover -s .`.
5. Explain the next milestone. Integrate a validated payroll engine and obtain independent compliance review.

## NotebookLM slide outline

1. Business problem and stakeholder question
2. Workflow and system boundary
3. Synthetic example and decision
4. Acceptance checks and limitations
5. Implementation next steps

## Optional AI integration

`ai_assist.py` sends a built-in synthetic case to a user-configured OpenAI-compatible endpoint to draft discovery questions. Set `AI_BASE_URL` (including the API version, such as `https://api.openai.com/v1`), `AI_MODEL`, and optionally `AI_API_KEY` in your environment, then run `python3 ai_assist.py`. This makes a network request to your configured provider and may incur charges. Review generated text before use. Keep keys out of source control.

This is an independent educational prototype. No client outcomes or production capabilities are claimed.
