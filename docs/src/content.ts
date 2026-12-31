export interface ExampleFile {
  /** Path relatif terhadap folder modul, misalnya "example/black/pyproject.toml" */
  name: string;
  /** Isi file */
  content: string;
  /** Bahasa untuk highlight */
  language: string;
}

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
  /** File contoh di folder example/, jika ada */
  examples: ExampleFile[];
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

const exampleFiles = import.meta.glob("../../src/**/example/**/*", {
  query: "?raw",
  import: "default",
  eager: true,
}) as Record<string, string>;

const SECTION_TITLES: Record<string, string> = {
  "00Basic": "Basic Python",
  "01Data&Algorithm": "Data Structures and Algorithms",
  "02OOP": "Object Oriented Programming",
  "03PackageManagers": "Package Managers",
  "04CommonPackages": "Common Packages",
  "05ListComprehensions": "List Comprehensions",
  "06GeneratorExpressions": "Generator Expressions",
  "07Paradigms": "Paradigms",
  "08ContextManager": "Context Manager",
  "09Learn-a-Framework": "Learn a Framework",
  "10Concurrency": "Concurrency",
  "11StaticTyping": "Static Typing",
  "12CodeFormatting": "Code Formatting",
  "13FileHandling": "File Handling",
  "14Testing": "Testing",
};

function toId(path: string): string {
  return path.replace(/^\.+\/\.+\/src\//, "").replace(/\.(md|py)$/, "");
}

function titleOf(markdown: string, id: string): string {
  for (const line of markdown.split("\n")) {
    const match = line.match(/^#\s+(.+)$/);
    if (match) return match[1].trim();
  }
  const parts = id.split("/");
  return parts[parts.length - 1];
}

function sortKey(id: string): number {
  const base = id.split("/").pop() ?? id;
  if (base === "00INDEX") return 0;
  if (base === "00INTRO") return 1;
  const num = base.match(/^(\d+)/);
  if (num) return 2 + parseInt(num[1], 10);
  return 10000;
}

function extToLanguage(ext: string): string {
  switch (ext) {
    case "py":
      return "python";
    case "sh":
    case "bash":
      return "bash";
    case "json":
      return "json";
    case "toml":
    case "ini":
    case "cfg":
    case "env":
      return "ini";
    case "yml":
    case "yaml":
      return "yaml";
    case "xml":
      return "xml";
    case "md":
      return "markdown";
    case "rst":
      return "markdown";
    default:
      return "plaintext";
  }
}

function parentModuleId(examplePath: string): string {
  const parts = examplePath.split("/");
  const exIdx = parts.indexOf("example");
  const moduleFolder = parts.slice(0, exIdx).join("/");
  const after = parts.slice(exIdx + 1);
  let moduleName = "";
  if (after.length > 1) {
    moduleName = after[0];
  } else {
    // Cari satu-satunya .md materi di folder modul induk.
    const candidates = Object.keys(mdFiles)
      .map((p) => p.replace(/^\.\.\/\.\.\/src\//, ""))
      .filter((rel) => {
        if (rel.split("/").includes("example")) return false;
        if (!rel.startsWith(moduleFolder + "/")) return false;
        const rest = rel.slice(moduleFolder.length + 1);
        return !rest.includes("/") && rest.endsWith(".md");
      })
      .map((rel) => rel.split("/").pop()!.replace(/\.md$/, ""));
    if (candidates.length === 1) {
      moduleName = candidates[0];
    } else if (candidates.includes(parts[exIdx - 1])) {
      moduleName = parts[exIdx - 1];
    } else if (candidates.length > 0) {
      moduleName = candidates[0];
    } else {
      moduleName = parts[exIdx - 1];
    }
  }
  return `${moduleFolder}/${moduleName}`;
}

const isExamplePath = (p: string) => p.split("/").includes("example");

const byId = new Map<string, Doc>();

// Kumpulkan file contoh per modul induk.
const examplesByParent = new Map<string, ExampleFile[]>();
for (const [path, content] of Object.entries(exampleFiles)) {
  const rel = path.replace(/^\.+\/\.+\/src\//, "");
  if (!rel) continue;
  const parts = rel.split("/");
  const parentId = parentModuleId(rel);
  const displayName = rel.slice(rel.indexOf("example/"));
  const ext = parts[parts.length - 1].split(".").pop()?.toLowerCase() ?? "";
  const list = examplesByParent.get(parentId) ?? [];
  list.push({ name: displayName, content, language: extToLanguage(ext) });
  examplesByParent.set(parentId, list);
}

for (const [path, markdown] of Object.entries(mdFiles)) {
  if (isExamplePath(path)) continue;
  const id = toId(path);
  const codePath = Object.keys(pyFiles).find(
    (p) => !isExamplePath(p) && toId(p) === id,
  );
  byId.set(id, {
    id,
    title: titleOf(markdown, id),
    markdown,
    code: codePath ? pyFiles[codePath] : null,
    codeName: codePath ? codePath.split("/").pop() ?? null : null,
    examples: examplesByParent.get(id) ?? [],
  });
}

// File .py yang tidak punya pasangan .md tetap ditampilkan sebagai kode saja
// (di luar folder example/).
for (const [path, code] of Object.entries(pyFiles)) {
  if (isExamplePath(path)) continue;
  const id = toId(path);
  if (!byId.has(id)) {
    const name = path.split("/").pop() ?? id;
    byId.set(id, {
      id,
      title: name.replace(/\.py$/, ""),
      markdown: "",
      code,
      codeName: name,
      examples: examplesByParent.get(id) ?? [],
    });
  }
}

// Tambahkan contoh ke doc yang sudah ada (jika belum terisi).
for (const doc of byId.values()) {
  if (doc.examples.length === 0) {
    const ex = examplesByParent.get(doc.id);
    if (ex) doc.examples = ex;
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
      docs: docs.sort((a, b) => {
        const ra = sortKey(a.id);
        const rb = sortKey(b.id);
        if (ra !== rb) return ra - rb;
        return a.id.localeCompare(b.id);
      }),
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
