import { Routes } from '@angular/router';

import { CreatePageComponent } from './pages/create-page.component';
import { GuidePageComponent } from './pages/guide-page.component';
import { HomePageComponent } from './pages/home-page.component';
import { OpenPageComponent } from './pages/open-page.component';
import { WorkspacePageComponent } from './pages/workspace-page.component';

export const routes: Routes = [
  { path: '', component: HomePageComponent },
  { path: 'create', component: CreatePageComponent },
  { path: 'guide', component: GuidePageComponent },
  { path: 'open', component: OpenPageComponent },
  { path: 'workspace', component: WorkspacePageComponent },
  { path: '**', redirectTo: '' },
];
