export interface Doc {
  /** Path tanpa ekstensi, misalnya "00Basic/08list" */
  id: string;
  /** Judul dari heading pertama file, atau nama file */
  title: string;
  /** Isi file .md dalam teks mentah */
  markdown: string;
  /** Isi file .py pasangan, jika ada */
  code: string | null;
  codeName: string | null;
}

export interface Section {
  id: string;
  title: string;
  docs: Doc[];
}

const mdFiles = import.meta.glob("../../src/**/*.md", {
  query: "?raw",
  import: "default",
  eager: true,
}) as Record<string, string>;

const pyFiles = import.meta.glob("../../src/**/*.py", {
  query: "?raw",
  import: "default",
  eager: true,
}) as Record<string, string>;

const SECTION_TITLES: Record<string, string> = {
  "00Basic": "Basic Python",
  "01Data&Algoritm": "Data Structures and Algorithms",
};

function toId(path: string): string {
  return path.replace(/^\.\.\/\.\.\/src\//, "").replace(/\.(md|py)$/, "");
}

function titleOf(markdown: string, id: string): string {
  for (const line of markdown.split("\n")) {
    const match = line.match(/^#\s+(.+)$/);
    if (match) return match[1].trim();
  }
  const parts = id.split("/");
  return parts[parts.length - 1];
}

function sortKey(id: string): string {
  const base = id.split("/").pop() ?? id;
  const num = base.match(/^(\d+)/);
  return num ? `${num[1].padStart(4, "0")}-${base}` : `9999-${base}`;
}

const byId = new Map<string, Doc>();

for (const [path, markdown] of Object.entries(mdFiles)) {
  const id = toId(path);
  const codePath = Object.keys(pyFiles).find((p) => toId(p) === id);
  byId.set(id, {
    id,
    title: titleOf(markdown, id),
    markdown,
    code: codePath ? pyFiles[codePath] : null,
    codeName: codePath ? codePath.split("/").pop() ?? null : null,
  });
}

// File .py yang tidak punya pasangan .md tetap ditampilkan sebagai kode saja.
for (const [path, code] of Object.entries(pyFiles)) {
  const id = toId(path);
  if (!byId.has(id)) {
    const name = path.split("/").pop() ?? id;
    byId.set(id, {
      id,
      title: name.replace(/\.py$/, ""),
      markdown: "",
      code,
      codeName: name,
    });
  }
}

export const sections: Section[] = (() => {
  const groups = new Map<string, Doc[]>();
  for (const doc of byId.values()) {
    const sectionId = doc.id.split("/")[0];
    const list = groups.get(sectionId) ?? [];
    list.push(doc);
    groups.set(sectionId, list);
  }
  return [...groups.entries()]
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([id, docs]) => ({
      id,
      title: SECTION_TITLES[id] ?? id,
      docs: docs.sort((a, b) => sortKey(a.id).localeCompare(sortKey(b.id))),
    }));
})();

export const allDocs: Doc[] = sections.flatMap((s) => s.docs);

export function findDoc(id: string): Doc | undefined {
  return byId.get(id);
}

export function neighbours(doc: Doc): { prev: Doc | null; next: Doc | null } {
  const sectionId = doc.id.split("/")[0];
  const list = sections.find((s) => s.id === sectionId)?.docs ?? allDocs;
  const index = list.findIndex((d) => d.id === doc.id);
  return {
    prev: index > 0 ? list[index - 1] : null,
    next: index >= 0 && index < list.length - 1 ? list[index + 1] : null,
  };
}
