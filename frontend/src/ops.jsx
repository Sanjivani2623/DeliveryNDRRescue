import { useEffect, useState } from "react";
import List from "./list.jsx";
import Detail from "./detail.jsx";
import Metrics from "./metrics.jsx";
import Cost from "./cost.jsx";

export async function opsApi(path, body) {
  const headers = { Authorization: `Bearer ${sessionStorage.getItem("ops") || ""}` };
  if (body) headers["Content-Type"] = "application/json";
  const r = await fetch(`/api/ops${path}`, { headers, method: body ? "POST" : "GET", body: body && JSON.stringify(body) });
  const data = await r.json().catch(() => ({}));
  if (r.status === 401 && path !== "/login") { sessionStorage.removeItem("ops"); location.reload(); }
  if (!r.ok) throw new Error(data.detail || "Something went wrong. Try again.");
  return data;
}

function Login({ done }) {
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const submit = async (e) => {
    e.preventDefault();
    try {
      sessionStorage.setItem("ops", (await opsApi("/login", { password })).token);
      done();
    } catch (err) { setError(err.message); }
  };
  return (
    <main>
      <div className="login-wrap">
        <div className="login-card">
          <span className="mark">Dellivery</span>
          <p className="tagline">Ops console</p>
          <form onSubmit={submit}>
            <input type="password" aria-label="Password" placeholder="Password" value={password} onChange={(e) => setPassword(e.target.value)} />
            <button className="primary">Log in</button>
          </form>
          {error && <p className="error" role="alert">{error}</p>}
          <a href="#">Customer chat</a>
        </div>
      </div>
    </main>
  );
}

export default function Ops() {
  const [in_, setIn] = useState(!!sessionStorage.getItem("ops"));
  const [cid, setCid] = useState(null);
  useEffect(() => { if (in_) opsApi("/me").catch(() => {}); }, [in_]);
  if (!in_) return <Login done={() => setIn(true)} />;
  return (
    <main className="wide">
      <div className="topbar">
        <div className="brand">
          <span className="mark">Dellivery</span>
          <span className="tagline">Ops console</span>
        </div>
        <nav>
          <a href="#">Customer chat</a>
          <button className="ghost" onClick={() => { sessionStorage.removeItem("ops"); setIn(false); }}>Log out</button>
        </nav>
      </div>
      <Metrics />
      <Cost />
      {cid && <Detail key={cid} cid={cid} />}
      <List open={setCid} selected={cid} />
    </main>
  );
}
