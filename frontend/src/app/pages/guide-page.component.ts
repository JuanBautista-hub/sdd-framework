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
          <p class="muted text-sm text-muted">Guía completa del framework SDD, sus plantillas, rutas y estructura generada.</p>
        </div>
        <a class="back rounded-full border border-border bg-surface-2 px-3 py-2 text-sm text-text no-underline transition hover:border-accent hover:text-accent" routerLink="/create">Ir a generar</a>
      </div>

      <div class="docs-layout grid gap-5 lg:grid-cols-[220px_minmax(0,1fr)]">
        <aside class="side-nav sticky top-4">
          <div class="nav-card flex flex-col gap-2 border-l border-border pl-4">
            <strong class="mb-2 text-xs font-semibold uppercase tracking-wide text-text">On this page</strong>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#why">Por qué usarlo</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#what-it-is">Qué es</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#workflow">Flujo</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#templates">Plantillas</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#structure">Estructura generada</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#routes">Rutas de la UI</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#rules">Reglas del framework</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#commands">Comandos oficiales</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#opencode">Uso con OpenCode</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#framework-architecture">Arquitectura global</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#demo-architecture">Arquitectura demo</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#design-patterns">Patrones de diseño</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#agents">Agents</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#folders">Referencia de carpetas</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#files">Archivos</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#demo-login">Preset Demo login</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#demo-console">Preset Demo console</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#demo-existing">Preset Demo existing projects</a>
            <a class="text-sm text-muted no-underline transition hover:text-accent" href="#troubleshooting">Problemas comunes</a>
          </div>
        </aside>

        <main class="doc-content">
          <section id="why" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Por qué usar este framework</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Trazabilidad</strong><p class="m-0 text-sm leading-6 text-muted">Separa descubrimiento, definición de producto, propuestas, tareas y especificación estable para entender por qué existe cada decisión.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Control de alcance</strong><p class="m-0 text-sm leading-6 text-muted">El client brief inmutable y las reglas del PM reducen el feature creep y ordenan las aclaraciones tardías por prioridad de negocio.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Presets reutilizables</strong><p class="m-0 text-sm leading-6 text-muted">Blank es para iniciar limpio. Demo login es para proyectos auth-first. Demo existing projects es para inventarios agnósticos a la tecnología. Los tres los genera el framework, no se copian desde una carpeta de ejemplo.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Primero vertical slice</strong><p class="m-0 text-sm leading-6 text-muted">La estructura obliga a definir una sola entrega útil de punta a punta antes de expandir módulos.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Herramientas integradas</strong><p class="m-0 text-sm leading-6 text-muted">El PM agent, los prompts de coder y el editor de workspace vienen incluidos para alinear especificación y ejecución.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Arranque rápido</strong><p class="m-0 text-sm leading-6 text-muted">Los proyectos nuevos arrancan con un contrato de carpetas conocido, reglas documentadas y una UI que explica cómo usarlo.</p></div>
            </div>
          </section>

          <section id="what-it-is" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Qué es</h3>
            <p class="text-sm text-muted">Este framework genera un workspace de Spec-Driven Development con árbol documental canónico, editor de workspace y un flujo de generación basado en plantillas.</p>
            <div class="grid gap-3 md:grid-cols-4">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Blank template</strong><p class="m-0 text-sm leading-6 text-muted">Crea el esqueleto canónico para un proyecto nuevo.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Demo login template</strong><p class="m-0 text-sm leading-6 text-muted">Crea el ejemplo auth-first con login, roles, bloqueo, recuperación, proposal, tasks y stable spec.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Workspace</strong><p class="m-0 text-sm leading-6 text-muted">Permite inspeccionar y editar archivos Markdown generados con vista previa.</p></div>
            </div>
          </section>

          <section id="workflow" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Flujo</h3>
            <div class="mb-3 rounded-xl border border-border bg-surface-2 p-3">
              <div #diagramHost class="mermaid text-sm text-muted">{{ mermaidDiagram }}</div>
            </div>
            <div class="grid gap-3">
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><span class="inline-flex h-6 min-w-6 items-center justify-center rounded-full bg-accent-soft text-xs font-bold text-accent">1</span><p class="m-0 text-sm leading-6 text-muted">Abre <code class="text-accent">/create</code> y elige una plantilla.</p></div>
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><span class="inline-flex h-6 min-w-6 items-center justify-center rounded-full bg-accent-soft text-xs font-bold text-accent">2</span><p class="m-0 text-sm leading-6 text-muted">Genera un ZIP o un workspace local.</p></div>
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><span class="inline-flex h-6 min-w-6 items-center justify-center rounded-full bg-accent-soft text-xs font-bold text-accent">3</span><p class="m-0 text-sm leading-6 text-muted">Revisa primero <code class="text-accent">client-brief/</code> y <code class="text-accent">product/</code>.</p></div>
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><span class="inline-flex h-6 min-w-6 items-center justify-center rounded-full bg-accent-soft text-xs font-bold text-accent">4</span><p class="m-0 text-sm leading-6 text-muted">Refina <code class="text-accent">proposals/</code>, <code class="text-accent">tasks/</code> y <code class="text-accent">stable/</code>.</p></div>
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><span class="inline-flex h-6 min-w-6 items-center justify-center rounded-full bg-accent-soft text-xs font-bold text-accent">5</span><p class="m-0 text-sm leading-6 text-muted">Usa <code class="text-accent">/workspace</code> para editar Markdown y persistir cambios.</p></div>
            </div>
          </section>

          <section id="templates" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Plantillas</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Blank template</strong><p class="m-0 text-sm leading-6 text-muted">Esqueleto mínimo para cualquier proyecto. Úsalo cuando quieras partir de la estructura canónica SDD y construir el descubrimiento/especificación desde cero.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Demo login template</strong><p class="m-0 text-sm leading-6 text-muted">Preset interno de autenticación generado por el framework. Incluye el ejemplo completo de login: client brief, meeting minutes, visión, reglas, módulo de usuarios, proposal, tasks, stable spec y arquitectura.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Demo console template</strong><p class="m-0 text-sm leading-6 text-muted">Preset terminal-first sin UI web. Genera una app de consola con comandos, ayuda, persistencia local y un entrypoint simple. Por defecto usa .NET 10 (Console).</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Demo existing projects template</strong><p class="m-0 text-sm leading-6 text-muted">Preset agnóstico a la tecnología para inventariar proyectos existentes, clasificar su estado, priorizar riesgos y registrar propietarios sin asumir un stack único.</p></div>
            </div>
          </section>

          <section id="structure" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Estructura generada</h3>
            <p class="mb-3 text-sm text-muted">El árbol exacto cambia según el preset. El ejemplo siguiente muestra la estructura del preset Demo login.</p>
            <div class="code-card overflow-auto rounded-xl border border-border bg-code-bg p-3">
              <pre>project/
  SddTemplate.vstemplate
  SDD-README.md
  .spec-hub/
    client-brief/
      01_original_scope.md
      02_meeting_minutes.md
    business-rules/
      global-policies.md
    product/
      vision-scope.md
      business-rules.md
      architecture-minimum.md
      vertical-slice.md
      roadmap.md
      modules/01_user_management/
        product-vision.md
        business-rules.md
        user-flows.md
    proposals/
      auth-mvp.md
    tasks/
      auth-mvp.md
    stable/
      auth-mvp.md
    architecture/
      auth-mvp-architecture.md
  .ai-core/
    pm-agent.md
    backend-coder.md
    frontend-coder.md</pre>
            </div>
          </section>

          <section id="routes" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Rutas de la UI</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/</code></strong><p class="m-0 text-sm leading-6 text-muted">Dashboard principal.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/create</code></strong><p class="m-0 text-sm leading-6 text-muted">Generador de proyectos.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/guide</code></strong><p class="m-0 text-sm leading-6 text-muted">Documentación del framework.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/open</code></strong><p class="m-0 text-sm leading-6 text-muted">Abre un workspace existente por ruta.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/workspace</code></strong><p class="m-0 text-sm leading-6 text-muted">Editor y vista previa de Markdown.</p></div>
            </div>
          </section>

          <section id="rules" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Reglas del framework</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Client brief</strong><p class="m-0 text-sm leading-6 text-muted">Historial cronológico inmutable. Se lee en orden y las aclaraciones posteriores tienen mayor prioridad de negocio.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">PM agent</strong><p class="m-0 text-sm leading-6 text-muted">Controla el scope drift, sugiere commit cuando el trabajo está terminado y bloquea lo que quede fuera del flujo documentado.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Blank vs demo</strong><p class="m-0 text-sm leading-6 text-muted">Blank es el esqueleto limpio. Demo login es el ejemplo canónico de autenticación generado por el propio framework.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Consola</strong><p class="m-0 text-sm leading-6 text-muted">Demo console es un preset sin navegador, pensado para terminal y comandos simples. Por defecto arranca en .NET 10 (Console).</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Proyectos existentes</strong><p class="m-0 text-sm leading-6 text-muted">Demo existing projects modela una cartera real de sistemas heterogéneos. Sirve para inventario, priorización y modernización sin encerrar el demo en una sola tecnología.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Flujo de especificación</strong><p class="m-0 text-sm leading-6 text-muted">El descubrimiento va a <code class="text-accent">client-brief/</code>, la definición de producto a <code class="text-accent">product/</code> y la ejecución a <code class="text-accent">tasks/</code>.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Constitución del framework</strong><p class="m-0 text-sm leading-6 text-muted"><code class="text-accent">framework-constitution.md</code> define el orden de lectura, los stop conditions y el checklist para módulos y cambios.</p></div>
            </div>
          </section>

          <section id="commands" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Comandos oficiales</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/brief read</code></strong><p class="m-0 text-sm leading-6 text-muted">Lee el brief en orden y resume el alcance actual.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/brief expand</code></strong><p class="m-0 text-sm leading-6 text-muted">Agrega una entrada nueva al brief solo con información explícita.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/proposal create</code></strong><p class="m-0 text-sm leading-6 text-muted">Redacta una propuesta desde el alcance aprobado o una solicitud nueva.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/task split</code></strong><p class="m-0 text-sm leading-6 text-muted">Convierte una propuesta aprobada en tareas accionables.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/stable update</code></strong><p class="m-0 text-sm leading-6 text-muted">Actualiza stable specs cuando la propuesta ya fue aceptada.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/module new</code></strong><p class="m-0 text-sm leading-6 text-muted">Crea un módulo nuevo usando el checklist completo.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/implement</code></strong><p class="m-0 text-sm leading-6 text-muted">Implementa solo cuando brief, proposal, tasks y stable están alineados. Primero ejecuta el generador del stack y luego edita solo el delta.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/verify</code></strong><p class="m-0 text-sm leading-6 text-muted">Ejecuta pruebas y valida el resultado final.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/commit suggest</code></strong><p class="m-0 text-sm leading-6 text-muted">Sugiere commit cuando el trabajo ya está terminado.</p></div>
            </div>
          </section>

          <section id="opencode" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Uso con OpenCode</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Cómo probarlo</strong><p class="m-0 text-sm leading-6 text-muted">Abre el workspace en OpenCode, pega el prompt corto y ejecuta un comando oficial como <code class="text-accent">/proposal create</code> o <code class="text-accent">/module new</code>.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Prompt corto</strong><pre class="m-0 overflow-auto whitespace-pre-wrap text-xs leading-6 text-muted">Usa este framework como fuente de verdad. Lee la constitución, los comandos, el client brief y las reglas antes de tocar código. No inventes requisitos, no crees módulos sin proposal + tasks, y si falta contexto, para y pregunta una sola cosa. Si el trabajo está listo, sugiere commit. Comandos oficiales: /brief read, /brief expand, /proposal create, /task split, /stable update, /module new, /implement, /verify, /commit suggest.</pre></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Prompt base</strong><pre class="m-0 overflow-auto whitespace-pre-wrap text-xs leading-6 text-muted">Usa este framework como fuente de verdad.

Orden obligatorio:
1. Lee <code>.spec-hub/business-rules/framework-constitution.md</code>
2. Lee <code>.spec-hub/business-rules/framework-commands.md</code>
3. Lee <code>.spec-hub/client-brief/</code> en orden numérico
4. Lee <code>.spec-hub/business-rules/global-policies.md</code>
5. Lee <code>.spec-hub/product/</code>
6. Lee <code>.spec-hub/proposals/</code>, <code>.spec-hub/tasks/</code>, <code>.spec-hub/stable/</code>

Reglas:
- No inventes requisitos.
- No crees módulos sin <code>proposal</code> + <code>tasks</code>.
- No toques <code>stable</code> sin validación.
- Si falta contexto, detente y pregunta una sola cosa.
- Si el trabajo ya está listo, sugiere commit.

Comandos oficiales:
- <code>/brief read</code>
- <code>/brief expand</code>
- <code>/proposal create</code>
- <code>/task split</code>
- <code>/stable update</code>
- <code>/module new</code>
- <code>/implement</code>
- <code>/verify</code>
- <code>/commit suggest</code></pre></div>
            </div>
          </section>

          <section id="framework-architecture" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Arquitectura global</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Framework Architecture</strong><p class="m-0 text-sm leading-6 text-muted">Es el contrato base de arquitectura para todos los proyectos generados. Los demos específicos solo lo extienden.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Presentation</strong><p class="m-0 text-sm leading-6 text-muted">Web, consola u otras variantes de UI.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Application</strong><p class="m-0 text-sm leading-6 text-muted">Casos de uso, comandos y orquestación.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Domain</strong><p class="m-0 text-sm leading-6 text-muted">Reglas de negocio e invariantes.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Infrastructure</strong><p class="m-0 text-sm leading-6 text-muted">Persistencia, adaptadores y runtime glue.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Regla</strong><p class="m-0 text-sm leading-6 text-muted">Usa generadores y patrones antes de inventar scaffolding manual. Mantén la arquitectura global como fuente de verdad.</p></div>
            </div>
          </section>

          <section id="demo-architecture" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Arquitectura demo</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Demo.Project</strong><p class="m-0 text-sm leading-6 text-muted">El preset demo usa FastAPI en backend y SolidJS como frontend por defecto. Tailwind, Mermaid y localStorage completan el paquete base.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Stack técnico</strong><p class="m-0 text-sm leading-6 text-muted">Backend: FastAPI y Pydantic. Frontend: SolidJS por defecto, con Angular o React como variantes del framework. UI: Tailwind CSS. Diagramas: Mermaid.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Base de datos</strong><p class="m-0 text-sm leading-6 text-muted">Producción: PostgreSQL. Desarrollo liviano: SQLite. ORM recomendado: SQLAlchemy o equivalente. Migraciones: estilo Alembic.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Tablas base</strong><p class="m-0 text-sm leading-6 text-muted"><code class="text-accent">users</code>, <code class="text-accent">password_reset_tokens</code>, <code class="text-accent">audit_logs</code>, <code class="text-accent">roles</code> y <code class="text-accent">sessions</code>.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Archivos demo</strong><p class="m-0 text-sm leading-6 text-muted"><code class="text-accent">.spec-hub/architecture/auth-mvp-architecture.md</code> describe la arquitectura mínima, <code class="text-accent">.spec-hub/architecture/database.md</code> fija el stack y las tablas base, y <code class="text-accent">.spec-hub/architecture/design-patterns.md</code> resume los patrones que se deben reutilizar.</p></div>
            </div>
          </section>

          <section id="design-patterns" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Patrones de diseño</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Regla base</strong><p class="m-0 text-sm leading-6 text-muted">Si existe un generador estándar, una convención del framework o un patrón conocido, úsalo antes de inventar una solución nueva.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Factory</strong><p class="m-0 text-sm leading-6 text-muted">Elige generadores o plantillas por stack sin lógica dispersa.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Adapter</strong><p class="m-0 text-sm leading-6 text-muted">Encapsula CLIs y APIs externas detrás de una interfaz común.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Repository</strong><p class="m-0 text-sm leading-6 text-muted">Separa acceso a datos de componentes y controladores.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Service</strong><p class="m-0 text-sm leading-6 text-muted">Deja la orquestación en servicios, no en vistas.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Strategy / Composition</strong><p class="m-0 text-sm leading-6 text-muted">Cambia comportamiento por estrategia y construye UI por composición.</p></div>
            </div>
          </section>

          <section id="agents" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Agents base</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.ai-core/agents/pm-agent.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Gobierna el scope, el orden de lectura, el flujo de comandos y las preguntas de aclaración.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.ai-core/agents/backend-coder.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Implementa solo backend, con workflow, definición de hecho, delta mínimo y herramientas de verificación.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.ai-core/agents/frontend-coder.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Implementa solo frontend o consola, con workflow, definición de hecho, generators y delta mínimo.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Regla</strong><p class="m-0 text-sm leading-6 text-muted">Los agents son la capa operativa. La arquitectura global, la constitución y los comandos siguen siendo la fuente de verdad.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Texto obligatorio en todo agent</strong><p class="m-0 text-sm leading-6 text-muted">Cada agente debe incluir al inicio: <code class="text-accent">Source of truth: .spec/SDD-README.md — read it first before anything else.</code> seguido del bloque <code class="text-accent">## ⚠️ FRAMEWORK RULES (MANDATORY FOR ALL AGENTS)</code> con las reglas de lectura obligatoria: <code class="text-accent">.spec/.spec-hub/business-rules/framework-constitution.md</code>, Client brief, <code class="text-accent">copilot-instructions.md</code> (global rules + MANDATORY finalization) y <code class="text-accent">.spec/.ai-core/task-completion-rules.md</code> (automatic task marking).</p></div>
            </div>
          </section>

          <section id="folders" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Referencia de carpetas</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">client-brief/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda el historial crudo de descubrimiento del cliente en orden cronológico. Regla: inmutable y lectura secuencial. Aporta trazabilidad y control de alcance.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">business-rules/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda reglas de negocio globales que aplican en todo el sistema. Regla: constitucional, nunca anulable por un módulo. Aporta seguridad y gobierno compartidos.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">product/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda la especificación a nivel de producto. Regla: describe qué hace el producto antes de implementar. Aporta visión común y vertical slicing.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">product/modules/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda especificaciones por módulo como visión, reglas y flujos. Regla: cada módulo tiene su límite funcional. Aporta crecimiento modular sin construir todo de entrada.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">proposals/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda cambios propuestos antes de convertirse en trabajo de implementación. Regla: úsalo para solicitudes de cambio y propuestas de funcionalidad. Aporta captura y revisión de decisiones.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">tasks/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda tareas de ejecución derivadas de propuestas aprobadas. Regla: las tareas deben ser accionables y listas para implementar. Aporta checklist de entrega claro.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">architecture/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda diseño técnico y decisiones de arquitectura mínima. Regla: define entidades, APIs, pantallas y permisos aquí. Aporta el blueprint técnico.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">stable/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda especificaciones validadas. Regla: solo incluye lo ya acordado y estable. Aporta referencia base para implementación.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">changes/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda cambios aplicados e historial de evolución. Regla: conserva la traza de cambios. Aporta auditabilidad de actualizaciones implementadas.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">specs/</code></strong><p class="m-0 text-sm leading-6 text-muted">Reservada para artefactos de especificación y referencias compartidas. Regla: mantenerla limpia e intencional. Aporta un catálogo opcional de soporte.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.ai-core/</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda los agentes, prompts y configuraciones de herramientas del framework. Regla: esto gobierna el comportamiento del PM y los coders. Aporta inteligencia operativa.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Root files</strong><p class="m-0 text-sm leading-6 text-muted"><code class="text-accent">SddTemplate.vstemplate</code> identifica el proyecto y <code class="text-accent">SDD-README.md</code> resume el proyecto generado. Aporta identidad y orientación rápida.</p></div>
            </div>
          </section>

          <section id="files" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Archivos</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text md:col-span-2"><strong class="block mb-1 text-sm font-semibold text-text">Cómo leer esta lista</strong><p class="m-0 text-sm leading-6 text-muted">Cada fila indica la carpeta contenedora, el archivo y su función dentro del proyecto generado.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/</code> · <code class="text-accent">SddTemplate.vstemplate</code></strong><p class="m-0 text-sm leading-6 text-muted">Marca el proyecto como plantilla SDD y lo identifica para el generador y el workspace.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/</code> · <code class="text-accent">SDD-README.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Resume stack, plantilla, contrato de ejecución y arquitectura demo en un solo punto de entrada.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/</code> · <code class="text-accent">project.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda el resumen general del proyecto: nombre, stack y método de despliegue.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/client-brief/</code> · <code class="text-accent">01_original_scope.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Registra el brief original del cliente y el problema crudo inicial.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/client-brief/</code> · <code class="text-accent">02_meeting_minutes.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Guarda aclaraciones y reuniones posteriores al brief original.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/business-rules/</code> · <code class="text-accent">global-policies.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Define políticas globales y reglas no anulables para todo el sistema.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/business-rules/</code> · <code class="text-accent">framework-constitution.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Es la constitución de ejecución: lectura obligatoria, stop conditions y checklist de cambios.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/business-rules/</code> · <code class="text-accent">framework-commands.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Documenta los comandos oficiales y su contrato de uso.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/product/</code> · <code class="text-accent">vision-scope.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Describe la visión y el alcance del producto antes de implementar.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/product/</code> · <code class="text-accent">business-rules.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Define reglas de negocio del producto a nivel funcional.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/product/</code> · <code class="text-accent">architecture-minimum.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Resume la arquitectura mínima del producto cuando todavía no existe el detalle técnico.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/product/</code> · <code class="text-accent">vertical-slice.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Describe una entrega de punta a punta antes de expandir módulos.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/product/</code> · <code class="text-accent">roadmap.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Ordena el trabajo por fases: descubrimiento, slice vertical y expansión modular.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/product/modules/01_user_management/</code> · <code class="text-accent">product-vision.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Define la visión del módulo de usuarios e identidades.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/product/modules/01_user_management/</code> · <code class="text-accent">business-rules.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Documenta las reglas locales del módulo de usuarios.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/product/modules/01_user_management/</code> · <code class="text-accent">user-flows.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Describe los flujos de usuario del módulo de usuarios.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/proposals/</code> · <code class="text-accent">auth-mvp.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Propuesta demo para el caso de login y autenticación.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/tasks/</code> · <code class="text-accent">auth-mvp.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Desglosa el trabajo ejecutable del demo de autenticación.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/stable/</code> · <code class="text-accent">auth-mvp.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Especificación estable del demo de autenticación, lista para implementar.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/architecture/</code> · <code class="text-accent">framework-architecture.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Arquitectura global del framework que todos los demos extienden.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/architecture/</code> · <code class="text-accent">database.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Define motor de base de datos, ORM y tablas base sugeridas.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec-hub/architecture/</code> · <code class="text-accent">design-patterns.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Enumera los patrones que el framework debe reutilizar primero.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.ai-core/</code> · <code class="text-accent">pm-agent.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Controla el flujo de decisiones, el scope drift y el orden de lectura.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.ai-core/</code> · <code class="text-accent">backend-coder.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Define cómo debe codificar el backend respetando patrones y generadores.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.ai-core/</code> · <code class="text-accent">frontend-coder.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Define cómo debe codificar el frontend respetando patrones, Tailwind y scaffolds.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">/</code> · <code class="text-accent">copilot-instructions.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Reglas globales obligatorias para todos los agents, incluyendo la finalización mandatoria de features.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec/</code> · <code class="text-accent">SDD-README.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Source of truth principal que los agents deben leer primero antes que cualquier otro archivo.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text"><code class="text-accent">.spec/.ai-core/</code> · <code class="text-accent">task-completion-rules.md</code></strong><p class="m-0 text-sm leading-6 text-muted">Reglas de marcado automático de tareas: actualizar status, crear change record y firmar checklist de seguridad.</p></div>
            </div>
          </section>

          <section id="demo-login" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Preset Demo login</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Qué incluye</strong><p class="m-0 text-sm leading-6 text-muted">Login, roles, recuperación de contraseña, bloqueo temporal, proposal, tasks, stable spec y arquitectura técnica.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Cuándo usarlo</strong><p class="m-0 text-sm leading-6 text-muted">Úsalo en proyectos auth-first o como arranque cuando el primer vertical slice sea inicio de sesión y control de acceso.</p></div>
            </div>
          </section>

          <section id="demo-console" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Preset Demo console</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Qué incluye</strong><p class="m-0 text-sm leading-6 text-muted">Aplicación de consola, comandos básicos, persistencia local, propuesta, tareas, stable spec y arquitectura sin navegador. El runtime base es .NET 10 (Console).</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Cuándo usarlo</strong><p class="m-0 text-sm leading-6 text-muted">Úsalo cuando la solución deba correr en terminal y la interfaz gráfica no aporte valor, especialmente en utilidades de escritorio y automatización.</p></div>
            </div>
          </section>

          <section id="demo-existing" class="section border-b border-border pb-5">
            <h3 class="mb-3 text-xl font-semibold">Preset Demo existing projects</h3>
            <div class="grid gap-3 md:grid-cols-2">
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Qué incluye</strong><p class="m-0 text-sm leading-6 text-muted">Inventario de proyectos existentes, metadatos normalizados, estado, riesgo, dueño, proposal, tasks, stable spec y arquitectura agnóstica a la tecnología.</p></div>
              <div class="rounded-xl border border-border bg-surface-2 p-3 text-sm leading-6 text-text"><strong class="block mb-1 text-sm font-semibold text-text">Cuándo usarlo</strong><p class="m-0 text-sm leading-6 text-muted">Úsalo cuando el objetivo sea organizar una cartera real de sistemas heterogéneos, priorizar modernización o documentar varios proyectos sin forzar un stack único.</p></div>
            </div>
          </section>

          <section id="troubleshooting" class="section pb-5">
            <h3 class="mb-3 text-xl font-semibold">Problemas comunes</h3>
            <div class="grid gap-3 md:grid-cols-3">
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><span class="inline-flex h-6 min-w-6 items-center justify-center rounded-full bg-accent-soft text-xs font-bold text-accent">1</span><p class="m-0 text-sm leading-6 text-muted">Si el workspace está vacío, verifica la raíz del proyecto y usa <code class="text-accent">/open</code>.</p></div>
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><span class="inline-flex h-6 min-w-6 items-center justify-center rounded-full bg-accent-soft text-xs font-bold text-accent">2</span><p class="m-0 text-sm leading-6 text-muted">Si la generación falla, confirma que backend y frontend estén corriendo.</p></div>
              <div class="flex items-start gap-3 rounded-xl border border-border bg-surface-2 px-3 py-2"><span class="inline-flex h-6 min-w-6 items-center justify-center rounded-full bg-accent-soft text-xs font-bold text-accent">3</span><p class="m-0 text-sm leading-6 text-muted">Si quieres el ejemplo auth, elige <strong class="text-text">Demo login template</strong>. Si no quieres interfaz web, elige <strong class="text-text">Demo console template</strong>. Si quieres inventariar proyectos heterogéneos, elige <strong class="text-text">Demo existing projects template</strong>.</p></div>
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
  G --> H[Commit]
  A --> I[Immutable input]
  B --> J[Define rules and scope]
  C --> K[Change gate before code]
  D --> L[Execution checklist]
  E --> M[Source of truth for code]
  F --> N[Delivery close]`;

  async ngAfterViewInit(): Promise<void> {
    const mermaid = await import('mermaid');
    mermaid.default.initialize({ startOnLoad: false, theme: 'neutral' });
    await mermaid.default.run({ nodes: [this.diagramHost.nativeElement] });
  }
}
