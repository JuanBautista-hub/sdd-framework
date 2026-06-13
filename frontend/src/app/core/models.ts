export interface TemplateInfo {
  type: string;
  label: string;
  description: string;
}

export interface GenerateRequest {
  project_name: string;
  backend_stack: string;
  frontend_stack: string;
  deployment_method: 'zip' | 'local';
  template_type?: string;
  local_path?: string;
  output_dir?: string;
}

export interface GenerateResponse {
  status: string;
  output: string;
  file_count: number;
  files: string[];
}

export interface WorkspaceFileResponse {
  path: string;
  content: string;
}

export type TrackingStatus = 'pending' | 'in-progress' | 'done';

export type TrackingItem = {
  id: string;
  label: string;
  path: string;
  status: TrackingStatus;
};

export type FrameworkCommandId =
  | '/brief read'
  | '/brief expand'
  | '/proposal create'
  | '/task split'
  | '/stable update'
  | '/module new'
  | '/implement'
  | '/verify'
  | '/commit suggest';

export type FrameworkCommand = {
  id: FrameworkCommandId;
  label: string;
  hint: string;
};

export type ValidationResult = {
  status: 'PASS' | 'FAIL';
  errors: string[];
  warnings: string[];
  summary: string;
};

export type TreeNode = {
  name: string;
  path: string;
  kind: 'folder' | 'file';
  children?: TreeNode[];
};
