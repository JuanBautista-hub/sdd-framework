import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Input, Output } from '@angular/core';

@Component({
  selector: 'sdd-editor-tab',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="mb-2 flex shrink-0 gap-2 overflow-auto border-b border-border pb-2">
      <div *ngFor="let file of openFiles" class="tab-item flex min-w-44 max-w-64 items-start gap-1 rounded-xl border border-border bg-surface px-3 py-2 text-left text-text transition"
        [class.border-accent]="file === selectedFile"
        [class.bg-accent-soft]="file === selectedFile">
        <button type="button" class="flex flex-1 flex-col items-start gap-0.5 border-0 bg-transparent p-0 text-left" (click)="selectFile.emit(file)">
          <span class="tab-label text-sm font-semibold">{{ file.split('/').pop() }}</span>
          <span class="tab-path w-full overflow-hidden text-ellipsis whitespace-nowrap text-xs text-muted">{{ file }}</span>
        </button>
        <button type="button" class="tab-close flex h-5 w-5 shrink-0 items-center justify-center rounded-full border-0 bg-transparent p-0 text-xs text-muted transition hover:bg-surface-2 hover:text-text"
          (click)="closeFile.emit(file); $event.stopPropagation()"
          title="Close tab">
          &times;
        </button>
      </div>
    </div>
  `,
  styles: [`
    .tab-item { transition: border-color .15s, background .15s; }
    .tab-close { line-height: 1; }
    .tab-close:hover { background: var(--surface-2); color: var(--text); }
  `]
})
export class EditorTabComponent {
  @Input({ required: true }) openFiles: string[] = [];
  @Input({ required: true }) selectedFile = '';

  @Output() selectFile = new EventEmitter<string>();
  @Output() closeFile = new EventEmitter<string>();
}
