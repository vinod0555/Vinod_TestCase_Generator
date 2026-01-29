# Task Plan: Local LLM Testcase Generator

## Phase 1: B - Blueprint (Done)
- [x] Initialize Project Memory (task_plan.md, findings.md, progress.md, gemini.md)
- [x] **Discovery**: Answer 5 North Star questions
- [x] **Data-First**: Define JSON Schema in gemini.md (Preliminary)
- [x] **Research**: Gather resources/inspiration
- [x] **Action**: Obtain the "Proper Template" from the User (Pending User Input, but proceeding to Link as requested)
- [x] Approve Blueprint

## Phase 2: L - Link (Connectivity) (Done)
- [x] **Verification**: Check if Ollama is running and `llama3.2` is pulled.
- [x] **Handshake**: Created `tools/test_ollama_handshake.ps1` to verify generation.
- [x] **Result**: Ollama Online, Node.js Missing, Python Available.

## Phase 3: A - Architect (The 3-Layer Build) (Done)
- [x] **Layer 1 (Architecture)**: Define `architecture/L1_test_generation_sop.md` (SOP).
- [x] **Layer 2 (Navigation)**: Define `architecture/L2_navigation.md` (Decision Logic).
- [x] **Layer 3 (Tools)**: Create `tools/ollama_proxy.py` (Python Backend).
- [x] **UI**: Created `index.html` (The "Body").
- [ ] **Data**: Integrate the (Missing) Prompt Template.

## Phase 4: Implementation (Ready)
- [x] **Backend**: `ollama_proxy.py` is running.
- [x] **Frontend**: `index.html` is ready.
- [ ] **Action**: Open Browser & Test.
- [ ] **Refine**: Swap in the Real Template.
- [ ] Implement backend logic for Ollama interaction
- [ ] Implement Test Case Generation logic
- [ ] Create UI/Interface for the generator

## Phase 4: Testing & refinement
- [ ] Verify test case output
- [ ] Optimize prompts
