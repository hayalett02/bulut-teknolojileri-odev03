# Bulut Teknolojileri — Ödev 03 (Not Panosu)

Laravel 12 tabanlı basit "Not Panosu" uygulaması, Cloudflare Workers Free uyarlaması ve GCP Compute Engine dağıtım planı.

## İçerik

| Klasör / Dosya | Açıklama |
| --- | --- |
| `laravel-notes/` | Laravel 12 projesi: `/`, `/notlar`, `/api/notlar` |
| `workers-notes/` | Cloudflare Workers Free uyumlu JS sürümü (aynı arayüz ve API) |
| `screenshots/` | Yerel Laravel ve Workers doğrulama ekran görüntüleri |
| `Yasin_Kahraman_Odev_03.pdf` | Teslim raporu (açıklamalar, karşılaştırma, ekran görüntüleri) |
| `make_pdf.py` | Raporu üreten betik (ReportLab, gömülü Arial TTF) |

## Uç noktalar

- `GET /` — Ana sayfa (not kartları + API önizlemesi)
- `GET /notlar` — Ek sayfa (tüm notlar)
- `GET /api/notlar` — JSON API (`durum`, `sayi`, `veriler`)

## Yerel çalıştırma (Laravel)

```bash
cd laravel-notes
composer install
cp .env.example .env
php artisan key:generate
php artisan serve
# http://127.0.0.1:8000
```

## Cloudflare Workers deploy

```bash
cd workers-notes
npm install
# CLOUDFLARE_API_TOKEN ve CLOUDFLARE_ACCOUNT_ID ortam değişkenlerini ayarlayın
npx wrangler deploy
```

Canlı adres: https://not-panosu-odev03.kahramanyasin92.workers.dev

## Güvenlik

`.env`, `vendor/`, `node_modules/` ve API token'ları depoya eklenmez. Yayın ortamında `APP_DEBUG=false` kullanılmalıdır.
