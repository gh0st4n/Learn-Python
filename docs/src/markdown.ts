import { marked } from "marked";
import hljs from "highlight.js/lib/core";
import python from "highlight.js/lib/languages/python";
import bash from "highlight.js/lib/languages/bash";
import plaintext from "highlight.js/lib/languages/plaintext";

hljs.registerLanguage("python", python);
hljs.registerLanguage("py", python);
hljs.registerLanguage("bash", bash);
hljs.registerLanguage("sh", bash);
hljs.registerLanguage("plaintext", plaintext);
hljs.registerLanguage("text", plaintext);

function escapeHtml(text: string): string {
  return text
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

const renderer = {
  code({ text, lang }: { text: string; lang?: string }) {
    const language = lang && hljs.getLanguage(lang) ? lang : "plaintext";
    const body =
      language === "plaintext"
        ? escapeHtml(text)
        : hljs.highlight(text, { language }).value;
    return `<pre><code class="hljs language-${language}">${body}</code></pre>`;
  },
  link({ href, title, text }: { href?: string; title?: string | null; text: string }) {
    const safeHref = href ?? "";
    const isExternal = /^https?:\/\//.test(safeHref);
    const titleAttr = title ? ` title="${escapeHtml(title)}"` : "";
    const target = isExternal ? ' target="_blank" rel="noreferrer"' : "";
    return `<a href="${escapeHtml(safeHref)}"${titleAttr}${target}>${text}</a>`;
  },
};

marked.use({ renderer, breaks: true });

export function renderMarkdown(markdown: string): string {
  return marked.parse(markdown, { async: false }) as string;
}

export function renderCode(code: string): string {
  return hljs.highlight(code, { language: "python" }).value;
}
