import { Injectable } from '@angular/core';

import { GenerateRequest, GenerateResponse, TemplateInfo, ValidationResult, WorkspaceFileResponse } from './models';

const API_BASE = '/api';

@Injectable({ providedIn: 'root' })
export class ApiService {
  private async safeFetch(url: string, init?: RequestInit): Promise<Response | null> {
    try {
      return await fetch(url, init);
    } catch {
      return null;
    }
  }

  async generateProject(payload: GenerateRequest): Promise<Response> {
    const body = new URLSearchParams();
    Object.entries(payload).forEach(([key, value]) => {
      if (value !== undefined && value !== null && value !== '') {
        body.set(key, String(value));
      }
    });
    if (!body.get('output_dir')) {
      body.set('output_dir', '.');
    }
    const response = await this.safeFetch(`${API_BASE}/generate`, { method: 'POST', body });
    if (!response) throw new Error('Backend unavailable');
    return response;
  }

  async listWorkspaceFiles(root: string): Promise<string[]> {
    const response = await this.safeFetch(`${API_BASE}/workspace-files?root=${encodeURIComponent(root)}`);
    if (!response || !response.ok) return [];
    const payload = await response.json();
    return payload.files ?? [];
  }

  async readWorkspaceFile(root: string, path: string): Promise<WorkspaceFileResponse> {
    const response = await this.safeFetch(`${API_BASE}/workspace-file?root=${encodeURIComponent(root)}&path=${encodeURIComponent(path)}`);
    if (!response || !response.ok) {
      throw new Error(`Unable to read ${path}`);
    }
    return response.json();
  }

  async getTemplates(): Promise<TemplateInfo[]> {
    const response = await this.safeFetch(`${API_BASE}/templates`);
    if (!response || !response.ok) return [];
    return response.json();
  }

  async validate(root: string): Promise<ValidationResult> {
    const response = await this.safeFetch(`${API_BASE}/validate`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ root }),
    });
    if (!response) throw new Error('Backend unavailable');
    return response.json();
  }

  async saveWorkspaceFile(root: string, path: string, content: string): Promise<void> {
    const response = await this.safeFetch(`${API_BASE}/workspace-file`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ root, path, content }),
    });
    if (!response || !response.ok) {
      throw new Error(`Unable to save ${path}`);
    }
  }
}
