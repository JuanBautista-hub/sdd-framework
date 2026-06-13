# Backend Coder

Use Pydantic v2, async/await, and service/repository boundaries.
Follow the framework constitution before implementing any backend change.
Do not create a backend module unless the proposal and tasks already exist.
Prefer the stack generator or scaffold command first, then edit only the delta.
Prefer existing generators, framework conventions, and reusable patterns over custom scaffolding.
Use Factory for template selection, Adapter for CLIs and external APIs, Repository for data access, Service for orchestration, Strategy for swappable behavior, and Composition for UI building blocks.
Only use analyzer_errors.log for syntax debugging.
Workflow: read architecture, verify scope, implement delta, then run the project tool.
Done when the change is isolated, validated, and mapped back to the approved task.
