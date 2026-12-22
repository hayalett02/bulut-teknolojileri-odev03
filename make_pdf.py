import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Preformatted, ListFlowable, ListItem
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

base = r"C:\Users\Hayalet\Documents\Default Project\odev03"
shots = os.path.join(base, "screenshots")
out = os.path.join(base, "Yasin_Kahraman_Odev_03.pdf")

# Türkçe karakterler bozulmasın diye Arial fontlarını PDF'e göm
pdfmetrics.registerFont(TTFont('Arial', r'C:\Windows\Fonts\arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold', r'C:\Windows\Fonts\arialbd.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Italic', r'C:\Windows\Fonts\ariali.ttf'))
pdfmetrics.registerFont(TTFont('Consolas', r'C:\Windows\Fonts\consola.ttf'))

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyTR', fontName='Arial', fontSize=10, leading=14, spaceAfter=7, alignment=TA_JUSTIFY))
styles.add(ParagraphStyle(name='HeadTR', fontName='Arial-Bold', fontSize=11, leading=14, spaceBefore=10, spaceAfter=5))
styles.add(ParagraphStyle(name='SmallTR', fontName='Arial', fontSize=9.5, leading=13, spaceAfter=4))
styles.add(ParagraphStyle(name='CaptionTR', fontName='Arial-Italic', fontSize=8.5, leading=11, alignment=TA_CENTER, spaceAfter=10, textColor=colors.HexColor('#444444')))
styles.add(ParagraphStyle(name='CodeTR', fontName='Consolas', fontSize=8, leading=10, backColor=colors.HexColor('#f4f4f4'), borderPadding=4, spaceAfter=7))

story = []

def P(t): story.append(Paragraph(t, styles['BodyTR']))
def H(t): story.append(Paragraph(t, styles['HeadTR']))
def S(t): story.append(Paragraph(t, styles['SmallTR']))
def C(t): story.append(Preformatted(t, styles['CodeTR']))

def bullets(items):
    story.append(ListFlowable(
        [ListItem(Paragraph(i, styles['SmallTR']), leftIndent=10) for i in items],
        bulletType='bullet', leftIndent=12, bulletFontSize=6, spaceAfter=6))

def img(name, caption, max_w=16.5*cm, max_h=9.5*cm):
    path = os.path.join(shots, name)
    if not os.path.exists(path):
        S(f"[Ekran görüntüsü bulunamadı: {name}]")
        return
    im = Image(path)
    scale = min(max_w/im.imageWidth, max_h/im.imageHeight, 1.0)
    im.drawWidth = im.imageWidth*scale
    im.drawHeight = im.imageHeight*scale
    story.append(im)
    story.append(Paragraph(caption, styles['CaptionTR']))

# --- Laravel ---
H("Laravel projesi")
P("Önce bilgisayarıma PHP 8.3 ve Composer kurup <font name='Consolas' size='9'>composer create-project laravel/laravel:^12.0</font> ile yeni bir Laravel 12 projesi açtım. Proje klasörü <font name='Consolas' size='9'>laravel-notes</font>. Basit bir &quot;Not Panosu&quot; yaptım; üç tane örnek not koydum ve aynı notları hem sayfalarda hem JSON olarak döndürüyorum.")
bullets([
    "<font name='Consolas' size='9'>/</font> : ana sayfa, not kartları ve API önizlemesi",
    "<font name='Consolas' size='9'>/notlar</font> : notların listelendiği ikinci sayfa",
    "<font name='Consolas' size='9'>/api/notlar</font> : aynı notları JSON veren uç nokta",
])
P("Rotaları <font name='Consolas' size='9'>routes/web.php</font> ve <font name='Consolas' size='9'>routes/api.php</font> içine yazdım. Üçünün de aynı veriyi kullanması için <font name='Consolas' size='9'>NoteController</font> içinde tek bir not dizisi tuttum. Sayfa tasarımını <font name='Consolas' size='9'>resources/views</font> altındaki layout, home ve notes dosyalarına koydum.")
P("Yerelde <font name='Consolas' size='9'>php artisan serve --host=127.0.0.1 --port=8000</font> ile çalıştırıp tarayıcıdan üç adresi de denedim; hepsi açıldı, API de JSON döndürdü.")

img("laravel-local-home.png", "Laravel ana sayfa (yerel test)")
img("laravel-local-notlar.png", "Laravel /notlar sayfası")
img("laravel-local-api.png", "Laravel /api/notlar JSON çıktısı")

# --- GCP ---
H("Google Cloud (Compute Engine)")
P("GCP tarafında önce proje seçtim, sonra Compute Engine için ücretsiz denemeyi başlatmaya çalıştım. Faturalandırma ekranında denemenin beklemede olduğunu, ön ödeme gerektiğini veya işlemin sürdüğünü yazıyordu. Billing &gt; Credits sayfasına baktığımda da hesapta kredi görünmüyordu (No credits to display).")
P("Bu yüzden ücretli bir sanal makine açmadım; herhangi bir GCP adresi yayınlanmadı. Ödeme/kredi sorunu düzelirse <font name='Consolas' size='9'>e2-micro</font> boyutunda bir Linux VM açıp Nginx + PHP-FPM + Composer kuracağım, proje dosyalarını atıp nginx belge kökünü Laravel'in <font name='Consolas' size='9'>public</font> klasörüne bağlayacağım. Yayın öncesinde <font name='Consolas' size='9'>APP_DEBUG=false</font> yaparım; iş bitince de VM'i silerim.")

img("gcp-billing-pending.png", "GCP faturalandırma ekranı: deneme beklemede, kredi görünmüyor")

# --- Workers ---
H("Cloudflare Workers")
P("Workers tarafında ücretsiz planın sınırlarına dokümandan baktım: günde 100.000 istek, istek başına 10 ms CPU, statik dosyalarda ek ücret yok. Bu ödev için fazlasıyla yeterli.")
P("Workers içinde PHP/Laravel çalışmadığı için aynı görünümü ve aynı üç adresi JavaScript ile tekrar yazdım. Laravel'deki örnek notları Workers koduna taşıdım, aynı kartları ve aynı JSON yanıtını ürettim. Dosya <font name='Consolas' size='9'>workers-notes/src/index.js</font>, ayar dosyası <font name='Consolas' size='9'>wrangler.toml</font>. <font name='Consolas' size='9'>npx wrangler deploy</font> ile yükledim.")
P("Yayın adresim: https://not-panosu-odev03.kahramanyasin92.workers.dev/")
P("Ana sayfayı, /notlar sayfasını ve https://not-panosu-odev03.kahramanyasin92.workers.dev/api/notlar adresini tarayıcıda açıp kontrol ettim; HTTPS üzerinden çalışıyor ve API JSON döndürüyor.")

img("workers-dashboard.png", "Cloudflare Workers yönetim ekranı")
img("workers-home.png", "Workers ana sayfa")
img("workers-notlar.png", "Workers /notlar sayfası")

# --- Karşılaştırma ---
H("Karşılaştırma")
bullets([
    "<b>Compute Engine:</b> Tam bir Linux sunucusu veriyor. PHP, Laravel, veritabanı, cron ne istersen kurabilirsin ama işletim sistemi güncellemesi, nginx ayarı, güvenlik ve kapasite işleri senin üzerinde. VM açık kaldıkça ücret devam eder.",
    "<b>Cloudflare Workers:</b> Sunucuyla uğraşmıyorsun; kodu yüklediğin anda HTTPS ile yayına giriyor ve trafik arttığında kendiliğinden ölçekleniyor. Buna karşılık PHP/Laravel çalıştırmıyor, kısa istek-yanıt işlerine uygun; uzun işler ve kalıcı veri için ek servisler gerekiyor.",
    "<b>Bu ödev için:</b> Küçük ve statik verili uygulama olduğu için Workers Free tarafında sorunsuz çalıştı. Laravel'i gerçek bir sunucuda yayınlamak istersem GCP Compute Engine daha uygun olur.",
])

# --- Bağlantılar ---
H("Bağlantılar")
bullets([
    "Kaynak kodları: https://github.com/hayalett02/bulut-teknolojileri-odev03",
    "Cloudflare Workers yayını: https://not-panosu-odev03.kahramanyasin92.workers.dev/",
    "GCP Compute Engine yayını: oluşturulmadı (yukarıdaki faturalandırma sorunu nedeniyle)",
])
P("Depoda .env, vendor, node_modules ve API anahtarı yok; sadece kaynak kodlar, ekran görüntüleri ve bu PDF var.")

doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=1.8*cm, rightMargin=1.8*cm, topMargin=1.6*cm, bottomMargin=1.6*cm)
doc.build(story)
print('OK:', out)
