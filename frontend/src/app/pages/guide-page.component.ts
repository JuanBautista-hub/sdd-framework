import { AfterViewInit, Component, ElementRef, ViewChild } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  standalone: true,
  imports: [RouterLink],
  template: `
    <section class="panel rounded-2xl border border-border bg-surface p-5 text-text">
      <div class="header mb-4 flex items-end justify-between gap-4 border-b border-border pb-3 max-[900px]:flex-col max-[900px]:items-start">
        <div>
          <h2 class="text-2xl font-semibold">Documentación del Framework</h2>
          <p class="muted text-sm text-muted">Guía del framework SDD, plantillas y estructura generada.</p>
        </div>
        <a class="back rounded-full border border-border bg-surface-2 px-3 py-2 text-sm text-text no-underline transition hover:border-accent hover:text-accent" routerLink="/create">Ir a generar</a>
      </div>

      <div class="docs-layout grid gap-5 lg:grid-cols-[220px_minmax(0,1fr)]">
        <aside class="side-nav sticky top-4">
          <div class="nav-card flex flex-col gap-2 border-l border-border pl-4">
            <strong class="mb-2 text-xs font-semibold uppercase tracking-wide text-text">On this page</strong>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#workflow">Flujo</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#templates">Plantillas</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#structure">Estructura</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#commands">Comandos</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#agents">Agents</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#files">Archivos clave</a>
          </div>
        </aside>

        <main class="doc-content">
          <section id="workflow" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Flujo</h3>
            <div class="mb-3 rounded-xl border border-border bg-surface-2 p-3">
              <div #diagramHost class="mermaid text-sm text-muted">{{ mermaidDiagram }}</div>
            </div>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><p class="m-0 text-sm leading-6 text-muted"><strong class="text-text">brief</strong> → brief inmutable del cliente, orden cronológico, prioridad por numeración alta</p></div>
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><p class="m-0 text-sm leading-6 text-muted"><strong class="text-text">product</strong> → visión, reglas, vertical slice y roadmap</p></div>
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><p class="m-0 text-sm leading-6 text-muted"><strong class="text-text">proposals→tasks→stable</strong> → propuesta → tareas → especificación estable</p></div>
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><p class="m-0 text-sm leading-6 text-muted"><strong class="text-text">implement→verify→commit</strong> → solo implementar si todo está alineado</p></div>
            </div>
          </section>

          <section id="templates" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Plantillas</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Blank</strong><p class="m-0 text-sm leading-6 text-muted">Esqueleto canónico SDD sin contenido demo.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Demo login</strong><p class="m-0 text-sm leading-6 text-muted">Auth MVP: login, roles, recuperación, propuesta y specs.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Demo console</strong><p class="m-0 text-sm leading-6 text-muted">App de terminal sin UI web. .NET 10 (Console) por defecto.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Demo existing</strong><p class="m-0 text-sm leading-6 text-muted">Inventario de proyectos heterogéneos, agnóstico a tecnología.</p></div>
            </div>
          </section>

          <section id="structure" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Estructura generada</h3>
            <p class="mb-3 text-sm text-muted">Árbol canónico del preset Demo login:</p>
            <div class="code-card overflow-auto rounded-xl border border-border bg-code-bg p-3">
              <pre>project/
  SddTemplate.vstemplate
  SDD-README.md
  agent-instructions.md
  .spec-hub/
    client-brief/    (descubrimiento, inmutable)
    business-rules/  (constitución, comandos, políticas, task-completion-rules)
    product/         (visión, reglas, módulos)
    proposals/       → tasks/ → stable/   (SDD cycle)
    architecture/    (planos técnicos)
    changes/         (audit trail)
  .ai-core/
    agents/          (pm-agent, backend-coder, frontend-coder)</pre>
            </div>
          </section>

          <section id="commands" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Comandos oficiales</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><code class="text-accent">/brief read</code> — lee brief en orden</div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><code class="text-accent">/brief expand</code> — agrega entrada nueva</div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><code class="text-accent">/proposal create</code> — redacta propuesta</div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><code class="text-accent">/task split</code> — convierte propuesta en tareas</div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><code class="text-accent">/stable update</code> — actualiza stable spec</div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><code class="text-accent">/module new</code> — crea módulo con checklist</div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><code class="text-accent">/implement</code> — implementa si todo alineado</div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><code class="text-accent">/verify</code> — ejecuta pruebas y valida</div>
            </div>
          </section>

          <section id="agents" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Agents base</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">pm-agent</strong><p class="m-0 text-sm leading-6 text-muted">Gobierna scope, orden de lectura, comandos y evita feature creep.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">backend-coder</strong><p class="m-0 text-sm leading-6 text-muted">Implementa backend con workflow y delta mínimo.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">frontend-coder</strong><p class="m-0 text-sm leading-6 text-muted">Implementa frontend con generadores y patrones.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><p class="m-0 text-sm leading-6 text-muted">Todos los agents DEBEN leer primero <code class="text-accent">SDD-README.md</code>, <code class="text-accent">agent-instructions.md</code>, <code class="text-accent">context-summary.md</code> y <code class="text-accent">current-session.md</code>. Antes de implementar, ejecutar <code class="text-accent">check-pre-implement.py</code>.</p></div>
            </div>
          </section>

          <section id="files" class="section pb-5">
            <h3 class="mb-3 text-xl font-semibold">Archivos clave</h3>
            <p class="mb-3 text-sm text-muted">Archivos más importantes del proyecto generado. Cada entrada indica si debería moverse según su ubicación actual.</p>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text">
                <code class="text-accent">agent-instructions.md</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> reglas globales obligatorias para todo agente.<br><strong class="text-text">Ubicación:</strong> raíz del proyecto.<br><strong class="text-text">¿Mover?</strong> No — debe estar visible y ser el primer archivo que lea un agente nuevo.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text">
                <code class="text-accent">SDD-README.md</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> source of truth principal.<br><strong class="text-text">¿Mover?</strong> No — la raíz es su lugar canónico.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text">
                <code class="text-accent">context-summary.md</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> resumen token-eficiente del estado del proyecto (~180 tokens).<br><strong class="text-text">¿Mover?</strong> Opcional — podría ir a <code class="text-accent">.spec-hub/</code>, pero la raíz ahorra un nivel de navegación.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text">
                <code class="text-accent">current-session.md</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> handoff entre sesiones de agente.<br><strong class="text-text">¿Mover?</strong> Opcional — mismo caso que context-summary.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text">
                <code class="text-accent">framework-constitution.md</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> constitución de ejecución con stop conditions y checklist.<br><strong class="text-text">Ubicación:</strong> <code class="text-accent">.spec-hub/business-rules/</code>.<br><strong class="text-text">¿Mover?</strong> No — ubicación correcta dentro de reglas de negocio.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text">
                <code class="text-accent">framework-commands.md</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> comandos oficiales con contrato de uso.<br><strong class="text-text">¿Mover?</strong> No — mismo directorio que la constitución.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text">
                <code class="text-accent">task-completion-rules.md</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> reglas de finalización y marcado automático de tareas.<br><strong class="text-text">Ubicación:</strong> <code class="text-accent">.spec-hub/business-rules/</code>.<br><strong class="text-text">¿Mover?</strong> No — ya está corregido; son reglas de proceso, no config de agente.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text">
                <code class="text-accent">check-pre-implement.py</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> valida orden SDD (proposal→tasks→stable) antes de implementar.<br><strong class="text-text">Ubicación:</strong> <code class="text-accent">.spec/</code>.<br><strong class="text-text">¿Mover?</strong> No — es un script de validación, no pertenece a .spec-hub.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2">
                <code class="text-accent">.spec-hub/client-brief/</code>, <code class="text-accent">proposals/</code>, <code class="text-accent">tasks/</code>, <code class="text-accent">stable/</code>, <code class="text-accent">architecture/</code>, <code class="text-accent">changes/</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> núcleo del ciclo SDD. Cada carpeta tiene un propósito específico e inamovible.<br><strong class="text-text">¿Mover?</strong> No — la estructura <code class="text-accent">.spec-hub/</code> es el contrato del framework.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2">
                <code class="text-accent">.ai-core/agents/pm-agent.md</code>, <code class="text-accent">backend-coder.md</code>, <code class="text-accent">frontend-coder.md</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> agentes operativos del framework.<br><strong class="text-text">¿Mover?</strong> No — <code class="text-accent">.ai-core/agents/</code> es su lugar natural.</p>
              </div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2">
                <code class="text-accent">SddTemplate.vstemplate</code>
                <p class="m-0 mt-1 text-xs leading-5 text-muted"><strong class="text-text">Rol:</strong> marca el proyecto como plantilla SDD para el generador y workspace.<br><strong class="text-text">¿Mover?</strong> Opcional — la raíz está bien, pero podría ir a <code class="text-accent">.spec/</code> para reducir ruido en la raíz.</p>
              </div>
            </div>
          </section>
        </main>
      </div>
    </section>
  `,
})
export class GuidePageComponent implements AfterViewInit {
  @ViewChild('diagramHost', { static: true }) diagramHost!: ElementRef<HTMLElement>;
  mermaidDiagram = `graph TD
  A[Client Brief] --> B[Product Scope]
  B --> C[Proposals]
  C --> D[Tasks]
  D --> E[Stable Spec]
  E --> F[Implementation]
  F --> G[Verification]
  G --> H[Commit]`;

  async ngAfterViewInit(): Promise<void> {
    const mermaid = await import('mermaid');
    mermaid.default.initialize({ startOnLoad: false, theme: 'neutral' });
    await mermaid.default.run({ nodes: [this.diagramHost.nativeElement] });
  }
}
