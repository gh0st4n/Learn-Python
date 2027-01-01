import { useEffect, useRef, useState } from "react";
import { findDoc, sections } from "./content";
import Roadmap from "./Roadmap";
import { stages, path } from "./roadmap";
import { highlightCode, renderCode, renderMarkdown } from "./markdown";

function useHashRoute(): string {
  const [route, setRoute] = useState(() =>
    decodeURIComponent(window.location.hash.replace(/^#\/?/, "")),
  );

  useEffect(() => {
    const onChange = () => {
      setRoute(decodeURIComponent(window.location.hash.replace(/^#\/?/, "")));
      window.scrollTo({ top: 0 });
    };
    window.addEventListener("hashchange", onChange);
    return () => window.removeEventListener("hashchange", onChange);
  }, []);

  return route;
}

function Sidebar({ query, setQuery, activeId, done }: {
  query: string;
  setQuery: (value: string) => void;
  activeId: string | null;
  done: Set<string>;
}) {
  const q = query.trim().toLowerCase();
  return (
    <aside className="sidebar">
      <a className="brand" href="#/">
        <h1>Learn Python</h1>
        <p>Kembali ke learning path</p>
      </a>
      <input className="search" type="search" placeholder="Cari materi..." value={query}
        onChange={(e) => setQuery(e.target.value)} aria-label="Cari materi" />
      {stages.map((stage) => {
        const all = [[stage.title, stage.id], ...stage.groups.flatMap((g) => g.nodes)];
        const shown = all.filter(([label, id]) => `${label} ${id}`.toLowerCase().includes(q));
        if (!shown.length) return null;
        const here = all.some(([, id]) => id === activeId);
        return (
          <details key={`${stage.id}-${here}-${q !== ""}`} open={here || q !== ""}>
            <summary>{stage.title}</summary>
            <ul className="nav-list">
              {shown.map(([label, id]) => (
                <li key={id}>
                  <a href={`#/${id}`} className={id === activeId ? "active" : done.has(id) ? "done" : undefined}>{label}</a>
                </li>
              ))}
            </ul>
          </details>
        );
      })}
    </aside>
  );
}

function DocPage({ id, done, toggle }: { id: string; done: Set<string>; toggle: (id: string) => void }) {
  const doc = findDoc(id);
  const docRef = useRef<HTMLDivElement>(null);
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    setCopied(false);
  }, [id]);

  useEffect(() => {
    const container = docRef.current;
    if (!container) return;
    const handler = (event: MouseEvent) => {
      const target = (event.target as HTMLElement).closest(
        "a.anchor-link",
      ) as HTMLAnchorElement | null;
      if (!target) return;
      event.preventDefault();
      const anchor = target.dataset.anchor;
      if (!anchor) return;
      const el = document.getElementById(anchor);
      if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
    };
    container.addEventListener("click", handler);
    return () => container.removeEventListener("click", handler);
  }, [id]);

  if (!doc) {
    return (
      <div className="notfound">
        <h1>Halaman tidak ditemukan</h1>
        <p>
          Materi <code>{id}</code> tidak ada. Kembali ke{" "}
          <a href="#/">daftar materi</a>.
        </p>
      </div>
    );
  }

  const html = doc.markdown ? renderMarkdown(doc.markdown, doc.id) : "";
  const at = path.findIndex(([, p]) => p === doc.id);
  const prev = at > 0 ? path[at - 1] : null;
  const next = at >= 0 ? path[at + 1] ?? null : null;
  const section = sections.find((s) => s.id === doc.id.split("/")[0]);

  async function copyCode() {
    if (!doc || !doc.code) return;
    try {
      await navigator.clipboard.writeText(doc.code);
      setCopied(true);
    } catch {
      setCopied(false);
    }
  }

  return (
    <article>
      <div className="crumb">
        {section ? section.title : ""} / {doc.title}
      </div>

      {html ? (
        <div
          className="doc"
          ref={docRef}
          dangerouslySetInnerHTML={{ __html: html }}
        />
      ) : (
        <div className="doc" ref={docRef} />
      )}

      {doc.examples && doc.examples.length > 0 ? (
        <section className="examples">
          <h2>File contoh</h2>
          {doc.examples.map((ex) => (
            <div key={ex.name} className="example-file">
              <div className="file-name">{ex.name}</div>
              <pre>
                <code
                  className={`hljs language-${ex.language}`}
                  dangerouslySetInnerHTML={{
                    __html: highlightCode(ex.content, ex.language),
                  }}
                />
              </pre>
            </div>
          ))}
        </section>
      ) : null}

      {doc.code ? (
        <section className="code-block">
          <h2>Kode Python</h2>
          <span className="file-name">{doc.codeName}</span>
          <div>
            <button type="button" className="copy-btn" onClick={copyCode}>
              {copied ? "Tersalin" : "Salin kode"}
            </button>
          </div>
          <pre>
            <code
              className="hljs language-python"
              dangerouslySetInnerHTML={{ __html: renderCode(doc.code) }}
            />
          </pre>
        </section>
      ) : null}

      {at >= 0 ? (
        <button type="button" className="copy-btn" aria-pressed={done.has(doc.id)} onClick={() => toggle(doc.id)}>
          {done.has(doc.id) ? "Batalkan tanda selesai" : "Tandai selesai"}
        </button>
      ) : null}

      <nav className="doc-nav" aria-label="Navigasi materi">
        <span>
          {prev ? <a href={`#/${prev[1]}`}>← {prev[0]}</a> : null}
        </span>
        <span>
          {next ? <a href={`#/${next[1]}`}>{next[0]} →</a> : null}
        </span>
      </nav>
    </article>
  );
}

export default function App() {
  const route = useHashRoute();
  const [query, setQuery] = useState("");
  const activeId = route && findDoc(route) ? route : null;
  const [done, setDone] = useState<Set<string>>(() => {
    try {
      return new Set<string>(JSON.parse(localStorage.getItem("learn-python-done") ?? "[]"));
    } catch {
      return new Set<string>();
    }
  });
  const toggle = (id: string) => {
    const next = new Set(done);
    if (!next.delete(id)) next.add(id);
    setDone(next);
    try {
      localStorage.setItem("learn-python-done", JSON.stringify([...next]));
    } catch {
      /* penyimpanan diblokir: progres hanya untuk sesi ini */
    }
  };

  useEffect(() => {
    const doc = activeId ? findDoc(activeId) : undefined;
    document.title = doc ? `${doc.title} — Learn Python` : "Learn Python";
  }, [activeId]);

  return (
    <div className={route ? "layout" : "layout home-layout"}>
      {route ? <Sidebar query={query} setQuery={setQuery} activeId={activeId} done={done} /> : null}
      <main className="content">
        {route ? <DocPage id={route} done={done} toggle={toggle} /> : <Roadmap done={done} />}
        <footer className="footer">
          Sumber: folder <code>src</code> di repo Learn-Python ·{" "}
          <a href="https://github.com/gh0st4n/Learn-Python">GitHub</a>
        </footer>
      </main>
    </div>
  );
}
