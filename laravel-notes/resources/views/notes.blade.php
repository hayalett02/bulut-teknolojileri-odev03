@extends('layout')

@section('title_suffix', ' · Tüm Notlar')

@section('content')
    <section class="hero">
        <span class="badge">Ek Sayfa · /notlar</span>
        <h1>Tüm Notlar</h1>
        <p>Laravel projesindeki not listesi. Aynı veriler <code>/api/notlar</code> uç noktasından JSON olarak da sunulur.</p>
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
        <p style="color:var(--muted);margin:0 0 12px"><code>GET /api/notlar</code></p>
        <pre>{{ json_encode($notes, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE) }}</pre>
    </section>
@endsection
