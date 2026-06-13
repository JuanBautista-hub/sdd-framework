# Tasks: Context Summary

* *Change ID*: chg-20260613-context-summary
* *Status*: implementation-completed
* *Proposal path*: .spec-hub/proposals/12-context-summary.md
* *Target code paths*: ../.spec/context-summary.py, ../.spec/copilot-instructions.md, ../AGENTS.md, ../sdd_framework/generator.py

## Analysis
* [x] Identificar metadata a incluir: proyecto, session, proposals, changes, brief, arquitectura, templates, comandos
* [x] Diseñar formato compacto (~500-1000 tokens)

## Implementation
* [ ] Crear .spec/context-summary.py con parseo de .spec-hub/ y generación de markdown
* [ ] Agregar _context_summary_text() en generator.py + entry en _base_files()
* [ ] Actualizar copilot-instructions.md: priorizar lectura del summary
* [ ] Actualizar AGENTS.md: referenciar context-summary como lectura eficiente

## Validation
* [ ] python .spec/context-summary.py genera .spec/context-summary.md
* [ ] Output es ~500-1000 tokens (contar palabras * 1.3)
* [ ] python -m pytest pasa
* [ ] ng build pasa

## Deliverable
* .spec/context-summary.py funcional
* Summary generado automáticamente
* Documentación actualizada para priorizar su lectura
