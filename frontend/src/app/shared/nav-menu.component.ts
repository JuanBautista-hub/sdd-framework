import { Component, EventEmitter, Input, Output } from '@angular/core';
import { RouterLink, RouterLinkActive } from '@angular/router';

@Component({
  selector: 'sdd-nav-menu',
  standalone: true,
  imports: [RouterLink, RouterLinkActive],
  template: `
    <nav class="nav-menu">
      <a routerLink="/" routerLinkActive="active" [routerLinkActiveOptions]="{exact:true}" class="nav-link">Home</a>
      <a routerLink="/create" routerLinkActive="active" class="nav-link">Create project</a>
      <a routerLink="/open" routerLinkActive="active" class="nav-link">Open project</a>
      <a routerLink="/workspace" routerLinkActive="active" class="nav-link">Workspace</a>
      <a routerLink="/guide" routerLinkActive="active" class="nav-link">Guide</a>
      <button type="button" class="theme-toggle" (click)="toggleTheme.emit()">{{ theme === 'light' ? 'Dark' : 'Light' }} mode</button>
    </nav>
  `,
  styles: [`
    .nav-menu {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 1.5rem;
    }
    .nav-link {
      color: var(--muted);
      text-decoration: none;
      font-size: 0.875rem;
      font-weight: 500;
      padding: 0.25rem 0;
      border-bottom: 2px solid transparent;
      transition: color 0.15s, border-color 0.15s;
    }
    .nav-link:hover {
      color: var(--text);
    }
    .nav-link.active {
      color: var(--accent);
      border-bottom-color: var(--accent);
    }
    .theme-toggle {
      background: none;
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 0.25rem 0.75rem;
      font-size: 0.75rem;
      color: var(--muted);
      cursor: pointer;
      transition: color 0.15s, border-color 0.15s;
    }
    .theme-toggle:hover {
      color: var(--text);
      border-color: var(--accent);
    }
  `]
})
export class NavMenuComponent {
  @Input({ required: true }) theme: 'light' | 'dark' = 'light';
  @Output() toggleTheme = new EventEmitter<void>();
}
