<!doctype html>
<html lang="tr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Not Panosu@yield('title_suffix')</title>
  <style>
    :root { --bg:#0f172a; --card:#1e293b; --accent:#38bdf8; --text:#e2e8f0; --muted:#94a3b8; --border:#334155; }
    * { box-sizing:border-box; }
    body { margin:0; font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; background:var(--bg); color:var(--text); }
    header { border-bottom:1px solid var(--border); padding:20px 24px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:12px; }
    .brand { font-size:1.25rem; font-weight:700; letter-spacing:.02em; }
    .brand span { color:var(--accent); }
    nav a { color:var(--muted); text-decoration:none; margin-left:18px; font-size:.95rem; }
    nav a.active, nav a:hover { color:var(--accent); }
    main { max-width:960px; margin:0 auto; padding:36px 24px 64px; }
    .hero { background:linear-gradient(135deg,#1e293b,#0c4a6e); border:1px solid var(--border); border-radius:16px; padding:28px 32px; margin-bottom:28px; }
    .hero h1 { margin:0 0 10px; font-size:1.85rem; }
    .hero p { margin:0; color:#cbd5e1; line-height:1.6; }
    .badge { display:inline-block; background:rgba(56,189,248,.15); color:var(--accent); border:1px solid rgba(56,189,248,.4); border-radius:999px; padding:4px 12px; font-size:.8rem; margin-bottom:14px; }
    .grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(280px,1fr)); gap:16px; }
    .card { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:20px; }
    .card h2 { margin:0 0 8px; font-size:1.05rem; }
    .card p { margin:0 0 16px; color:var(--muted); line-height:1.55; font-size:.93rem; }
    .meta { display:flex; justify-content:space-between; align-items:center; font-size:.78rem; color:var(--muted); }
    .tag { background:#0ea5e9; color:#082f49; font-weight:600; border-radius:999px; padding:3px 10px; }
    .api-box { margin-top:32px; background:var(--card); border:1px solid var(--border); border-radius:12px; padding:20px; }
    .api-box h3 { margin:0 0 10px; font-size:1rem; }
    code { background:#0b1220; padding:2px 6px; border-radius:6px; color:var(--accent); }
    pre { background:#0b1220; border:1px solid var(--border); border-radius:8px; padding:14px; overflow:auto; font-size:.85rem; color:#bae6fd; }
    footer { text-align:center; color:var(--muted); font-size:.82rem; padding:24px; border-top:1px solid var(--border); }
  </style>
</head>
<body>
  <header>
    <div class="brand">📝 Not <span>Panosu</span></div>
    <nav>
      <a href="{{ route('home') }}" class="{{ $page === 'home' ? 'active' : '' }}">Ana Sayfa</a>
      <a href="{{ route('notes') }}" class="{{ $page === 'notes' ? 'active' : '' }}">Notlar</a>
      <a href="/api/notlar">API</a>
    </nav>
  </header>
  <main>
    @yield('content')
  </main>
  <footer>Ödev 03 · GCP Compute Engine &amp; Cloudflare Workers karşılaştırması</footer>
</body>
</html>
