# Change Record: CHG-20260613-mermaid-diagrams

- **Change ID**: `chg-20260613-mermaid-diagrams`
- **Status**: `committed`
- **Date**: 2026-06-13
- **Author**: Agent (opencode)

## Description

Add Mermaid diagram inline rendering inside MarkdownPreviewComponent. When the GFM parser encounters a fenced code block with language `mermaid`, it outputs `<div class="mermaid">` instead of `<pre><code>`. The preview component dynamically imports `mermaid` and calls `mermaid.run()` after DOM updates.

## Affected modules

| Module | Change |
|--------|--------|
| `frontend/src/app/shared/markdown-parser.ts` | Added `codeLang === 'mermaid'` branch that emits raw content inside `<div class="mermaid">` (no HTML escaping) |
| `frontend/src/app/shared/markdown-preview.component.ts` | Added `AfterViewChecked`, `ngAfterViewChecked` triggers dynamic `import('mermaid')` and `mermaid.run()` on `.mermaid` elements after content render |

## Spec coverage

- FE-08 in `.spec/.spec-hub/stable/04-frontend-workspace.md`

## Tests

- `ng build` succeeds (0 errors, pre-existing warnings from mermaid CJS deps only)
- `pytest` 31/31 passes (backend unaffected)

## Verification

- Mermaid diagrams render inline when markdown contains ` ```mermaid ` blocks
- Non-mermaid code fences unchanged (still `<pre><code>`)
- Content change re-triggers `mermaid.run()`
- Mermaid is lazy-loaded only when a diagram is present in the preview
