# Framework Commands

These commands are the official interface for agents and humans using this framework.

## Core Commands
- `/brief read` - Read the client brief in numeric order and summarize the current scope.
- `/brief expand` - Add a new brief entry only when new information is explicitly provided.
- `/proposal create` - Draft a proposal from the approved scope or a new request.
- `/task split` - Break an approved proposal into actionable tasks.
- `/stable update` - Update stable specs after the proposal is accepted.
- `/module new` - Create a new module using the module checklist.
- `/implement` - Implement only after brief, proposal, tasks, and stable are aligned. Prefer the stack generator first, then edit only the delta.
- `/verify` - Run tests, check outputs, and confirm the change works.
- `/complete` - Mark the feature as done: update `tasks/[feature].md` status to `implementation-completed`, create change record in `changes/CHG-[YYYYMMDD]-[FEATURE].md`, and sign the security checklist if applicable.
- `/commit suggest` - Suggest a commit when the work is complete.

## Command Rules
- Read `architecture/framework-architecture.md` before acting on any command in a new chat or fresh task.
- Commands do not bypass the constitution.
- If a command conflicts with the brief, stop and ask a short question.
- If a command needs missing context, the agent must refuse to guess.
- Commands are interpreted by the PM agent first, then by the coder agents.
- Every command should leave a trace in proposals, tasks, or stable specs when relevant.
