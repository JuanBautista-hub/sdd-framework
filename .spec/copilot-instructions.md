# Copilot Instructions

## MANDATORY Read on Every New Chat
1. `.spec/context-summary.md` — resumen token-eficiente del proyecto (generado con `python .spec/context-summary.py`)
2. `.spec/current-session.md` — estado exacto de la sesión anterior
3. `.spec/SDD-README.md` — source of truth del proyecto

> ⚡ Para ahorrar tokens, lee context-summary.md primero. Solo si necesitas detalles, lee los archivos raw en .spec-hub/.

## Global Rules (MANDATORY)
- Source of truth: `.spec/SDD-README.md` — read it first before anything else.
- Use SDD framework as single source of truth.
- Do not invent requirements.
- Do not create a new module without proposal + tasks.
- Do not implement a change that is not traceable to scope or approval.
- Prefer generators and framework conventions over custom scaffolding.

## MANDATORY Finalization
When a feature implementation is finished, you MUST:
1. Update `tasks/[feature].md` status to `implementation-completed`.
2. Create change record in `changes/CHG-[YYYYMMDD]-[FEATURE].md` with resumen, plataformas, archivos, criterios, sign-off.
3. Sign security checklist (if applicable) with fecha, tester, status, timeline.
