/**
 * Cloudflare Workers uyumlu "Not Panosu" sürümü.
 * Laravel projesindeki ana sayfa (/), ek sayfa (/notlar) ve
 * /api/notlar uç noktasının aynı görünüm ve işlevini korur.
 *
 * Not: Workers standart PHP/Laravel çalıştırmaz; arayüz HTML/CSS/JS
 * ve API uç noktası TypeScript/JavaScript ile yeniden oluşturulmuştur.
 */

const BASLANGIC_NOTLARI = [
  {
    id: 1,
    baslik: "GCP Compute Engine kurulumu",
    icerik: "Linux VM oluşturuldu; PHP, Composer ve web sunucusu kuruldu.",
    etiket: "Altyapı",
    tarih: "2026-12-22",
  },
  {
    id: 2,
    baslik: "Laravel ana sayfa ve API",
    icerik: "Ana sayfa, /notlar sayfası ve /api/notlar JSON uç noktası hazır.",
    etiket: "Uygulama",
    tarih: "2026-12-22",
  },
  {
    id: 3,
    baslik: "Cloudflare Workers uyarlaması",
    icerik: "Aynı arayüz Workers ortamında statik varlık + JS uç nokta olarak yayınlandı.",
    etiket: "Dağıtım",
    tarih: "2026-12-22",
  },
];

const STYLE = `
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
`;

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function renderPage(notes, path) {
  const isNotesPage = path === "/notlar";
  const cards = notes
    .map(
      (n) => `
      <article class="card">
        <h2>${escapeHtml(n.baslik)}</h2>
        <p>${escapeHtml(n.icerik)}</p>
        <div class="meta"><span class="tag">${escapeHtml(n.etiket)}</span><span>${escapeHtml(n.tarih)}</span></div>
      </article>`
    )
    .join("");

  return `<!doctype html>
<html lang="tr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Not Panosu${isNotesPage ? " · Tüm Notlar" : ""}</title>
  <style>${STYLE}</style>
</head>
<body>
  <header>
    <div class="brand">📝 Not <span>Panosu</span></div>
    <nav>
      <a href="/" class="${isNotesPage ? "" : "active"}">Ana Sayfa</a>
      <a href="/notlar" class="${isNotesPage ? "active" : ""}">Notlar</a>
      <a href="/api/notlar">API</a>
    </nav>
  </header>
  <main>
    <section class="hero">
      <span class="badge">${isNotesPage ? "Ek Sayfa · /notlar" : "Ana Sayfa · /"}</span>
      <h1>${isNotesPage ? "Tüm Notlar" : "Bulut Teknolojileri Ödev 03"}</h1>
      <p>${
        isNotesPage
          ? "Laravel projesindeki not listesinin Cloudflare Workers uyumlu görünümü. Aynı veriler /api/notlar uç noktasından JSON olarak da sunulur."
          : "Laravel + GCP Compute Engine + Cloudflare Workers dağıtımı için hazırlanan örnek uygulama. Aşağıda kayıtlı notları ve JSON API uç noktasını görebilirsiniz."
      }</p>
    </section>
    <section class="grid">${cards}</section>
    <section class="api-box">
      <h3>JSON Uç Noktası</h3>
      <p style="color:var(--muted);margin:0 0 12px"><code>GET /api/notlar</code> ile aynı notlar JSON formatında döner.</p>
      <pre id="api-preview">${escapeHtml(JSON.stringify(notes, null, 2))}</pre>
    </section>
  </main>
  <footer>Ödev 03 · GCP Compute Engine &amp; Cloudflare Workers karşılaştırması</footer>
  <script>
    fetch('/api/notlar').then(r => r.json()).then(d => {
      if (Array.isArray(d.veriler)) {
        document.getElementById('api-preview').textContent = JSON.stringify(d.veriler, null, 2);
      }
    }).catch(() => {});
  </script>
</body>
</html>`;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const path = url.pathname;

    if (path === "/api/notlar" || path === "/api/notes") {
      return new Response(
        JSON.stringify({ durum: "basarili", sayi: BASLANGIC_NOTLARI.length, veriler: BASLANGIC_NOTLARI }),
        {
          headers: {
            "content-type": "application/json; charset=utf-8",
            "cache-control": "no-store",
          },
        }
      );
    }

    if (path === "/" || path === "/notlar") {
      return new Response(renderPage(BASLANGIC_NOTLARI, path), {
        headers: { "content-type": "text/html; charset=utf-8" },
      });
    }

    return new Response("Sayfa bulunamadı (404)", { status: 404 });
  },
};
