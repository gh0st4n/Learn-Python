import { marked } from "marked";
import hljs from "highlight.js/lib/core";
import python from "highlight.js/lib/languages/python";
import bash from "highlight.js/lib/languages/bash";
import plaintext from "highlight.js/lib/languages/plaintext";
import ini from "highlight.js/lib/languages/ini";
import yaml from "highlight.js/lib/languages/yaml";
import json from "highlight.js/lib/languages/json";
import xml from "highlight.js/lib/languages/xml";
import markdown from "highlight.js/lib/languages/markdown";
import shell from "highlight.js/lib/languages/shell";

import { findDoc } from "./content";

hljs.registerLanguage("python", python);
hljs.registerLanguage("py", python);
hljs.registerLanguage("bash", bash);
hljs.registerLanguage("sh", bash);
hljs.registerLanguage("shell", shell);
hljs.registerLanguage("plaintext", plaintext);
hljs.registerLanguage("text", plaintext);
hljs.registerLanguage("ini", ini);
hljs.registerLanguage("toml", ini);
hljs.registerLanguage("yaml", yaml);
hljs.registerLanguage("yml", yaml);
hljs.registerLanguage("json", json);
hljs.registerLanguage("xml", xml);
hljs.registerLanguage("markdown", markdown);
hljs.registerLanguage("md", markdown);

function escapeHtml(text: string): string {
  return text
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function slugify(text: string): string {
  return text
    .toLowerCase()
    .trim()
    .replace(/`/g, "")
    .replace(/[^\w\s-]/g, "")
    .replace(/\s+/g, "-")
    .replace(/-+/g, "-")
    .replace(/^-|-$/g, "");
}

let currentBaseId = "";

function resolveRelative(href: string, baseId: string): string {
  const [rawPath, anchor] = href.split("#", 2);
  const baseDir = baseId ? baseId.split("/").slice(0, -1).join("/") : "";
  const parts = (baseDir ? baseDir.split("/") : []).concat(
    (rawPath || "").split("/"),
  );
  const normalized: string[] = [];
  for (const part of parts) {
    if (!part || part === ".") continue;
    if (part === "..") {
      normalized.pop();
      continue;
    }
    normalized.push(part);
  }
  const resolvedPath = normalized.join("/");

  const last = normalized[normalized.length - 1] ?? "";
  const hasExtension = /\.[A-Za-z0-9]+$/.test(last);

  // Direktori: coba 00INDEX di folder itu.
  if (!hasExtension) {
    const indexId = resolvedPath ? `${resolvedPath}/00INDEX` : "00INDEX";
    if (findDoc(indexId)) {
      return `#/${indexId}${anchor ? "" : ""}`;
    }
    // Fallback ke GitHub tree.
    const url =
      "https://github.com/gh0st4n/Learn-Python/tree/main/src/" +
      normalized.map(encodeURIComponent).join("/");
    return url + (anchor ? `#${anchor}` : "");
  }

  const ext = last.split(".").pop()?.toLowerCase() ?? "";
  if (ext === "md" || ext === "py") {
    const id = resolvedPath.replace(/\.(md|py)$/, "");
    if (findDoc(id)) {
      return `#/${id}`;
    }
  }

  // File lain: URL GitHub.
  const url =
    "https://github.com/gh0st4n/Learn-Python/blob/main/src/" +
    normalized.map(encodeURIComponent).join("/");
  return url + (anchor ? `#${anchor}` : "");
}

const renderer = {
  heading({ text, depth }: { text: string; depth: number }) {
    const id = slugify(text);
    const inline = marked.parseInline(text) as string;
    return `<h${depth} id="${escapeHtml(id)}">${inline}</h${depth}>`;
  },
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
    const titleAttr = title ? ` title="${escapeHtml(title)}"` : "";

    // Anchor-only: scroll tanpa ganti route (ditangani di App).
    if (safeHref.startsWith("#") && !safeHref.startsWith("#/")) {
      const anchor = safeHref.slice(1);
      return `<a href="${escapeHtml(safeHref)}" class="anchor-link" data-anchor="${escapeHtml(anchor)}"${titleAttr}>${text}</a>`;
    }

    // Hash route internal yang sudah jadi.
    if (safeHref.startsWith("#/")) {
      return `<a href="${escapeHtml(safeHref)}"${titleAttr}>${text}</a>`;
    }

    const isExternal = /^https?:\/\//.test(safeHref) || /^mailto:/.test(safeHref);
    if (isExternal) {
      const target = /^https?:\/\//.test(safeHref)
        ? ' target="_blank" rel="noreferrer"'
        : "";
      return `<a href="${escapeHtml(safeHref)}"${titleAttr}${target}>${text}</a>`;
    }

    const resolved = resolveRelative(safeHref, currentBaseId);
    const isHash = resolved.startsWith("#/");
    const target = isHash ? "" : ' target="_blank" rel="noreferrer"';
    return `<a href="${escapeHtml(resolved)}"${titleAttr}${target}>${text}</a>`;
  },
};

marked.use({ renderer, breaks: true });

export function renderMarkdown(markdown: string, baseId?: string): string {
  currentBaseId = baseId ?? "";
  return marked.parse(markdown, { async: false }) as string;
}

export function renderCode(code: string): string {
  return hljs.highlight(code, { language: "python" }).value;
}

export function highlightCode(code: string, language: string): string {
  const lang = hljs.getLanguage(language) ? language : "plaintext";
  if (lang === "plaintext") return escapeHtml(code);
  return hljs.highlight(code, { language: lang }).value;
}
