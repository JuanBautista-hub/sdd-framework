import { CommonModule } from '@angular/common';
import { Component, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

import { ApiService } from '../core/api.service';
import { TemplateInfo } from '../core/models';

@Component({
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <section class="rounded-2xl border border-border bg-surface p-5">
      <h2 class="text-2xl font-semibold text-text">Create project</h2>
      <p class="mt-2 text-sm text-muted">Generate a new project into ZIP or local workspace.</p>
      <form class="mt-5 grid gap-4" (ngSubmit)="submit()">
        <label class="grid gap-1.5 font-semibold text-text">Template
          <select class="w-full rounded-xl border border-border bg-surface-2 px-4 py-3 text-text" name="template_type" [(ngModel)]="model.template_type" (ngModelChange)="onTemplateChange($event)">
            <option *ngFor="let t of templates" [value]="t.type">{{ t.label }}</option>
          </select>
        </label>
        <div class="grid gap-4 md:grid-cols-2">
          <label class="grid gap-1.5 font-semibold text-text">Project Name<input class="w-full rounded-xl border border-border bg-surface-2 px-4 py-3 text-text" name="project_name" [(ngModel)]="model.project_name" /></label>
          <label class="grid gap-1.5 font-semibold text-text">Deployment Method
            <select class="w-full rounded-xl border border-border bg-surface-2 px-4 py-3 text-text" name="deployment_method" [(ngModel)]="model.deployment_method">
              <option value="zip">Download ZIP</option>
              <option value="local">Install to Local Directory</option>
            </select>
          </label>
        </div>
        <div class="grid gap-4 md:grid-cols-2">
          <label class="grid gap-1.5 font-semibold text-text">Backend
            <select class="w-full rounded-xl border border-border bg-surface-2 px-4 py-3 text-text" name="backend_stack" [(ngModel)]="model.backend_stack">
              <option>.NET 10</option>
              <option>.NET 10 (Console)</option>
              <option>Python (FastAPI)</option>
              <option>Python (Console)</option>
              <option>Node.js (TypeScript)</option>
              <option>Node.js (Console)</option>
            </select>
          </label>
          <label class="grid gap-1.5 font-semibold text-text">Frontend
            <select class="w-full rounded-xl border border-border bg-surface-2 px-4 py-3 text-text" name="frontend_stack" [(ngModel)]="model.frontend_stack">
              <option>Angular</option>
              <option>React (TypeScript)</option>
              <option>Blazor</option>
              <option>Vue.js</option>
              <option>SolidJS</option>
              <option>Console</option>
            </select>
          </label>
        </div>
        <label class="grid gap-1.5 font-semibold text-text">Local Path<input class="w-full rounded-xl border border-border bg-surface-2 px-4 py-3 text-text" name="local_path" [(ngModel)]="model.local_path" placeholder="C:/absolute/path/to/project" /></label>
        <button type="submit" class="justify-self-start rounded-xl bg-accent px-4 py-3 font-semibold text-slate-950">Generate</button>
      </form>
      <pre class="mt-4 min-h-24 whitespace-pre-wrap rounded-xl border border-border bg-surface-2 p-3 text-sm text-text">{{ result }}</pre>
    </section>
  `,
})
export class CreatePageComponent implements OnInit {
  model = { project_name: 'Demo.Project', backend_stack: 'Python (FastAPI)', frontend_stack: 'Angular', deployment_method: 'zip' as 'zip' | 'local', template_type: 'blank', local_path: '' };
  result = 'Ready.';
  templates: TemplateInfo[] = [];

  constructor(private readonly api: ApiService, private readonly router: Router) {}

  async ngOnInit(): Promise<void> {
    this.templates = await this.api.getTemplates();
  }

  onTemplateChange(templateType: string): void {
    if (templateType === 'demo_login') {
      this.model.frontend_stack = 'SolidJS';
      return;
    }

    if (templateType === 'demo_console') {
      this.model.backend_stack = '.NET 10 (Console)';
      this.model.frontend_stack = 'Console';
      return;
    }

    if (templateType === 'demo_existing') {
      if (this.model.frontend_stack === 'Console') {
        this.model.frontend_stack = 'Angular';
      }

      if (this.model.backend_stack === 'Python (Console)' || this.model.backend_stack === '.NET 10 (Console)' || this.model.backend_stack === 'Node.js (Console)') {
        this.model.backend_stack = 'Python (FastAPI)';
      }

      return;
    }

    if (this.model.frontend_stack === 'SolidJS' || this.model.frontend_stack === 'Console') {
      this.model.frontend_stack = 'Angular';
    }

    if (this.model.backend_stack === 'Python (Console)' || this.model.backend_stack === '.NET 10 (Console)' || this.model.backend_stack === 'Node.js (Console)') {
      this.model.backend_stack = 'Python (FastAPI)';
    }
  }

  async submit(): Promise<void> {
    const response = await this.api.generateProject({
      project_name: this.model.project_name,
      backend_stack: this.model.backend_stack,
      frontend_stack: this.model.frontend_stack,
      deployment_method: this.model.deployment_method,
      template_type: this.model.template_type,
      local_path: this.model.local_path,
      output_dir: '.',
    });

    if (this.model.deployment_method === 'zip') {
      if (!response.ok) {
        this.result = await response.text();
        return;
      }
      const blob = await response.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `${this.model.project_name}.zip`;
      a.click();
      URL.revokeObjectURL(url);
      this.result = 'ZIP generated.';
      return;
    }

    const payload = await response.json();
    this.result = response.ok ? `Created at: ${payload.output}` : `Error: ${JSON.stringify(payload)}`;
    if (response.ok) {
      await this.router.navigate(['/workspace'], { queryParams: { root: payload.output } });
    }
  }
}
