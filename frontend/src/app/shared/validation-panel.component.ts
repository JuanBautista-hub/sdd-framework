import { CommonModule } from '@angular/common';
import { Component, Input } from '@angular/core';

import { ValidationResult } from '../core/models';

@Component({
  selector: 'sdd-validation-panel',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="rounded-2xl border border-border bg-surface-2 p-4" *ngIf="result">
      <div class="mb-3 flex items-center justify-between gap-3">
        <h3 class="text-lg font-semibold text-text">Traceability Validation</h3>
        <span class="inline-flex items-center gap-1.5 rounded-full border px-3 py-1 text-xs font-bold"
          [class.bg-success-soft]="result.status === 'PASS'"
          [class.text-success]="result.status === 'PASS'"
          [class.border-success-border]="result.status === 'PASS'"
          [class.bg-error-soft]="result.status === 'FAIL'"
          [class.text-error]="result.status === 'FAIL'"
          [class.border-error-border]="result.status === 'FAIL'">
          {{ result.status === 'PASS' ? '✔' : '✘' }} {{ result.status }}
        </span>
      </div>
      <p class="mb-3 text-sm text-muted">{{ result.summary }}</p>
      <div *ngIf="result.errors.length" class="mb-3">
        <h4 class="mb-1 text-sm font-semibold text-error">Errors</h4>
        <ul class="grid gap-1">
          <li *ngFor="let err of result.errors" class="rounded-lg border border-error-border bg-error-soft px-3 py-2 text-sm text-error">{{ err }}</li>
        </ul>
      </div>
      <div *ngIf="result.warnings.length">
        <h4 class="mb-1 text-sm font-semibold text-warning">Warnings</h4>
        <ul class="grid gap-1">
          <li *ngFor="let warn of result.warnings" class="rounded-lg border border-warning-border bg-warning-soft px-3 py-2 text-sm text-warning">{{ warn }}</li>
        </ul>
      </div>
    </div>
  `,
})
export class ValidationPanelComponent {
  @Input() result: ValidationResult | null = null;
}
