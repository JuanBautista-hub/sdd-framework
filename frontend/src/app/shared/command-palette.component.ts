import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Input, Output } from '@angular/core';
import { FormsModule } from '@angular/forms';

import { FrameworkCommand, FrameworkCommandId } from '../core/models';

@Component({
  selector: 'sdd-command-palette',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <section class="rounded-2xl border border-border bg-surface-2 p-3">
      <div class="mb-2 flex items-center justify-between gap-3 max-[900px]:flex-col max-[900px]:items-start">
        <div>
          <h3 class="text-lg font-semibold">Command palette</h3>
          <p class="text-sm text-muted">Run the framework commands without leaving the workspace.</p>
        </div>
        <span class="rounded-full border border-border bg-surface px-3 py-1 text-xs text-muted">Official framework commands</span>
      </div>
      <div class="grid gap-2 lg:grid-cols-[minmax(0,1fr)_auto] lg:items-end">
        <label class="grid gap-1 text-sm font-semibold text-text">
          Command
          <select class="rounded-xl border border-border bg-surface px-3 py-2 text-text" [(ngModel)]="selectedCommandId">
            <option *ngFor="let command of commands" [value]="command.id">{{ command.id }} - {{ command.label }}</option>
          </select>
        </label>
        <button type="button" class="rounded-xl border border-border bg-surface px-4 py-2 text-sm font-semibold text-text transition hover:border-accent hover:text-accent" (click)="run()">Run command</button>
      </div>
      <div class="mt-2 grid gap-2 md:grid-cols-3">
        <button *ngFor="let command of commands" type="button" class="rounded-xl border border-border bg-surface px-3 py-2 text-left text-sm text-text transition hover:border-accent hover:text-accent" (click)="runCommand.emit(command.id)">
          <div class="font-semibold">{{ command.id }}</div>
          <div class="text-xs text-muted">{{ command.hint }}</div>
        </button>
      </div>
    </section>
  `
})
export class CommandPaletteComponent {
  @Input({ required: true }) commands: FrameworkCommand[] = [];
  @Input() selectedCommandId: FrameworkCommandId = '/brief read';

  @Output() runCommand = new EventEmitter<FrameworkCommandId>();

  run(): void {
    this.runCommand.emit(this.selectedCommandId);
  }
}
