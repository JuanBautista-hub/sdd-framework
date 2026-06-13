/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: 'class',
  content: ['./src/**/*.{html,ts}'],
  theme: {
    extend: {
      colors: {
        bg: 'var(--bg)',
        surface: 'var(--surface)',
        'surface-2': 'var(--surface-2)',
        border: 'var(--border)',
        text: 'var(--text)',
        muted: 'var(--muted)',
        accent: 'var(--accent)',
        'accent-soft': 'var(--accent-soft)',
        'accent-border': 'var(--accent-border)',
        success: 'var(--success)',
        'success-soft': 'var(--success-soft)',
        'success-border': 'var(--success-border)',
        warning: 'var(--warning)',
        'warning-soft': 'var(--warning-soft)',
        'warning-border': 'var(--warning-border)',
        error: 'var(--error)',
        'error-soft': 'var(--error-soft)',
        'error-border': 'var(--error-border)',
        'editor-bg': 'var(--editor-bg)',
        'code-bg': 'var(--code-bg)',
      },
    },
  },
  plugins: [],
};
