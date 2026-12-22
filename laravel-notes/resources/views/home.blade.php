@extends('layout')

@section('title_suffix', ' · Ana Sayfa')

@section('content')
    <section class="hero">
        <span class="badge">Ana Sayfa · /</span>
        <h1>Bulut Teknolojileri Ödev 03</h1>
        <p>Laravel + GCP Compute Engine + Cloudflare Workers dağıtımı için hazırlanan örnek uygulama. Aşağıda kayıtlı notları ve JSON API uç noktasını görebilirsiniz.</p>
    </section>
    <section class="grid">
        @foreach ($notes as $note)
            <article class="card">
                <h2>{{ $note['baslik'] }}</h2>
                <p>{{ $note['icerik'] }}</p>
                <div class="meta">
                    <span class="tag">{{ $note['etiket'] }}</span>
                    <span>{{ $note['tarih'] }}</span>
                </div>
            </article>
        @endforeach
    </section>
    <section class="api-box">
        <h3>JSON Uç Noktası</h3>
        <p style="color:var(--muted);margin:0 0 12px"><code>GET /api/notlar</code> ile aynı notlar JSON formatında döner.</p>
        <pre>{{ json_encode($notes, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE) }}</pre>
    </section>
@endsection
