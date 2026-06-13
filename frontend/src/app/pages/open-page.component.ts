import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

@Component({
  standalone: true,
  imports: [FormsModule],
  template: `
    <section class="rounded-2xl border border-border bg-surface p-5">
      <h2 class="text-2xl font-semibold text-text">Open project</h2>
      <p class="mt-2 text-sm text-muted">Paste the absolute path of an existing workspace.</p>
      <form (ngSubmit)="open()" class="mt-5 grid gap-4">
        <label class="grid gap-1.5 font-semibold text-text">Project path<input class="w-full rounded-xl border border-border bg-surface-2 px-4 py-3 text-text" [(ngModel)]="workspacePath" name="workspace_path" placeholder="C:/Projects/Demo.Project" /></label>
        <button type="submit" class="justify-self-start rounded-xl bg-accent px-4 py-3 font-semibold text-slate-950">Open workspace</button>
      </form>
    </section>
  `,
})
export class OpenPageComponent {
  workspacePath = '';

  constructor(private readonly router: Router) {}

  open(): Promise<boolean> {
    return this.router.navigate(['/workspace'], { queryParams: { root: this.workspacePath } });
  }
}
