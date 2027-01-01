import { stages, path } from "./roadmap";

export default function Roadmap({ done }: { done: Set<string> }) {
  const count = path.filter(([, id]) => done.has(id)).length;
  const next = path.find(([, id]) => !done.has(id));
  const link = (label: string, id: string, cls: string) => (
    <a key={id} href={`#/${id}`} className={done.has(id) ? `${cls} done` : cls}>{label}</a>
  );
  return (
    <div className="roadmap">
      <h1>Learn Python</h1>
      <p>Ikuti garis dari atas ke bawah. {count} dari {path.length} materi selesai.</p>
      <progress value={count} max={path.length} />
      {next ? <p><a href={`#/${next[1]}`}>{count ? "Lanjutkan" : "Mulai"}: {next[0]}</a></p> : null}
      <ol>
        {stages.map((s) => (
          <li key={s.id} className={s.groups.length ? "stage" : "stage solo"}>
            {link(s.title, s.id, "topic")}
            {s.groups.length ? (
              <div className="branch">
                {s.groups.map((g, i) => (
                  <div className="group" key={i}>
                    {g.name ? <span>{g.name}</span> : null}
                    {g.nodes.map(([l, id]) => link(l, id, "sub"))}
                  </div>
                ))}
              </div>
            ) : null}
          </li>
        ))}
      </ol>
    </div>
  );
}
