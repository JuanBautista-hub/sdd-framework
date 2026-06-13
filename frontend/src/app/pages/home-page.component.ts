import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';

@Component({
  standalone: true,
  imports: [RouterLink],
  template: `
    <section class="rounded-2xl border border-border bg-surface p-5">
      <h2 class="text-2xl font-semibold text-text">Dashboard</h2>
      <p class="mt-2 text-sm text-muted">Choose how you want to work with the SDD workspace.</p>
      <p class="mt-2 text-sm text-muted">Use <strong class="text-text">Blank template</strong> for a clean scaffold, <strong class="text-text">Demo login template</strong> for authentication, <strong class="text-text">Demo console template</strong> for terminal-first apps, <strong class="text-text">Demo existing projects template</strong> for technology-agnostic project inventories, or <strong class="text-text">Demo Jira template</strong> for full e-commerce with 3 epics.</p>
      <div class="mt-5 grid gap-4 md:grid-cols-3">
        <a class="grid gap-2 rounded-xl border border-border bg-surface-2 p-4 text-inherit no-underline transition hover:border-accent" routerLink="/create">
          <h3 class="text-base font-semibold text-text">Create project</h3>
          <p class="text-sm text-muted">Generate a new workspace from the browser.</p>
        </a>
        <a class="grid gap-2 rounded-xl border border-border bg-surface-2 p-4 text-inherit no-underline transition hover:border-accent" routerLink="/guide">
          <h3 class="text-base font-semibold text-text">Framework guide</h3>
          <p class="text-sm text-muted">Learn how to use all 5 templates: blank, demo_login, demo_console, demo_existing, demo_jira.</p>
        </a>
        <a class="grid gap-2 rounded-xl border border-border bg-surface-2 p-4 text-inherit no-underline transition hover:border-accent" routerLink="/open">
          <h3 class="text-base font-semibold text-text">Open project</h3>
          <p class="text-sm text-muted">Open an existing local workspace by path.</p>
        </a>
        <a class="grid gap-2 rounded-xl border border-border bg-surface-2 p-4 text-inherit no-underline transition hover:border-accent" routerLink="/workspace">
          <h3 class="text-base font-semibold text-text">Workspace</h3>
          <p class="text-sm text-muted">Edit Markdown with live preview.</p>
        </a>
      </div>
    </section>
  `,
})
export class HomePageComponent {}
