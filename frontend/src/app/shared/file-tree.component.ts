import { CommonModule } from '@angular/common';
import { Component, EventEmitter, Input, Output } from '@angular/core';

import { TreeNode } from '../core/models';

@Component({
  selector: 'sdd-file-tree',
  standalone: true,
  imports: [CommonModule],
  template: `
    <aside #sidebarPane class="sidebar self-start rounded-2xl border border-border bg-surface-2 p-4 overflow-auto max-h-[70vh]">
      <h3 class="mb-3 text-lg font-semibold">Files</h3>
      <div class="tree">
        <ng-container *ngFor="let node of tree">
          <ng-container *ngTemplateOutlet="nodeTemplate; context: { $implicit: node, level: 0 }"></ng-container>
        </ng-container>
      </div>
    </aside>

    <ng-template #nodeTemplate let-node let-level="level">
      <div [style.paddingLeft.px]="level * 10">
        <div *ngIf="node.kind === 'folder'" class="tree-item folder" role="button" tabindex="0"
          (click)="toggleFolder.emit(node.path)"
          (keydown.enter)="toggleFolder.emit(node.path)"
          (keydown.space)="toggleFolder.emit(node.path); $event.preventDefault()">
          <span class="caret">{{ isExpanded(node.path) ? '▾' : '▸' }}</span>
          <span class="tree-icon">{{ isExpanded(node.path) ? '📂' : '📁' }}</span>
          <div class="tree-copy">
            <span class="tree-title">{{ node.name }}</span>
            <span class="tree-meta">Folder</span>
          </div>
        </div>
        <div *ngIf="node.kind === 'file'" class="tree-item file" role="button" tabindex="0"
          [class.active]="node.path === selectedFile"
          (click)="selectFile.emit(node.path)"
          (keydown.enter)="selectFile.emit(node.path)"
          (keydown.space)="selectFile.emit(node.path); $event.preventDefault()">
          <span class="tree-icon">📄</span>
          <div class="tree-copy">
            <span class="tree-title">{{ node.name }}</span>
            <span class="tree-meta">File</span>
          </div>
        </div>
      </div>
      <div *ngIf="node.kind === 'folder' && isExpanded(node.path)" class="tree-children-card ml-3 mt-1 grid gap-1 border-l border-accent-border pl-3">
        <ng-container *ngFor="let child of node.children || []">
          <ng-container *ngTemplateOutlet="nodeTemplate; context: { $implicit: child, level: level + 1 }"></ng-container>
        </ng-container>
      </div>
    </ng-template>
  `,
  styles: [`
    .tree { display:grid; gap:4px; }
    .tree-item { width:100%; text-align:left; padding:8px 10px; border-radius:10px; color:var(--text); cursor:pointer; display:flex; align-items:center; gap:8px; font-size:13px; box-sizing:border-box; }
    .tree-item.folder { background:rgba(245,158,11,.06); }
    .tree-item.folder:hover { background:rgba(245,158,11,.12); }
    .tree-item.file { background:var(--surface); }
    .tree-item.file:hover, .tree-item.file.active { background:var(--accent-soft); }
    .tree-icon { width:1.1rem; display:inline-flex; justify-content:center; }
    .caret { width:0.9rem; display:inline-flex; justify-content:center; color:var(--accent); }
    .tree-copy { display:flex; flex-direction:column; gap:2px; }
    .tree-title { font-weight:600; color:var(--text); }
    .tree-meta { color:var(--muted); font-size:11px; }
    .tree-children-card { display:grid; gap:4px; }
    .sidebar { border:1px solid var(--border); background:var(--surface-2); border-radius:14px; padding:14px; overflow:auto; max-height:70vh; min-height:0; transition:opacity .18s ease, transform .18s ease, padding .18s ease, border-width .18s ease; }
  `]
})
export class FileTreeComponent {
  @Input({ required: true }) tree: TreeNode[] = [];
  @Input({ required: true }) selectedFile = '';
  @Input({ required: true }) expandedFolders: Set<string> = new Set();

  @Output() selectFile = new EventEmitter<string>();
  @Output() toggleFolder = new EventEmitter<string>();

  isExpanded(path: string): boolean {
    return this.expandedFolders.has(path);
  }
}
