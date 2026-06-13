import { AfterViewChecked, Component, ElementRef, Input, ViewChild } from '@angular/core';

import { renderMarkdown } from './markdown-parser';

@Component({
  selector: 'sdd-markdown-preview',
  standalone: true,
  template: `
    <div class="flex min-h-0 flex-col gap-2">
      <div class="flex items-center justify-between gap-3 font-semibold text-text">
        <span>Visor</span>
        <span class="muted text-sm text-muted">Live preview</span>
      </div>
      <div #previewPane class="preview min-h-[24rem] overflow-auto rounded-xl border border-border bg-editor-bg p-4 text-sm leading-6 text-text" [innerHTML]="previewHtml"></div>
    </div>
  `,
  styles: [`
    .preview :where(h1, h2, h3, h4, h5, h6, p, ul, ol, blockquote, pre, table, hr) { margin:0 0 0.75rem; }
    .preview :where(h1) { font-size:1.5rem; line-height:2rem; font-weight:700; }
    .preview :where(h2) { font-size:1.25rem; line-height:1.75rem; font-weight:700; }
    .preview :where(h3) { font-size:1.125rem; line-height:1.5rem; font-weight:700; }
    .preview :where(h4) { font-size:1rem; line-height:1.5rem; font-weight:700; }
    .preview :where(h5) { font-size:0.875rem; line-height:1.25rem; font-weight:700; }
    .preview :where(h6) { font-size:0.75rem; line-height:1rem; font-weight:700; }
    .preview :where(ul, ol) { padding-left:1.25rem; }
    .preview :where(li) { margin:0.25rem 0; }
    .preview :where(code) { padding:0.1rem 0.35rem; border-radius:0.35rem; background:var(--code-bg); color:var(--accent); font-size:0.875em; }
    .preview :where(pre) { background:var(--code-bg); border:1px solid var(--border); border-radius:0.75rem; padding:1rem; overflow:auto; }
    .preview :where(pre code) { background:transparent; padding:0; color:inherit; }
    .preview :where(table) { width:100%; border-collapse:collapse; font-size:0.875rem; }
    .preview :where(th, td) { border:1px solid var(--border); padding:0.5rem 0.75rem; text-align:left; }
    .preview :where(th) { background:var(--surface-2); font-weight:600; }
    .preview :where(blockquote) { border-left:4px solid var(--accent); padding:0.5rem 1rem; margin-left:0; background:var(--surface-2); border-radius:0 0.5rem 0.5rem 0; }
    .preview :where(blockquote p) { margin:0.25rem 0; }
    .preview :where(hr) { border:none; border-top:2px solid var(--border); margin:1.5rem 0; }
    .preview :where(a) { color:var(--accent); text-decoration:underline; }
    .preview :where(img) { max-width:100%; border-radius:0.75rem; margin:0.5rem 0; }
    .preview :where(strong) { font-weight:700; }
    .preview :where(em) { font-style:italic; }
    .preview :where(.checklist-item) { display:flex; align-items:center; gap:0.5rem; margin:0.25rem 0; }
    .muted { color:var(--muted); }
  `]
})
export class MarkdownPreviewComponent implements AfterViewChecked {
  @ViewChild('previewPane') previewPane?: ElementRef<HTMLDivElement>;
  private mermaidPending = false;

  @Input() set content(value: string) {
    this.previewHtml = renderMarkdown(value);
    this.mermaidPending = true;
  }
  previewHtml = '';

  async ngAfterViewChecked(): Promise<void> {
    if (!this.mermaidPending) return;
    this.mermaidPending = false;
    window.setTimeout(async () => {
      const els = this.previewPane?.nativeElement.querySelectorAll('.mermaid');
      if (!els || !els.length) return;
      try {
        const mermaid = await import('mermaid');
        mermaid.default.run({ nodes: Array.from(els) as HTMLElement[] });
      } catch {
        // Mermaid render failed silently
      }
    }, 0);
  }
}
