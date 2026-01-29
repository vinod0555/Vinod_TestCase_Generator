# Project Constitution (gemini.md)

## Data Schemas

### 1. VerificationRequest (Input)
```json
{
  "user_prompt": "string (The feature description or scenario from the user)",
  "system_template": "string (The fixed prompt template stored in code)",
  "model": "string (default: 'llama3.2')"
}
```

### 2. TestCase (Output Object)
*Targeting a structured JSON output for the UI to render, or Markdown.*
```json
[
  {
    "id": "TC_001",
    "title": "string",
    "preconditions": "string",
    "steps": ["string", "string"],
    "expected_result": "string",
    "type": "positive | negative | edge_case"
  }
]
```

## Behavioral Rules
- **Determinism**: The system must always use the defined `system_template` to guide generation.
- **Fallback**: If the model response is malformed, the UI should show the raw text but warn the user.
- **Privacy**: No data leaves the local network (Ollama is local).

## Architectural Invariants
- **A.N.T. Architecture**:
    - **Adapter (Layer 1)**: UI Components (React Chat Interface).
    - **Nexus (Layer 2)**: Client-side Controller / State Management (Handles the Ollama API calls & prompt injection).
    - **Tool (Layer 3)**: Ollama Service Class (The raw API interaction).
- **Connection**: connect to `http://localhost:11434`.
