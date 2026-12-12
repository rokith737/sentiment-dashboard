import { useState } from "react";
const API = import.meta.env.VITE_API || "http://localhost:8001";
const CLS = { POSITIVE: "pos", NEGATIVE: "neg", NEUTRAL: "neu" };

export default function App() {
  const [text, setText] = useState(
`Company reports record quarterly profits
Shares fall sharply amid market concerns
Regulators open a legal investigation into the firm
Firm launches a highly successful new product
Company announces a new office in Pune`);
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function run() {
    setLoading(true); setError("");
    try {
      const res = await fetch(`${API}/analyze`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ articles: text.split("\n").map(s => s.trim()).filter(Boolean) }),
      });
      if (!res.ok) throw new Error(`Server returned ${res.status}`);
      setData(await res.json());
    } catch (e) { setError(`Could not reach the sentiment API (${e.message}). Is the backend running on ${API}?`); }
    setLoading(false);
  }

  return (
    <main>
      <h1>News Sentiment Dashboard</h1>
      <p className="sub">Paste headlines or articles, one per line. DistilBERT classifies each.</p>
      <label htmlFor="t">Articles</label>
      <textarea id="t" rows={7} value={text} onChange={e => setText(e.target.value)} />
      <button onClick={run} disabled={loading}>{loading ? "Analysing…" : "Analyse sentiment"}</button>
      {error && <p className="err" role="alert">{error}</p>}
      {data && (<>
        <div className="stats">
          <div className="stat"><b>{data.total}</b>Analysed</div>
          {Object.entries(data.counts).map(([k, v]) => (
            <div className="stat" key={k}><b className={CLS[k]}>{v}</b>{k.charAt(0) + k.slice(1).toLowerCase()}</div>
          ))}
        </div>
        <ul>
          {data.items.map((it, i) => (
            <li key={i}>
              <div className="row"><span>{it.text}</span>
                <b className={CLS[it.sentiment]}>{it.sentiment} · {(it.confidence * 100).toFixed(0)}%</b></div>
              <div className={"bar " + CLS[it.sentiment]}><i style={{ width: `${it.confidence * 100}%`, background: "currentColor" }} /></div>
            </li>
          ))}
        </ul>
      </>)}
    </main>
  );
}
