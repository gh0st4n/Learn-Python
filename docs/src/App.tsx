import { useEffect, useMemo, useRef, useState } from "react";
import { findDoc, neighbours, sections } from "./content";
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

function Sidebar({
  query,
  setQuery,
  activeId,
}: {
  query: string;
  setQuery: (value: string) => void;
  activeId: string | null;
}) {
  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return sections
      .map((section) => ({
        ...section,
        docs: q
          ? section.docs.filter(
              (d) =>
                d.title.toLowerCase().includes(q) ||
                d.id.toLowerCase().includes(q),
            )
          : section.docs,
      }))
      .filter((section) => section.docs.length > 0);
  }, [query]);

  return (
    <aside className="sidebar">
      <a className="brand" href="#/">
        <h1>Learn Python</h1>
        <p>Catatan belajar dari folder src</p>
      </a>

      <input
        className="search"
        type="search"
        placeholder="Cari materi..."
        value={query}
        onChange={(event) => setQuery(event.target.value)}
        aria-label="Cari materi"
      />

      {filtered.map((section) => (
        <div key={section.id}>
          <div className="section-title">{section.title}</div>
          <ul className="nav-list">
            {section.docs.map((doc) => (
              <li key={doc.id}>
                <a
                  href={`#/${doc.id}`}
                  className={doc.id === activeId ? "active" : undefined}
                >
                  {doc.title}
                  {doc.code ? <span className="code-badge">.py</span> : null}
                </a>
              </li>
            ))}
          </ul>
        </div>
      ))}

      {filtered.length === 0 ? (
        <p style={{ color: "var(--muted)", fontSize: "0.9rem" }}>
          Tidak ada materi yang cocok.
        </p>
      ) : null}
    </aside>
  );
}

function Home() {
  return (
    <div className="home">
      <h1>Learn Python</h1>
      <p>
        Situs ini menampilkan semua catatan dari folder <code>src</code> di
        repo ini. Setiap halaman punya contoh kode Python bila tersedia.
      </p>

      {sections.map((section) => (
        <div key={section.id}>
          <h2>{section.title}</h2>
          <ul className="home-list">
            {section.docs.map((doc) => (
              <li key={doc.id}>
                <a href={`#/${doc.id}`}>{doc.title}</a>
              </li>
            ))}
          </ul>
        </div>
      ))}
    </div>
  );
}

function DocPage({ id }: { id: string }) {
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
  const { prev, next } = neighbours(doc);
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

      <nav className="doc-nav" aria-label="Navigasi materi">
        <span>
          {prev ? <a href={`#/${prev.id}`}>← {prev.title}</a> : null}
        </span>
        <span>
          {next ? <a href={`#/${next.id}`}>{next.title} →</a> : null}
        </span>
      </nav>
    </article>
  );
}

export default function App() {
  const route = useHashRoute();
  const [query, setQuery] = useState("");
  const activeId = route && findDoc(route) ? route : null;

  useEffect(() => {
    const doc = activeId ? findDoc(activeId) : undefined;
    document.title = doc ? `${doc.title} — Learn Python` : "Learn Python";
  }, [activeId]);

  return (
    <div className="layout">
      <Sidebar query={query} setQuery={setQuery} activeId={activeId} />
      <main className="content">
        {route ? <DocPage id={route} /> : <Home />}
        <footer className="footer">
          Sumber: folder <code>src</code> di repo Learn-Python ·{" "}
          <a href="https://github.com/gh0st4n/Learn-Python">GitHub</a>
        </footer>
      </main>
    </div>
  );
}
