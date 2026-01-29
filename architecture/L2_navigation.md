# Layer 2: Navigation & Decision Logic

## Role
The **Navigation Layer** serves as the **Nexus** between the User Interface (Layer 1) and the Execution Tools (Layer 3). It ensures that user inputs are validated before execution and that outputs are formatted correctly for display.

## Responsibilities
1.  **Input Validation**:
    -   Ensure prompt length > 5 characters.
    -   Prevent empty submissions.
2.  **Tool Routing**:
    -   Route valid requests to `POST /generate` on the Local Python Proxy.
    -   Handle network errors (e.g., Python Backend offline).
3.  **State Management**:
    -   manage `loading`, `success`, and `error` states in the UI.
    -   Disable duplicate submissions while processing.
4.  **Response Parsing**:
    -   Receive raw JSON from the Tool Layer.
    -   Validate the JSON structure (Array of Test Cases).
    -   If invalid, trigger the "Raw Text Fallback" display.

## Logic Flow
```mermaid
graph TD
    A[User Input] -->|Click Generate| B{Valid?}
    B -->|No| C[Show Toast Error]
    B -->|Yes| D[Set Loading State]
    D --> E[Call POST /generate]
    E -->|Success| F{Is Valid JSON?}
    E -->|Fail| G[Show Network Error]
    F -->|Yes| H[Render Test Cards]
    F -->|No| I[Render Raw Text & Warning]
```
