# TAQ AI

TAQ AI adalah prototipe asisten belajar berbasis dokumen (RAG) berbahasa Indonesia. Pengguna mengunggah PDF, mengajukan pertanyaan, lalu melihat jawaban bersama rujukan nama dokumen dan halaman. Model bahasa dijalankan lewat Ollama sehingga dokumen tetap diproses di perangkat lokal.

## Fitur

- Chat responsif berbahasa Indonesia dengan percakapan yang tersimpan.
- Unggah PDF teks sampai 15 MB dan 500 halaman, dengan ekstraksi teks per halaman.
- Retrieval semantik menggunakan Sentence Transformers dan ChromaDB persisten.
- Fallback cosine berbasis SQLite, lalu pencarian kata saat dependensi embedding/vector tidak tersedia.
- Ollama opsional untuk generasi jawaban; mode offline tetap menampilkan dokumen yang ditemukan.
- Daftar dan hapus riwayat percakapan serta dokumen yang sudah diindeks.
- Indikator koneksi Ollama dan tautan dokumentasi API.
- Batas unggahan, validasi input, pesan error yang terbaca, dan sumber halaman pada jawaban.

## Menjalankan

Jalankan dari folder proyek:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r ../requirements.txt
uvicorn app.main:app --reload
```

Buka `http://127.0.0.1:8000`. API interaktif tersedia di `/docs`.

Untuk jawaban generatif, instal dan jalankan Ollama, lalu unduh model yang sesuai kapasitas perangkat. Contoh:

```bash
ollama pull qwen2.5:3b
```

Variabel lingkungan yang didukung:

| Variabel | Default | Kegunaan |
| --- | --- | --- |
| `OLLAMA_URL` | `http://localhost:11434` | Alamat server Ollama |
| `OLLAMA_MODEL` | `qwen2.5:3b` | Nama model chat di Ollama |
| `EMBEDDING_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model embedding Sentence Transformers |
| `TAQ_DB` | `Proyek_TAQ_AI/taq_ai.sqlite3` | Lokasi file SQLite |
| `LOG_LEVEL` | `INFO` | Level log aplikasi |

Sentence Transformers mengunduh model saat pertama digunakan. Tanpa model embedding, aplikasi memakai pencarian kata. Tanpa Ollama, aplikasi tidak mengarang jawaban: ia menjelaskan bahwa model tidak tersedia dan menampilkan hasil retrieval.

## Endpoint utama

| Method | Endpoint | Fungsi |
| --- | --- | --- |
| `GET` | `/health` | Status aplikasi, koneksi Ollama, dan konfigurasi model |
| `POST` | `/documents` | Unggah dan indeks PDF |
| `GET` | `/documents` | Daftar PDF beserta jumlah halaman dan potongan |
| `DELETE` | `/documents/{source}` | Hapus dokumen dari indeks |
| `POST` | `/chat` | Ajukan pertanyaan |
| `GET` | `/conversations` | Daftar percakapan |
| `GET` | `/conversations/{id}` | Baca isi percakapan |
| `DELETE` | `/conversations/{id}` | Hapus percakapan |

Data percakapan dan potongan dokumen disimpan di SQLite; indeks vektor ChromaDB berada di `vector_store/`. Nama file PDF yang sama ditolak agar dokumen lama tidak tercampur dengan unggahan baru.

## Batasan dan pengembangan berikutnya

Ini adalah proyek portofolio lokal untuk satu pengguna. Belum ada autentikasi, isolasi data antar pengguna, OCR PDF hasil scan, streaming token, ekspor chat, atau evaluasi kualitas retrieval otomatis. Jangan mengekspos server demo langsung ke internet tanpa autentikasi, otorisasi, rate limit, HTTPS, kebijakan retensi, dan pengelolaan secret. Jawaban model lokal dapat keliru; periksa kembali sumber halaman.

Lisensi dan kebutuhan RAM model perlu diperiksa sebelum distribusi atau penggunaan dokumen pribadi.
