import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Input, Output } from '@angular/core';

import { TrackingItem, TrackingStatus } from '../core/models';

@Component({
  selector: 'sdd-tracking-panel',
  standalone: true,
  imports: [CommonModule],
  template: `
    <section class="mb-4 rounded-2xl border border-border bg-surface-2 p-3">
      <div class="mb-2 flex items-center justify-between gap-3 max-[900px]:flex-col max-[900px]:items-start">
        <h3 class="text-lg font-semibold">Seguimiento</h3>
        <p class="muted text-sm text-muted">Sugerencias iniciales para descubrir el producto sin saturar la pantalla.</p>
      </div>

      <div class="commit-rule mb-2 rounded-xl border border-accent-border bg-accent-soft px-3 py-2 text-xs text-text">
        Antes de hacer un cambio nuevo, verifica si el trabajo actual ya quedó terminado; si ya está completo, sugiere hacer commit antes de seguir.
      </div>

      <div class="mb-2 flex flex-wrap gap-2">
        <span class="summary-pill pending rounded-full border border-border bg-surface px-3 py-1 text-xs text-text">{{ countStatus('pending') }} pendientes</span>
        <span class="summary-pill progress rounded-full border border-border px-3 py-1 text-xs text-warning">{{ countStatus('in-progress') }} en curso</span>
        <span class="summary-pill done rounded-full border border-border px-3 py-1 text-xs text-success">{{ countStatus('done') }} hechos</span>
      </div>

      <div class="grid gap-2 lg:grid-cols-5">
        <div *ngFor="let question of questions" class="flex min-h-28 flex-col gap-2 rounded-xl border border-border bg-surface p-3">
          <div class="flex items-start justify-between gap-2">
            <h4 class="text-xs font-semibold leading-tight text-text">{{ question.label }}</h4>
            <button type="button" class="status-chip rounded-full border border-border bg-surface px-2 py-1 text-[10px] uppercase tracking-wide text-text"
              [ngClass]="question.status"
              (click)="cycleStatus.emit(question)">
              {{ statusLabel(question.status) }}
            </button>
          </div>
          <button type="button" class="block w-full border-0 bg-transparent p-0 text-left" (click)="openLinkedFile.emit(question)">
            <span class="file-path text-xs leading-snug text-muted">{{ question.path }}</span>
          </button>
        </div>
      </div>
    </section>
  `,
  styles: [`
    .status-chip { min-width: 84px; padding:5px 8px; border-radius:999px; border:1px solid var(--border); background:var(--surface); color:var(--text); cursor:pointer; text-transform:uppercase; font-size:10px; letter-spacing:.04em; }
    .status-chip.pending { color:var(--text); }
    .status-chip.in-progress { color:var(--warning); border-color: rgba(217,119,6,.35); background: rgba(217,119,6,.08); }
    .status-chip.done { color:var(--success); border-color: rgba(5,150,105,.35); background: rgba(5,150,105,.08); }
    .muted { color:var(--muted); }
  `]
})
export class TrackingPanelComponent {
  @Input({ required: true }) questions: TrackingItem[] = [];

  @Output() cycleStatus = new EventEmitter<TrackingItem>();
  @Output() openLinkedFile = new EventEmitter<TrackingItem>();

  countStatus(status: TrackingStatus): number {
    return this.questions.filter((item) => item.status === status).length;
  }

  statusLabel(status: TrackingStatus): string {
    if (status === 'in-progress') return 'En curso';
    if (status === 'done') return 'Hecho';
    return 'Pendiente';
  }
}
