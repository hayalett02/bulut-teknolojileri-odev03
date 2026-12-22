<?php

namespace App\Http\Controllers;

use Illuminate\Http\JsonResponse;
use Illuminate\View\View;

class NoteController extends Controller
{
    /**
     * Örnek not verileri. Gerçek bir uygulamada veritabanından gelir;
     * bu ödevde hem Laravel hem Workers sürümünde aynı veri seti kullanılır.
     */
    private function notes(): array
    {
        return [
            [
                'id' => 1,
                'baslik' => 'GCP Compute Engine kurulumu',
                'icerik' => 'Linux VM oluşturuldu; PHP, Composer ve web sunucusu kuruldu.',
                'etiket' => 'Altyapı',
                'tarih' => '2026-12-22',
            ],
            [
                'id' => 2,
                'baslik' => 'Laravel ana sayfa ve API',
                'icerik' => 'Ana sayfa, /notlar sayfası ve /api/notlar JSON uç noktası hazır.',
                'etiket' => 'Uygulama',
                'tarih' => '2026-12-22',
            ],
            [
                'id' => 3,
                'baslik' => 'Cloudflare Workers uyarlaması',
                'icerik' => 'Aynı arayüz Workers ortamında statik varlık + JS uç nokta olarak yayınlandı.',
                'etiket' => 'Dağıtım',
                'tarih' => '2026-12-22',
            ],
        ];
    }

    public function home(): View
    {
        return view('home', [
            'notes' => $this->notes(),
            'page' => 'home',
        ]);
    }

    public function list(): View
    {
        return view('notes', [
            'notes' => $this->notes(),
            'page' => 'notes',
        ]);
    }

    public function api(): JsonResponse
    {
        $notes = $this->notes();

        return response()->json([
            'durum' => 'basarili',
            'sayi' => count($notes),
            'veriler' => $notes,
        ]);
    }
}
