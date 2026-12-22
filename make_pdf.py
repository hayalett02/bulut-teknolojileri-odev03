import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, Preformatted, ListFlowable, ListItem
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

base = r"C:\Users\Hayalet\Documents\Default Project\odev03"
shots = os.path.join(base, "screenshots")
out = os.path.join(base, "Yasin_Kahraman_Odev_03.pdf")

# Türkçe karakter desteği için Windows Arial fontları
pdfmetrics.registerFont(TTFont('Arial', r'C:\Windows\Fonts\arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold', r'C:\Windows\Fonts\arialbd.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Italic', r'C:\Windows\Fonts\ariali.ttf'))
pdfmetrics.registerFont(TTFont('Consolas', r'C:\Windows\Fonts\consola.ttf'))

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='TRTitle', fontName='Arial-Bold', fontSize=18, leading=22, alignment=TA_CENTER, spaceAfter=12, textColor=colors.HexColor('#0f172a')))
styles.add(ParagraphStyle(name='TRSub', fontName='Arial', fontSize=10, leading=13, alignment=TA_CENTER, spaceAfter=18, textColor=colors.HexColor('#334155')))
styles.add(ParagraphStyle(name='TRH1', fontName='Arial-Bold', fontSize=13, leading=16, spaceBefore=8, spaceAfter=6, textColor=colors.HexColor('#0b5394')))
styles.add(ParagraphStyle(name='TRH2', fontName='Arial-Bold', fontSize=10.5, leading=13, spaceBefore=6, spaceAfter=4, textColor=colors.HexColor('#1e293b')))
styles.add(ParagraphStyle(name='TRBody', fontName='Arial', fontSize=9.5, leading=12.5, spaceAfter=6, alignment=TA_JUSTIFY))
styles.add(ParagraphStyle(name='TRSmall', fontName='Arial', fontSize=8.5, leading=11, spaceAfter=4, alignment=TA_LEFT, textColor=colors.HexColor('#334155')))
styles.add(ParagraphStyle(name='TRCell', fontName='Arial', fontSize=8.5, leading=10.5))
styles.add(ParagraphStyle(name='TRCellH', fontName='Arial-Bold', fontSize=8.5, leading=10.5, textColor=colors.white))
styles.add(ParagraphStyle(name='TRCode', fontName='Consolas', fontSize=7.8, leading=9.5, backColor=colors.HexColor('#f1f5f9'), borderPadding=3, spaceAfter=6))
styles.add(ParagraphStyle(name='TRCaption', fontName='Arial-Italic', fontSize=8.5, leading=10, alignment=TA_CENTER, spaceAfter=8, textColor=colors.HexColor('#475569')))

story = []

def H1(t): story.append(Paragraph(t, styles['TRH1']))
def H2(t): story.append(Paragraph(t, styles['TRH2']))
def B(t): story.append(Paragraph(t, styles['TRBody']))
def S(t): story.append(Paragraph(t, styles['TRSmall']))
def code(t): story.append(Preformatted(t, styles['TRCode']))

def bullet(items):
    story.append(ListFlowable([ListItem(Paragraph(i, styles['TRSmall']), leftIndent=8) for i in items], bulletType='bullet', leftIndent=10, bulletFontSize=6, spaceBefore=0, spaceAfter=6))

def img(name, caption, max_w=17*cm, max_h=9.5*cm):
    path = os.path.join(shots, name)
    if not os.path.exists(path):
        S(f"[Ekran görüntüsü bulunamadı: {name}]")
        return
    im = Image(path)
    iw, ih = im.imageWidth, im.imageHeight
    scale = min(max_w/iw, max_h/ih, 1.0)
    im.drawWidth = iw*scale
    im.drawHeight = ih*scale
    story.append(im)
    story.append(Paragraph(caption, styles['TRCaption']))

# Kapak
story.append(Spacer(1, 1.2*cm))
story.append(Paragraph("BULUT TEKNOLOJİLERİ EĞİTİMİ<br/>ÖDEV 03", styles['TRTitle']))
story.append(Paragraph("Laravel Projesi: GCP ve Cloudflare Workers<br/>Hazırlayan: Yasin Kahraman &nbsp;|&nbsp; Tarih: 22.12.2026 &nbsp;|&nbsp; Seviye: Uygulamalı", styles['TRSub']))

B("<b>Özet:</b> Bu raporda basit bir Laravel web uygulaması (Not Panosu) geliştirilmiş, uygulamanın Cloudflare Workers Free planında çalışan uyumlu sürümü HTTPS üzerinden yayınlanmış ve GCP Compute Engine dağıtımı için gerekli adımlar hazırlanmıştır. GCP tarafında ücretsiz deneme etkinleştirme/ön ödeme adımı beklemede olduğu için (hesapta kredi aktif görünmediği için ücretli kaynak oluşturulmaktan kaçınılmıştır) VM oluşturma ve yayınlama adımı çalıştırılamamış; bu durum ekran görüntüsüyle belgelenmiştir.")

H2("Teslim bağlantıları")
bullet([
    "<b>Kaynak kodu (yerel Git deposu):</b> <font name='Consolas' size='8'>C:\\Users\\Hayalet\\Documents\\Default Project\\odev03</font> (Laravel + Workers kodu, .env ve node_modules/vendor hariç)",
    "<b>Cloudflare Workers yayın adresi (HTTPS):</b> https://not-panosu-odev03.kahramanyasin92.workers.dev/",
    "<b>Workers ek sayfa:</b> https://not-panosu-odev03.kahramanyasin92.workers.dev/notlar",
    "<b>Workers API uç noktası:</b> https://not-panosu-odev03.kahramanyasin92.workers.dev/api/notlar",
    "<b>GCP Compute Engine yayın adresi:</b> Ücretsiz deneme/ön ödeme beklemede olduğu için oluşturulmadı (bkz. Bölüm 2).",
])

H1("1. Laravel projesi geliştirme (20 puan)")
B("Laravel 12 kullanılarak \"Not Panosu\" adlı basit bir web uygulaması geliştirildi. Uygulama; bir ana sayfa, bir ek sayfa ve bir JSON API uç noktası içerir. Proje yerel ortamda PHP 8.3 (NTS) + Composer ile çalıştırılmış ve aynı klasör içinde Git deposuna commit edilmiştir.")
H2("Uygulama yapısı ve uç noktalar")
bullet([
    "<b>GET /</b> — Ana sayfa (not kartları + API önizlemesi).",
    "<b>GET /notlar</b> — Ek sayfa (tüm notların listesi).",
    "<b>GET /api/notlar</b> — JSON uç noktası (durum, sayı, veriler).",
    "<b>Controller:</b> app/Http/Controllers/NoteController.php (tek veri kaynağı, 3 uç noktayı besler).",
    "<b>Route'lar:</b> routes/web.php ve routes/api.php (api prefix /api).",
    "<b>Görünümler:</b> resources/views/layout.blade.php, home.blade.php, notes.blade.php.",
])
H2("Yerel test")
B("Yerel test için <font name='Consolas' size='8'>php artisan serve --host=127.0.0.1 --port=8000</font> komutu çalıştırıldı. Ana sayfa, /notlar ve /api/notlar uç noktaları HTTP 200 döndürdü ve beklenen içerik doğrulandı.")
img("laravel-local-home.png", "Şekil 1 — Laravel ana sayfa (yerel: http://127.0.0.1:8000/).")
img("laravel-local-notlar.png", "Şekil 2 — Laravel ek sayfa /notlar (yerel).")
img("laravel-local-api.png", "Şekil 3 — Laravel API uç noktası /api/notlar JSON çıktısı (yerel).")

H1("2. Google Cloud Platform üzerinde deploy (40 puan)")
B("<b>Durum (atlanan adım):</b> GCP Console'a giriş yapıldı (proje: project-74c766d0-f00b-4deb-8f3 / My First Project). Ancak ücretsiz deneme etkinleştirme ekranında <i>\"Your Free Trial is pending / Prepayment is needed or is still processing\"</i> uyarısı görüldü ve Billing &gt; Credits sayfasında aktif kredi görünmedi (\"No credits to display\"). Ödev kuralı gereği ücretli kaynak oluşturmamak ve uygun koşul yoksa bildirmek amacıyla Compute Engine VM oluşturulmadı; bu nedenle GCP deploy ve yayın adresi bu raporda yer almamaktadır.")
img("gcp-billing-pending.png", "Şekil 4 — GCP ücretsiz deneme beklemede / kredi görünmüyor (VM oluşturulmadı).")

H2("GCP'de uygulanacak adımlar (plan / çalıştırılmadı)")
B("Ücretsiz deneme aktif olduğunda aşağıdaki adımlar uygulanacaktı (ücretli kaynak oluşturmadan, e2-micro/free-tier uygun bölgede):")
code("""# 1) Compute Engine > VM instances > Create instance
#    Name: odev03-laravel, Region: us-central1, Machine: e2-micro
#    Boot disk: Debian 12 (varsayılan), Firewall: Allow HTTP

# 2) SSH ile bağlanıp bağımlılıkları kur
sudo apt update
sudo apt install -y nginx git unzip php-fpm php-cli php-mbstring php-xml \\
  php-curl php-zip php-sqlite3 php-bcmath
php -r "copy('https://getcomposer.org/installer', 'composer-setup.php');"
sudo php composer-setup.php --install-dir=/usr/local/bin --filename=composer

# 3) Projeyi aktar (git clone / scp) ve ayarları yap
cd /var/www && sudo git clone <repo-url> odev03-laravel
cd odev03-laravel/laravel-notes
composer install --no-dev --optimize-autoloader
cp .env.example .env && php artisan key:generate
# .env: APP_ENV=production, APP_DEBUG=false, APP_URL=http://<VM_IP>
sudo chown -R www-data:www-data storage bootstrap/cache

# 4) Nginx belge kökünü Laravel public dizinine yönlendir
# /etc/nginx/sites-available/laravel:
#   root /var/www/odev03-laravel/laravel-notes/public;
#   index index.php;  try_files $uri $uri/ /index.php?$query_string;
#   location ~ \\.php$ { fastcgi_pass unix:/run/php/php-fpm.sock; ... }
sudo ln -s /etc/nginx/sites-available/laravel /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx

# 5) Tarayıcıdan http://<VM_EXTERNAL_IP>/ doğrula
# 6) Kanıt alındıktan sonra VM'i sil/sonlandır (ücretli kaynak kalmamalı)""")
S("<i>Not: APP_DEBUG yayın ortamında kapatılacaktı (.env: APP_DEBUG=false). .env, şifre, anahtar veya token rapora eklenmemiştir.</i>")

H1("3. Cloudflare Workers Free üzerinde deploy (30 puan)")
H2("Ücretsiz plan koşulları (araştırma)")
B("Cloudflare Workers dokümantasyonuna göre (developers.cloudflare.com/workers/platform/pricing, son güncelleme 21.12.2026):")
bullet([
    "<b>Workers Free:</b> Günde 100.000 istek; istek başına 10 ms CPU süresi; süre (duration) için ücret yok.",
    "<b>Static asset istekleri:</b> ücretsiz ve sınırsız.",
    "<b>Workers Paid (referans):</b> aylık minimum $5; ayda 10 milyon istek dahil, ek istek/CPU ms için kullanım bazlı ücret; çıkış (egress) ve bant genişliği için ek ücret yok.",
    "Bu ödevdeki uygulama günlük 100.000 istek ve 10 ms CPU sınırının çok altında olduğu için <b>Free plan</b> yeterlidir.",
])

H2("Workers uyumlu sürüm (Laravel uyarlaması)")
B("Workers standart PHP/Laravel çalışma ortamı sunmaz. Bu nedenle aynı görünüm ve seçilen işlev korunarak uygulama yeniden oluşturuldu:")
bullet([
    "<b>Korunan işlev/görünüm:</b> Ana sayfa (/), ek sayfa (/notlar) ve JSON uç noktası (/api/notlar) — aynı not verisi ve aynı kart arayüzü.",
    "<b>Teknoloji:</b> JavaScript (Workers fetch handler) + gömülü HTML/CSS; harici sunucu/PHP yok.",
    "<b>Veri:</b> Laravel tarafındaki örnek not dizisinin aynı içeriği Workers koduna taşındı (BASLANGIC_NOTLARI).",
    "<b>Yönlendirme:</b> / ve /notlar HTML döndürür; /api/notlar JSON döndürür; diğer yollar 404.",
    "<b>Yapılandırma:</b> wrangler.toml (name=not-panosu-odev03, main=src/index.js, compatibility_date=2026-12-22).",
])
code("""// workers-notes/src/index.js (özet)
export default {
  async fetch(request) {
    const path = new URL(request.url).pathname;
    if (path === '/api/notlar') return Response.json({ durum:'basarili', sayi:3, veriler: BASLANGIC_NOTLARI });
    if (path === '/' || path === '/notlar') return new Response(renderPage(...), { headers: { 'content-type':'text/html; charset=utf-8' }});
    return new Response('Sayfa bulunamadı (404)', { status: 404 });
  }
};""")

H2("Dağıtım ve doğrulama")
B("Uygulama Wrangler CLI ile Cloudflare Workers Free planına yüklendi (<font name='Consolas' size='8'>wrangler deploy</font>). Dağıtım HTTPS workers.dev alan adına yapıldı ve tarayıcı üzerinden doğrulandı.")
bullet([
    "<b>Yayın adresi:</b> https://not-panosu-odev03.kahramanyasin92.workers.dev/",
    "<b>Çalışan uç nokta:</b> https://not-panosu-odev03.kahramanyasin92.workers.dev/api/notlar (JSON döndüğü doğrulandı).",
    "<b>Doğrulama:</b> Ana sayfa, /notlar ve /api/notlar HTTPS üzerinden açıldı; API JSON yanıtı alındı.",
])
img("workers-dashboard.png", "Şekil 5 — Cloudflare Workers yönetim ekranı (not-panosu-odev03, production, deploy kaydı).")
img("workers-home.png", "Şekil 6 — Workers üzerinde çalışan uygulama ana sayfa (HTTPS).")
img("workers-notlar.png", "Şekil 7 — Workers üzerinde çalışan ek sayfa /notlar (HTTPS).")

H1("4. Karşılaştırma ve değerlendirme (10 puan)")
H2("4.1 GCP Compute Engine vs Cloudflare Workers")
data = [
    [Paragraph('<b>Kriter</b>', styles['TRCellH']), Paragraph('<b>GCP Compute Engine (VM)</b>', styles['TRCellH']), Paragraph('<b>Cloudflare Workers</b>', styles['TRCellH'])],
    [Paragraph('Sunucu yönetimi', styles['TRCell']), Paragraph('Kullanıcı VM işletim sistemini, paket güncellemelerini, güvenlik yamalarını, web sunucusu/PHP yapılandırmasını ve süreçleri yönetir (IaaS).', styles['TRCell']), Paragraph('Sunucu/OS yönetimi yoktur; kod fonksiyon olarak çalışır. Platform çalışma zamanı, ağ ve ölçeklemeyi yönetir (serverless/FaaS).', styles['TRCell'])],
    [Paragraph('Ölçeklenebilirlik', styles['TRCell']), Paragraph('Dikey ölçek (makine tipi) veya yatay ölçek (instance group/load balancer) elle/ek yapılandırmayla yapılır; kapasite planlama gerekir.', styles['TRCell']), Paragraph('İstek bazlı otomatik ölçeklenir; ani trafik artışlarında ek sunucu kurmaya gerek kalmaz. CPU/istek ve süre sınırları vardır.', styles['TRCell'])],
    [Paragraph('Maliyet', styles['TRCell']), Paragraph('VM açık kaldığı sürece (CPU/RAM/disk/IP) ücret oluşabilir; küçük projede bile altyapı maliyeti süreklidir. Ücretsiz deneme/kredi koşulları sınırlıdır.', styles['TRCell']), Paragraph('Free planda günlük 100.000 istek ve düşük CPU için maliyet yok; Paid planda kullanım bazlı. Küçük/orta trafik için öngörülebilir.', styles['TRCell'])],
    [Paragraph('Çalışma ortamı', styles['TRCell']), Paragraph('Tam Linux ortamı: PHP/Laravel, veritabanı, dosya sistemi, cron, özel servisler çalıştırılabilir. Uzun süren işlemler uygundur.', styles['TRCell']), Paragraph('Standart PHP/Laravel çalışmaz. JS/WASM tabanlı; kısa istek-yanıt işlerinde güçlü. Kalıcı durum için KV/D1/R2 gibi servisler gerekir.', styles['TRCell'])],
    [Paragraph('Dağıtım', styles['TRCell']), Paragraph('Paket kurulumu, env ayarı, web sunucusu config, izinler ve güvenlik sertifikası gibi adımlar gerekir.', styles['TRCell']), Paragraph('Wrangler ile tek komutta deploy; HTTPS ve global edge dağıtımı varsayılan gelir.', styles['TRCell'])],
]
tbl = Table(data, colWidths=[3.2*cm, 7.0*cm, 7.0*cm])
tbl.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0b5394')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#94a3b8')),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('PADDING', (0,0), (-1,-1), 5),
]))
story.append(tbl)
story.append(Spacer(1, 0.3*cm))

H2("4.2 Laravel projesinin Workers ortamına uyarlanan bileşenleri")
bullet([
    "<b>Rotalar/işlevler korundu:</b> Laravel'deki <font name='Consolas' size='8'>/</font>, <font name='Consolas' size='8'>/notlar</font> ve <font name='Consolas' size='8'>/api/notlar</font> uç noktaları Workers'da aynı URL yapısıyla yeniden yazıldı.",
    "<b>Controller mantığı:</b> NoteController içindeki veri listesi ve JSON yanıt yapısı (durum, sayi, veriler) JS tarafındaki <font name='Consolas' size='8'>BASLANGIC_NOTLARI</font> ve fetch handler ile karşılandı.",
    "<b>Blade görünümleri:</b> layout/home/notes Blade şablonları, Workers içinde HTML string üreten <font name='Consolas' size='8'>renderPage()</font> fonksiyonuna dönüştürüldü; aynı görsel düzen ve bileşenler korundu.",
    "<b>PHP bağımlılıkları kaldırıldı:</b> Composer, Artisan, PHP-FPM, Nginx ve .env tabanlı sunucu yapılandırması Workers sürümünde gerekmedi; uygulama tek JS dosyası olarak edge'de çalıştı.",
    "<b>Veritabanı kullanılmadı:</b> Ödev kapsamındaki örnek veri statik olduğu için her iki ortamda da aynı sabit veri kümesi kullanıldı; gerçek senaryoda D1/KV gibi servislerle kalıcılık sağlanabilirdi.",
])

H1("Güvenlik ve teslim notları")
bullet([
    "Rapor/depoda <b>.env, şifre, özel anahtar, API token</b> paylaşılmamıştır; .gitignore ile vendor/node_modules/.env hariç tutulmuştur.",
    "Laravel tarafında yayın senaryosu için <b>APP_DEBUG=false</b> ve <b>APP_ENV=production</b> ayarlanması planlanmıştır.",
    "GCP'de ücretli kaynak oluşturulmadı (deneme beklemede). Kaynak oluşturulsaydı, kanıtlar alındıktan sonra VM sonlandırılacak ve raporda belirtilecekti.",
    "Cloudflare'e yükleme için kullanılan geçici API token'ı dağıtım sonrası <b>iptal edilmeli</b> (Cloudflare Dashboard &gt; My Profile &gt; API Tokens).",
])

doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=1.7*cm, rightMargin=1.7*cm, topMargin=1.5*cm, bottomMargin=1.5*cm)
doc.build(story)
print('OK:', out)
