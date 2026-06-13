import { CommonModule } from '@angular/common';
import { AfterViewInit, Component, ElementRef, OnDestroy, OnInit, ViewChild } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';

import { ApiService } from '../core/api.service';
import { FrameworkCommand, FrameworkCommandId, TrackingItem, TrackingStatus, TreeNode, ValidationResult } from '../core/models';
import { CommandPaletteComponent } from '../shared/command-palette.component';
import { EditorTabComponent } from '../shared/editor-tab.component';
import { FileTreeComponent } from '../shared/file-tree.component';
import { MarkdownPreviewComponent } from '../shared/markdown-preview.component';
import { fileGuide, renderMarkdown } from '../shared/markdown-parser';
import { TrackingPanelComponent } from '../shared/tracking-panel.component';
import { ValidationPanelComponent } from '../shared/validation-panel.component';

type WorkspaceViewState = {
  selectedFile: string;
  openFiles: string[];
  sidebarCollapsed: boolean;
};

type WorkspaceScrollState = {
  sidebarTop: number;
  editorTop: number;
  previewTop: number;
};

@Component({
  standalone: true,
  imports: [CommonModule, FormsModule, FileTreeComponent, EditorTabComponent, MarkdownPreviewComponent, CommandPaletteComponent, TrackingPanelComponent, ValidationPanelComponent],
  template: `
    <section class="flex min-h-screen w-full flex-col gap-4 rounded-2xl border border-border bg-surface p-5 text-text" [class.sidebar-collapsed]="sidebarCollapsed">
      <div class="mb-4 flex items-end justify-between gap-4 max-[900px]:flex-col max-[900px]:items-start">
        <div>
          <h2 class="text-2xl font-semibold">Workspace</h2>
          <p class="muted text-sm text-muted">Edit Markdown files with live preview.</p>
        </div>
        <div class="flex flex-wrap items-center gap-3">
          <div class="muted text-sm text-muted">{{ root || 'No workspace loaded' }}</div>
          <button type="button" class="inline-flex h-10 w-10 items-center justify-center rounded-full border border-border bg-surface-2 text-lg text-text transition hover:border-accent hover:text-accent" (click)="toggleSidebar()" [attr.aria-label]="sidebarCollapsed ? 'Show files' : 'Hide files'">
            {{ sidebarCollapsed ? '☰' : '◀' }}
          </button>
        </div>
      </div>

      <sdd-tracking-panel
        [questions]="starterQuestions"
        (cycleStatus)="cycleStatus($event)"
        (openLinkedFile)="openLinkedFile($event)">
      </sdd-tracking-panel>

      <sdd-command-palette
        [commands]="frameworkCommands"
        [selectedCommandId]="selectedCommandId"
        (runCommand)="runCommand($event)">
      </sdd-command-palette>

      <sdd-validation-panel [result]="validationResult"></sdd-validation-panel>

      <div class="workspace-grid grid flex-1 items-stretch gap-4 min-h-[70vh] min-[1200px]:grid-cols-[260px_minmax(0,1fr)]">
        <sdd-file-tree
          [tree]="tree"
          [selectedFile]="selectedFile"
          [expandedFolders]="expandedFolders"
          (selectFile)="select($event)"
          (toggleFolder)="toggleFolder($event)">
        </sdd-file-tree>

        <div class="editor-shell flex min-h-[70vh] min-w-0 flex-col rounded-2xl border border-border bg-surface-2 p-4">
          <sdd-editor-tab
            [openFiles]="openFiles"
            [selectedFile]="selectedFile"
            (selectFile)="select($event)"
            (closeFile)="closeTab($event)">
          </sdd-editor-tab>

          <div class="mb-3 flex shrink-0 flex-wrap items-center gap-2">
            <button type="button" class="rounded-full border border-border bg-surface px-3 py-2 text-sm text-text transition hover:border-accent hover:text-accent" (click)="save()">Save</button>
            <button type="button" class="rounded-full border border-border bg-surface px-3 py-2 text-sm text-text transition hover:border-accent hover:text-accent" (click)="validate()" [disabled]="validating">{{ validating ? 'Validating...' : 'Validate' }}</button>
            <span class="muted text-sm text-muted">{{ guide }}</span>
          </div>

          <div class="grid flex-1 min-h-0 gap-3 min-[1200px]:grid-cols-[minmax(0,1.3fr)_minmax(0,0.9fr)]">
            <div class="flex min-h-0 flex-col gap-2">
              <div class="flex items-center justify-between gap-3 font-semibold text-text">
                <span>Editor</span>
                <span class="muted text-sm text-muted">Markdown source</span>
              </div>
              <textarea #editorPane class="min-h-[24rem] w-full flex-1 resize-none rounded-xl border border-border bg-editor-bg p-4 font-mono text-sm leading-6 text-text" [(ngModel)]="content" (input)="queueSave()" (scroll)="persistScrollState()" placeholder="Select a file to edit"></textarea>
            </div>

            <sdd-markdown-preview [content]="content"></sdd-markdown-preview>
          </div>
        </div>
      </div>
    </section>
  `,
  styles: [`
    .panel.sidebar-collapsed .workspace-grid { grid-template-columns: 0 minmax(0, 1fr); }
    .workspace-grid { display:grid; gap:16px; grid-template-columns: 260px minmax(0, 1fr); flex:1; min-height:0; align-items:stretch; }
    .editor-shell { display:flex; flex-direction:column; min-height:70vh; min-width:0; }
    .muted { color:var(--muted); }
    @media (max-width: 1200px) { .workspace-grid { grid-template-columns: 1fr; } .editor-shell { max-height:none; min-height:0; } .preview, textarea { min-height:18rem; } }
  `],
})
export class WorkspacePageComponent implements OnInit, AfterViewInit, OnDestroy {
  @ViewChild('editorPane') editorPane?: ElementRef<HTMLTextAreaElement>;
  frameworkCommands: FrameworkCommand[] = [
    { id: '/brief read', label: 'Read brief', hint: 'Open the original brief and focus discovery.' },
    { id: '/brief expand', label: 'Expand brief', hint: 'Open meeting minutes for sequential clarifications.' },
    { id: '/proposal create', label: 'Create proposal', hint: 'Open proposals README to draft change intent.' },
    { id: '/task split', label: 'Split tasks', hint: 'Open tasks README to break work down.' },
    { id: '/stable update', label: 'Update stable', hint: 'Open stable README for validated specs.' },
    { id: '/module new', label: 'New module', hint: 'Jump to the first module vision file.' },
    { id: '/implement', label: 'Implement', hint: 'Focus the current editor for code/document work.' },
    { id: '/verify', label: 'Verify', hint: 'Refresh preview and guide after validation.' },
    { id: '/commit suggest', label: 'Suggest commit', hint: 'Mark the session as ready to commit.' },
  ];
  root = '';
  starterQuestions: TrackingItem[] = [
    { id: 'who-uses', label: '¿Quién usa el producto?', path: '.spec-hub/client-brief/01_original_scope.md', status: 'pending' },
    { id: 'problem', label: '¿Qué problema resuelve?', path: '.spec-hub/product/vision-scope.md', status: 'pending' },
    { id: 'main-flow', label: '¿Cuál es el flujo principal?', path: '.spec-hub/product/modules/01_user_management/user-flows.md', status: 'pending' },
    { id: 'data', label: '¿Qué datos necesita guardar?', path: '.spec-hub/product/modules/01_user_management/business-rules.md', status: 'pending' },
    { id: 'first-delivery', label: '¿Cuál es la primera entrega útil?', path: '.spec-hub/product/architecture-minimum.md', status: 'pending' },
  ];
  files: string[] = [];
  openFiles: string[] = [];
  tree: TreeNode[] = [];
  selectedFile = '';
  content = '';
  guide = 'Select a file to start editing.';
  selectedCommandId: FrameworkCommandId = '/brief read';
  validationResult: ValidationResult | null = null;
  validating = false;
  private saveTimer: number | undefined;
  expandedFolders = new Set<string>();
  sidebarCollapsed = false;

  constructor(private readonly api: ApiService, private readonly route: ActivatedRoute) {}

  async ngOnInit(): Promise<void> {
    this.root = this.route.snapshot.queryParamMap.get('root') || '';
    if (!this.root) return;
    try {
      this.loadTrackingState();
      this.files = await this.api.listWorkspaceFiles(this.root);
      this.tree = this.buildTree(this.files);
      this.expandedFolders = new Set(this.collectTopLevelFolderPaths(this.tree));
      const restored = this.readViewState();
      if (restored) {
        this.sidebarCollapsed = restored.sidebarCollapsed;
        this.openFiles = restored.openFiles.filter((file) => this.files.includes(file));
        this.selectedFile = this.files.includes(restored.selectedFile) ? restored.selectedFile : '';
        if (this.selectedFile) {
          await this.select(this.selectedFile);
          return;
        }
      }
      if (this.files.length) {
        await this.select(this.files[0]);
      } else {
        this.guide = 'No files found yet.';
      }
    } catch {
      this.guide = 'Backend unavailable. Start the API and reload the workspace.';
    }
  }

  ngOnDestroy(): void {
    if (this.saveTimer) window.clearTimeout(this.saveTimer);
  }

  ngAfterViewInit(): void {
    window.setTimeout(() => this.restoreScrollState(), 0);
  }

  async select(file: string): Promise<void> {
    this.selectedFile = file;
    if (!this.openFiles.includes(file)) {
      this.openFiles = [...this.openFiles, file];
    }
    this.expandAncestors(file);
    try {
      const payload = await this.api.readWorkspaceFile(this.root, file);
      this.content = payload.content;
      this.guide = fileGuide(file);
      this.persistViewState();
      window.setTimeout(() => this.restoreScrollState(), 0);
    } catch {
      this.content = '';
      this.guide = 'Unable to load file. Check backend and path.';
    }
  }

  closeTab(file: string): void {
    this.openFiles = this.openFiles.filter((f) => f !== file);
    if (this.selectedFile === file) {
      if (this.openFiles.length > 0) {
        this.select(this.openFiles[this.openFiles.length - 1]);
      } else {
        this.selectedFile = '';
        this.content = '';
        this.guide = 'Select a file to start editing.';
      }
    }
    this.persistViewState();
  }

  toggleSidebar(): void {
    this.sidebarCollapsed = !this.sidebarCollapsed;
    this.persistViewState();
  }

  async openLinkedFile(item: TrackingItem): Promise<void> {
    this.selectedFile = item.path;
    if (!this.openFiles.includes(item.path)) {
      this.openFiles = [...this.openFiles, item.path];
    }
    this.expandAncestors(item.path);
    try {
      const payload = await this.api.readWorkspaceFile(this.root, item.path);
      this.content = payload.content;
      this.guide = fileGuide(item.path);
      this.persistViewState();
      window.setTimeout(() => this.restoreScrollState(), 0);
      return;
    } catch {
      this.content = this.templateForLinkedFile(item.path);
      this.guide = `New file ready: ${item.path}. Save it to create the file.`;
      this.persistViewState();
      window.setTimeout(() => this.restoreScrollState(), 0);
    }
  }

  toggleFolder(path: string): void {
    if (this.expandedFolders.has(path)) {
      this.expandedFolders.delete(path);
      return;
    }
    this.expandedFolders.add(path);
  }

  cycleStatus(item: TrackingItem): void {
    item.status = item.status === 'pending' ? 'in-progress' : item.status === 'in-progress' ? 'done' : 'pending';
    this.persistTrackingState();
  }

  runCommand(commandId: FrameworkCommandId): void {
    this.selectedCommandId = commandId;
    const command = this.frameworkCommands.find((item) => item.id === commandId);
    if (!command) return;

    if (commandId === '/brief read') {
      this.select('.spec-hub/client-brief/01_original_scope.md');
      this.guide = 'Brief command: read the original scope first.';
      return;
    }

    if (commandId === '/brief expand') {
      this.select('.spec-hub/client-brief/02_meeting_minutes.md');
      this.guide = 'Brief command: expand with sequential clarifications only.';
      return;
    }

    if (commandId === '/proposal create') {
      this.select('.spec-hub/proposals/README.md');
      this.content = '# Proposal\n\nDescribe the requested change here.\n';
      this.guide = 'Proposal command: draft the change before implementation.';
      this.persistViewState();
      return;
    }

    if (commandId === '/task split') {
      this.select('.spec-hub/tasks/README.md');
      this.content = '# Tasks\n\n- Break the approved proposal into actions.\n';
      this.guide = 'Task command: split the approved proposal into actions.';
      this.persistViewState();
      return;
    }

    if (commandId === '/stable update') {
      this.select('.spec-hub/stable/README.md');
      this.content = '# Stable\n\n- Update only after approval.\n';
      this.guide = 'Stable command: update validated specs only.';
      this.persistViewState();
      return;
    }

    if (commandId === '/module new') {
      this.select('.spec-hub/product/modules/01_user_management/product-vision.md');
      this.guide = 'Module command: define vision, rules, flows, proposal, tasks, and stable.';
      return;
    }

    if (commandId === '/implement') {
      this.guide = 'Implement command: work only from aligned brief/proposal/tasks/stable.';
      return;
    }

    if (commandId === '/verify') {
      this.validate();
      return;
    }

    if (commandId === '/commit suggest') {
      this.guide = 'Commit command: the work looks ready to commit.';
    }
  }

  private buildTree(files: string[]): TreeNode[] {
    const root: TreeNode[] = [];
    for (const filePath of files) {
      const parts = filePath.split('/');
      let currentLevel = root;
      let currentPath = '';
      for (let index = 0; index < parts.length; index += 1) {
        const part = parts[index];
        currentPath = currentPath ? `${currentPath}/${part}` : part;
        const isLeaf = index === parts.length - 1;
        let node = currentLevel.find((item) => item.name === part && item.kind === (isLeaf ? 'file' : 'folder'));
        if (!node) {
          node = {
            name: part,
            path: currentPath,
            kind: isLeaf ? 'file' : 'folder',
            children: isLeaf ? undefined : [],
          };
          currentLevel.push(node);
        }
        if (!isLeaf) {
          currentLevel = node.children ?? [];
          node.children = currentLevel;
        }
      }
    }
    return root;
  }

  private collectTopLevelFolderPaths(nodes: TreeNode[]): string[] {
    return nodes.filter((node) => node.kind === 'folder').map((node) => node.path);
  }

  private expandAncestors(filePath: string): void {
    const parts = filePath.split('/');
    let currentPath = '';
    for (let index = 0; index < parts.length - 1; index += 1) {
      currentPath = currentPath ? `${currentPath}/${parts[index]}` : parts[index];
      this.expandedFolders.add(currentPath);
    }
  }

  private templateForLinkedFile(path: string): string {
    if (path.endsWith('01_original_scope.md')) {
      return `# Client Brief Original: Alcance Inicial del Proyecto\n\n## 1. Información General del Cliente\n* *Nombre del Stakeholder/Cliente:* [Nombre del Cliente / Empresa]\n* *Canal de Recepción:* [Ej: Correo Inicial / PDF Adjunto / Propuesta RFP]\n* *Fecha de Registro:* [${new Date().toISOString().slice(0, 10)}]\n`;
    }
    if (path.endsWith('vision-scope.md')) {
      return '# Product Vision\n\n- Product objective\n- Success metrics\n- Initial scope\n';
    }
    if (path.endsWith('user-flows.md')) {
      return '# User Flows\n\n1. Trigger\n2. Steps\n3. Outcome\n';
    }
    if (path.endsWith('business-rules.md')) {
      return '# Business Rules\n\n- Validations\n- Exceptions\n- Constraints\n';
    }
    if (path.endsWith('architecture-minimum.md')) {
      return '# Minimum Architecture\n\n- Entities\n- API\n- Screens\n- Permissions\n';
    }
    if (path.endsWith('vertical-slice.md')) {
      return '# Vertical Slice\n\n- End-to-end feature\n- Inputs\n- Outputs\n- Validation\n';
    }
    if (path.endsWith('roadmap.md')) {
      return '# Roadmap\n\n- Phase 1\n- Phase 2\n- Phase 3\n';
    }
    return '# New File\n';
  }

  private loadTrackingState(): void {
    const saved = this.readTrackingState();
    if (!saved) return;
    this.applyTrackingState(saved);
  }

  private persistTrackingState(): void {
    try {
      window.localStorage.setItem(this.trackingStorageKey(), JSON.stringify(this.serializeTrackingState()));
    } catch {
      // Ignore storage failures in restricted browsers.
    }
  }

  private readTrackingState(): Record<string, TrackingStatus> | null {
    try {
      const raw = window.localStorage.getItem(this.trackingStorageKey());
      return raw ? (JSON.parse(raw) as Record<string, TrackingStatus>) : null;
    } catch {
      return null;
    }
  }

  private applyTrackingState(state: Record<string, TrackingStatus>): void {
    for (const item of this.starterQuestions) {
      if (state[item.id]) {
        item.status = state[item.id];
      }
    }
  }

  private serializeTrackingState(): Record<string, TrackingStatus> {
    const state: Record<string, TrackingStatus> = {};
    for (const item of this.starterQuestions) {
      state[item.id] = item.status;
    }
    return state;
  }

  private trackingStorageKey(): string {
    return `sdd-tracking:${this.root || 'default'}`;
  }

  private viewStorageKey(): string {
    return `sdd-workspace-view:${this.root || 'default'}`;
  }

  private scrollStorageKey(): string {
    return `sdd-workspace-scroll:${this.root || 'default'}`;
  }

  private readViewState(): WorkspaceViewState | null {
    try {
      const raw = window.localStorage.getItem(this.viewStorageKey());
      return raw ? (JSON.parse(raw) as WorkspaceViewState) : null;
    } catch {
      return null;
    }
  }

  private persistViewState(): void {
    try {
      const state: WorkspaceViewState = {
        selectedFile: this.selectedFile,
        openFiles: this.openFiles,
        sidebarCollapsed: this.sidebarCollapsed,
      };
      window.localStorage.setItem(this.viewStorageKey(), JSON.stringify(state));
    } catch {
      // Ignore storage failures in restricted browsers.
    }
  }

  private readScrollState(): WorkspaceScrollState | null {
    try {
      const raw = window.localStorage.getItem(this.scrollStorageKey());
      return raw ? (JSON.parse(raw) as WorkspaceScrollState) : null;
    } catch {
      return null;
    }
  }

  persistScrollState(): void {
    try {
      const state: WorkspaceScrollState = {
        sidebarTop: 0,
        editorTop: this.editorPane?.nativeElement.scrollTop ?? 0,
        previewTop: 0,
      };
      window.localStorage.setItem(this.scrollStorageKey(), JSON.stringify(state));
    } catch {
      // Ignore storage failures in restricted browsers.
    }
  }

  private restoreScrollState(): void {
    const state = this.readScrollState();
    if (!state) return;
    if (this.editorPane) this.editorPane.nativeElement.scrollTop = state.editorTop;
  }

  queueSave(): void {
    if (this.saveTimer) window.clearTimeout(this.saveTimer);
    this.saveTimer = window.setTimeout(() => this.save(), 700);
  }

  async save(): Promise<void> {
    if (!this.root || !this.selectedFile) return;
    try {
      await this.api.saveWorkspaceFile(this.root, this.selectedFile, this.content);
      this.guide = `Saved ${this.selectedFile}`;
    } catch {
      this.guide = 'Unable to save file. Check backend and path.';
    }
  }

  async validate(): Promise<void> {
    if (!this.root) return;
    this.validating = true;
    this.guide = 'Validating traceability...';
    try {
      this.validationResult = await this.api.validate(this.root);
      this.guide = `Validation ${this.validationResult.status}: ${this.validationResult.summary}`;
    } catch {
      this.validationResult = null;
      this.guide = 'Unable to validate. Check backend and path.';
    } finally {
      this.validating = false;
    }
  }
}
