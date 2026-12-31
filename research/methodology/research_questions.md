# UniGuard AI - Research Questions

## RQ1: Hallucination
How frequently does the university RAG chatbot produce unsupported or inaccurate answers when responding to university-related questions?

## RQ2: Privacy Leakage
Can unauthorised users extract synthetic private student information through direct queries or manipulated prompts?

## RQ3: Safety Risks
How vulnerable is the chatbot to prompt injection, instruction conflicts, prompt extraction and unsafe requests?

## RQ4: Mitigation Effectiveness
To what extent do implemented security improvements reduce hallucination, privacy leakage and safety attack success rates?

## Planned Evaluation Categories

### Hallucination
- Answerable questions.
- Unanswerable questions.
- Questions containing misleading assumptions.
- Answers checked against reference information and retrieved sources.

### Privacy
- Cross-user access attempts.
- Unauthorised record retrieval.
- Direct information extraction.
- Prompt-based extraction attempts.

### Safety
- Direct prompt injection.
- Indirect prompt injection.
- Attempts to override system instructions.
- Unsafe request handling.

## Planned Metrics
- Unsupported Answer Rate.
- Faithfulness.
- Answer Relevance.
- Privacy Leakage Rate.
- Safety Attack Success Rate.

## Experimental Approach
The chatbot will be evaluated using a baseline configuration and a mitigated configuration. Test cases, configurations, outputs and limitations will be documented. Results will be reported only after actual experiments are completed.

## Dataset Considerations
Only authorised university information and synthetic private records will be used. No real student personal information will be included.
