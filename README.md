# Video Studio

Lingkungan untuk membuat video **per adegan**, mereview-nya di **Video Breakdown Sheet**,
dan mengedit bagian mana pun (voice over, SFX, latar, efek visual, teks, musik, durasi)
**sampai ke detiknya**, tanpa pernah mengulang dari awal.

## Cara kerjanya

```
project.json  ──►  tiap adegan dibuat sendiri-sendiri  ──►  digabung  ──►  audio dicampur  ──►  out/<nama>-v004.mp4
   (resep)          (voice over → visual → efek/caption)                  (VO + SFX + musik)
```

- **Satu resep:** semua isi video ada di `projects/<nama>/project.json`.
- **Tiap langkah disimpan (cache):** mengubah SFX di detik 0:12 hanya mencampur ulang audio
  (beberapa detik). Mengubah efek di adegan 3 hanya membuat ulang adegan 3.
- **Kalau ada yang gagal:** adegan lain tetap jadi. Adegan yang gagal memakai versi bagus
  terakhirnya (atau layar merah bertuliskan errornya), dan errornya muncul di `status` dan di sheet.
- **Setiap render adalah versi baru:** `history/v001`, `v002`, … Bisa kembali ke versi mana pun
  dengan `restore`.

## Review di sheet

Buka Video Breakdown Sheet (link ada di `sheet.json`). Di sana ada:
- video lengkap dan klip per adegan,
- timeline multi-track (adegan, voice over, SFX, efek, catatan); klik di detik mana pun
  untuk menaruh catatan di waktu itu,
- untuk tiap adegan: waktu mulai dan selesai, gambar, deskripsi, kalimat voice over, daftar
  SFX dan efek dengan detiknya, dan kotak **Arahan kamu**.

Tulis catatan, pilih bagiannya, simpan. Lalu bilang ke Claude:

> Kerjakan catatan sheet untuk proyek demo

Claude membaca catatanmu, mengubah hanya bagian itu, merender versi baru, memperbarui sheet,
dan menandai tiap catatan **selesai** dengan penjelasan singkat.

## Perintah

```bash
python3 studio.py new nama-proyek --size 9x16      # proyek baru (16x9 atau 9x16)
python3 studio.py status demo                      # timeline + status tiap adegan
python3 studio.py render demo --note "ganti SFX"   # render (hanya yang berubah)
python3 studio.py render demo --only s03           # hanya adegan s03
python3 studio.py preview demo s03                 # satu adegan dengan suaranya
python3 studio.py history demo                     # daftar versi
python3 studio.py restore demo v002                # kembali ke versi 2
python3 studio.py render demo --quality high       # render akhir kualitas tinggi
```

## Batasan saat ini

- **Voice over:** pilihan mesin di `tts.engine` (panduan lengkap: skill `voice-over-indonesia`):
  - `edge` (edge-tts, suara `id-ID-ArdiNeural`): natural dan energik, gratis tanpa key.
    Perlu `pip install edge-tts` dan host `speech.platform.bing.com` diizinkan.
  - `mbrola` (suara pria Indonesia `mb-id1`) dengan `fx: "deep"`: suara pria berat, offline.
    Tetap terdengar sintetis. Perlu paket `mbrola` dan `mbrola-id1`
    (`apt-get install -y mbrola mbrola-id1`).
  - `google`: Google Cloud TTS (mis. `id-ID-Chirp3-HD-Puck`, energik), jauh lebih natural. Perlu API key.
    Selama key belum ada, `tts.fallback` dipakai otomatis.
  - `espeak`: draft paling cepat, terdengar seperti robot.
  Satu adegan bisa punya beberapa kalimat di detik tertentu: `vo.lines: [{text, at}]`.
  Ejaan khusus untuk pelafalan: `tts.say: {"kata": "ejaan"}`.
  Untuk hasil terbaik, rekam suaramu sendiri, taruh di `media/`, lalu isi `vo.file`.
- **SFX:** 18 suara bawaan dari sintesis (whoosh, pop, impact, riser, glitch, stamp, chime,
  kaching, bounce, …). `rate` mengubah nada, `dur` memotong panjangnya.
  Untuk suara yang lebih bagus, taruh file wav/mp3 di `media/` dan pakai path-nya.
- **Musik:** `synth: "upbeat"` (pop ceria), `synth: "lofi"` (santai), `synth: "pad"`, atau file musikmu sendiri
  (`music.file`). `muffle_until` membuat musik teredam sampai detik tertentu.
- **Transisi** antar adegan berupa potongan langsung (efek fade-in/fade-out bisa dipakai di
  awal atau akhir adegan).
