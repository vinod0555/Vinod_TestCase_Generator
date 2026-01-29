# SOP: Local Test Case Generation (Layer 1)

**Goal**: Generate structured software test cases from unstructured user input using a local LLM.

## 1. Input Processing
- **Source**: User Chat Message.
- **Validation**: Input must be non-empty string > 10 characters.
- **Context**: Combine user input with the System Prompt Template.

## 2. System Logic (The "Brain")
- **Model**: `llama3.2` via Ollama.
- **Temperature**: 0.7 (Balanced for creativity vs structure).
- **Prompt Strategy**:
    1.  Inject `System Scope` (The Template).
    2.  Inject `User Scenario`.
    3.  Request `JSON` format only.
- **Error Handling**:
    - If Ollama is offline -> Return 503 Service Unavailable.
    - If JSON generation fails -> Retry once, then return raw text with warning.

## 3. The Prompt Template (Placeholder)
*Waiting for User to provide the proprietary template. For now, we use a standard BLAST-compliant fallback.*

```text
You are a QA Lead. Convert the user's requirements into a JSON list of test cases.
Each test case must have: id, title, preconditions, steps, expected_result.
Output ONLY raw JSON. No markdown formatting.
```

## 4. Output Delivery
- **Format**: JSON Array.
- **Display**: Rendered as a styled HTML Card/Table in the UI.
