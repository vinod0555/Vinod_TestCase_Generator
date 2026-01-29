# Research & Findings

## [Date] Initial Research: Local Test Case Generation with Ollama
- **Goal**: Create a local LLM Testcase generator.
- **Key Resources**:
    - **Community Projects**: 
        - [medium.com] Intelligent Test Case Generator (Node.js, Express, Ollama). Can digest Jira/Figma inputs.
        - [dzone.com] Java Unit Test Generator (Spring Boot, SpringAI, Ollama).
    - **Libraries**:
        - `ollama` (official JS/Python libraries).
- **Potential Architecture Patterns**:
    - **Backend**: Node.js/Express or Python/FastAPI seems standard.
    - **UI**: React or simple HTML/JS (User requested "create a UI chat").
    - **Integration**: Ollama running locally on default port (11434).

## Discovery Answers
- **North Star**: Local LLM Testcase generator (Llama 3.2) taking user input + stored template -> Test Cases.
- **Integrations**: Ollama (Llama 3.2).
- **Source of Truth**: User Input + Internal Template.
- **Delivery Payload**: Web UI Chat Interface.
- **Behavioral Rules**: Strict Input -> Output generation based on the template.

## Constraints & Requirements (From Discovery)
- **Model**: `llama3.2`.
- **Protocol**: BLAST.
- **Structure**: A.N.T. 3-Layer.
- **Tech Stack**: 
    - **Frontend**: Vanilla HTML/JS + CSS (Premium Design). *Reason: Node.js/NPM not available.*
    - **Backend**: None (Direct Browser -> Ollama). *Warning: CORS may be an issue if not configured, otherwise might need Python if available.*
    - **Model**: `llama3.2` (Verified).
