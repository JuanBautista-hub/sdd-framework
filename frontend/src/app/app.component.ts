import { Component, OnInit } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { NavMenuComponent } from './shared/nav-menu.component';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet, NavMenuComponent],
  template: `
    <div class="min-h-screen bg-bg px-5 pb-10 pt-5 text-text transition-colors duration-200">
      <header class="mb-6 flex items-end justify-between gap-4 max-[700px]:items-start max-[700px]:flex-col">
        <div>
          <div class="inline-flex rounded-full border border-accent-border bg-accent-soft px-3 py-1 text-xs font-bold text-accent">Angular frontend</div>
          <h1 class="mt-2 text-3xl font-semibold tracking-tight">SDD Framework</h1>
        </div>
        <sdd-nav-menu [theme]="theme" (toggleTheme)="toggleTheme()"></sdd-nav-menu>
      </header>
      <router-outlet />
    </div>
  `,
})
export class AppComponent implements OnInit {
  theme: 'light' | 'dark' = 'light';

  ngOnInit(): void {
    const saved = window.localStorage.getItem('sdd-theme') as 'light' | 'dark' | null;
    this.theme = saved === 'dark' ? 'dark' : 'light';
    this.applyTheme();
  }

  toggleTheme(): void {
    this.theme = this.theme === 'light' ? 'dark' : 'light';
    window.localStorage.setItem('sdd-theme', this.theme);
    this.applyTheme();
  }

  private applyTheme(): void {
    document.body.classList.remove('light', 'dark');
    document.body.classList.add(this.theme);
  }
}
