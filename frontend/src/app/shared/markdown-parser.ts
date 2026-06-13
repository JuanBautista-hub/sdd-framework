function escapeHtml(text: string): string {
  return text
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;');
}

function renderInline(text: string): string {
  let html = escapeHtml(text);
  html = html.replace(/\*\*\*(.+?)\*\*\*/g, '<strong><em>$1</em></strong>');
  html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  html = html.replace(/\*(.+?)\*/g, '<em>$1</em>');
  html = html.replace(/`([^`]+)`/g, '<code>$1</code>');
  html = html.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
  html = html.replace(/!\[([^\]]*)\]\(([^)]+)\)/g, '<img src="$2" alt="$1" loading="lazy">');
  return html;
}

function renderTable(lines: string[], index: number): { html: string; consumed: number } {
  const headerLine = lines[index];
  const alignLine = lines[index + 1];
  if (!alignLine || !/^[\s:|:-]+$/.test(alignLine)) {
    return { html: '', consumed: 0 };
  }

  const headers = headerLine.split('|').map((h) => h.trim()).filter((h) => h);
  const aligns = alignLine.split('|').map((a) => a.trim()).filter((a) => a);
  const alignments = aligns.map((a) => {
    if (a.startsWith(':') && a.endsWith(':')) return 'center';
    if (a.endsWith(':')) return 'right';
    return 'left';
  });

  let html = '<table><thead><tr>';
  for (let i = 0; i < headers.length; i++) {
    html += `<th align="${alignments[i] || 'left'}">${renderInline(headers[i])}</th>`;
  }
  html += '</tr></thead><tbody>';

  let consumed = 2;
  for (let rowIdx = index + 2; rowIdx < lines.length; rowIdx++) {
    const rowLine = lines[rowIdx].trim();
    if (!rowLine.startsWith('|') || !rowLine.endsWith('|')) break;
    const cells = rowLine.split('|').map((c) => c.trim()).filter((c) => c);
    html += '<tr>';
    for (let i = 0; i < cells.length; i++) {
      html += `<td align="${alignments[i] || 'left'}">${renderInline(cells[i])}</td>`;
    }
    html += '</tr>';
    consumed++;
  }

  html += '</tbody></table>';
  return { html, consumed };
}

export function renderMarkdown(source: string): string {
  const lines = (source || '').replace(/\r\n/g, '\n').split('\n');
  const blocks: string[] = [];
  let inCodeBlock = false;
  let codeLang = '';
  let codeContent: string[] = [];
  let inBlockquote = false;
  let blockquoteLines: string[] = [];
  let listStack: { type: 'ul' | 'ol'; items: string[] }[] = [];

  const flushBlockquote = (): void => {
    if (!blockquoteLines.length) return;
    blocks.push(`<blockquote>${blockquoteLines.join('')}</blockquote>`);
    blockquoteLines = [];
    inBlockquote = false;
  };

  const flushList = (): void => {
    for (const list of listStack) {
      blocks.push(`<${list.type}>${list.items.join('')}</${list.type}>`);
    }
    listStack = [];
  };

  for (let i = 0; i < lines.length; i++) {
    const rawLine = lines[i];
    const line = rawLine.trimEnd();

    if (line.startsWith('```') && !inCodeBlock) {
      flushBlockquote();
      flushList();
      inCodeBlock = true;
      codeLang = line.slice(3).trim() || '';
      codeContent = [];
      continue;
    }

    if (line.startsWith('```') && inCodeBlock) {
      flushBlockquote();
      flushList();
      inCodeBlock = false;
      if (codeLang === 'mermaid') {
        blocks.push(`<div class="mermaid">\n${codeContent.join('\n')}\n</div>`);
      } else {
        const langAttr = codeLang ? ` class="language-${escapeHtml(codeLang)}"` : '';
        const code = escapeHtml(codeContent.join('\n'));
        blocks.push(`<pre><code${langAttr}>${code}</code></pre>`);
      }
      codeLang = '';
      continue;
    }

    if (inCodeBlock) {
      codeContent.push(rawLine);
      continue;
    }

    if (!line.trim()) {
      flushBlockquote();
      flushList();
      blocks.push('<br>');
      continue;
    }

    if (line.startsWith('> ')) {
      flushList();
      inBlockquote = true;
      blockquoteLines.push(`<p>${renderInline(line.slice(2))}</p>`);
      continue;
    }

    if (inBlockquote && !line.startsWith('> ')) {
      flushBlockquote();
    }

    if (line.startsWith('---') || line.startsWith('***') || line.startsWith('___')) {
      flushBlockquote();
      flushList();
      blocks.push('<hr>');
      continue;
    }

    if (line.startsWith('#')) {
      flushBlockquote();
      flushList();
      const match = line.match(/^(#{1,6})\s+(.+)/);
      if (match) {
        const level = match[1].length;
        blocks.push(`<h${level}>${renderInline(match[2])}</h${level}>`);
        continue;
      }
    }

    if (line.startsWith('|') && lines[i + 1]?.trim().startsWith('|')) {
      flushBlockquote();
      flushList();
      const result = renderTable(lines, i);
      if (result.consumed > 0) {
        blocks.push(result.html);
        i += result.consumed - 1;
        continue;
      }
    }

    if (line.startsWith('- ') || line.startsWith('* ')) {
      flushBlockquote();
      if (listStack.length === 0 || listStack[listStack.length - 1].type !== 'ul') {
        flushList();
        listStack.push({ type: 'ul', items: [] });
      }
      listStack[listStack.length - 1].items.push(`<li>${renderInline(line.slice(2))}</li>`);
      continue;
    }

    if (/^\d+\.\s/.test(line)) {
      flushBlockquote();
      if (listStack.length === 0 || listStack[listStack.length - 1].type !== 'ol') {
        flushList();
        listStack.push({ type: 'ol', items: [] });
      }
      listStack[listStack.length - 1].items.push(`<li>${renderInline(line.replace(/^\d+\.\s/, ''))}</li>`);
      continue;
    }

    if (line.startsWith('- [ ] ') || line.startsWith('- [x] ') || line.startsWith('- [X] ')) {
      flushBlockquote();
      flushList();
      const checked = line.startsWith('- [x]') || line.startsWith('- [X]');
      const text = renderInline(line.slice(5));
      blocks.push(`<div class="checklist-item"><input type="checkbox" disabled${checked ? ' checked' : ''}> ${text}</div>`);
      continue;
    }

    flushBlockquote();
    flushList();
    blocks.push(`<p>${renderInline(line)}</p>`);
  }

  if (inCodeBlock) {
    blocks.push(`<pre><code>${escapeHtml(codeContent.join('\n'))}</code></pre>`);
  }

  flushBlockquote();
  flushList();

  return blocks.join('\n');
}

export function fileGuide(fileName: string): string {
  if (fileName === '.spec-hub/client-brief/01_original_scope.md') {
    return 'Use this file to answer: who uses the product, what problem it solves, the main flow, the data to store, and the first useful delivery.';
  }
  if (fileName === '.spec-hub/client-brief/02_meeting_minutes.md') {
    return 'Use this file to capture sequential client clarifications after the original scope.';
  }
  if (fileName === '.spec-hub/product/vision-scope.md') {
    return 'Use this file to define the product vision, success metrics, initial scope, primary users, and the first useful delivery.';
  }
  if (fileName === '.spec-hub/product/business-rules.md') {
    return 'Use this file to capture business rules, validations, edge cases, and exceptions.';
  }
  if (fileName === '.spec-hub/business-rules/global-policies.md') {
    return 'Use this file to capture global business rules that apply across the whole system.';
  }
  if (fileName === '.spec-hub/business-rules/framework-constitution.md') {
    return 'Use this file as the execution contract: read order, stop conditions, and module/change checklists.';
  }
  if (fileName === '.spec-hub/product/architecture-minimum.md') {
    return 'Use this file to define the minimum architecture: entities, API, screens, and permissions.';
  }
  if (fileName === '.spec-hub/product/vertical-slice.md') {
    return 'Use this file to describe one complete end-to-end feature slice.';
  }
  if (fileName === '.spec-hub/product/roadmap.md') {
    return 'Use this file to sequence the work after the first vertical slice.';
  }
  if (fileName === '.spec-hub/product/modules/01_user_management/product-vision.md') {
    return 'Use this file to define the user-management module vision and KPIs.';
  }
  if (fileName === '.spec-hub/product/modules/01_user_management/business-rules.md') {
    return 'Use this file to define local user-management rules and exceptions.';
  }
  if (fileName.endsWith('user-flows.md')) {
    return 'Use this file to describe real user flows step by step, from trigger to outcome.';
  }
  if (fileName.endsWith('.md')) {
    return 'Edit this Markdown file directly and save changes back to the workspace.';
  }
  return 'Selected file is not Markdown. Preview available only.';
}
