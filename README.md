# Modul AI Engineering dan TAQ AI

Paket belajar berbahasa Indonesia untuk AI engineering, NLP, LLM, RAG, dan pembuatan chatbot dengan Python 3.12.

## Isi

- `Modul_AI_Engineering.pdf` — buku PDF berformat A4, dibuat dari sumber Markdown.
- `Source_Modul/Modul_AI_Engineering.md` — sumber isi bab, roadmap, glosarium, dan referensi.
- `Source_Modul/render_pdf.swift` — pembentuk PDF dengan CoreText bawaan macOS.
- `Kode_Latihan/` — contoh NumPy untuk vektor, XOR, attention, serta contoh embedding yang sudah ada.
- `Proyek_TAQ_AI/` — prototipe portofolio TAQ AI: RAG PDF lokal, chat responsif, riwayat dan manajemen dokumen, serta integrasi Ollama opsional.
- `requirements.txt` — dependensi Python untuk contoh dan proyek.
- `Daftar_Referensi.md` — dokumentasi dan publikasi ilmiah.

## Membaca dan membangun

PDF siap dibaca langsung. Untuk membangun ulang di macOS:

```bash
python3 build_module.py
swift Source_Modul/render_pdf.swift Source_Modul/Modul_AI_Engineering.md Modul_AI_Engineering.pdf
python3 Source_Modul/build_docx.py
textutil -convert docx -output Modul_AI_Engineering.docx Source_Modul/Modul_AI_Engineering.html
```

Lingkungan pengembangan:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Contoh NumPy:

```bash
python Kode_Latihan/02_vectors.py
python Kode_Latihan/08_xor_numpy.py
python Kode_Latihan/10_attention.py
python embedding.py
```

`embedding.py` menggunakan korpus mainan untuk menunjukkan PPMI, SVD, dan cosine similarity; hasilnya bukan model kata siap pakai.

## Menjalankan TAQ AI secara lokal

```bash
cd Proyek_TAQ_AI
python -m venv .venv
source .venv/bin/activate
python -m pip install -r ../requirements.txt
uvicorn app.main:app --reload
```

Buka `http://127.0.0.1:8000`. Unggah PDF teks (maksimum 15 MB). PDF hasil scan memerlukan OCR sebelum unggah. Aplikasi menyimpan percakapan dan potongan dokumen di SQLite lokal. Tanpa model lokal, mode offline menyampaikan keterbatasan dan menampilkan hasil retrieval.

Untuk jawaban generatif lokal, instal [Ollama](https://docs.ollama.com/) dan unduh model kecil yang muat pada perangkat, lalu set `OLLAMA_MODEL` (default `qwen2.5:3b`). Embedding semantik menggunakan Sentence Transformers dan mengunduh model saat pertama dijalankan; jika tidak tersedia, retrieval turun ke pencocokan kata. Pastikan RAM dan kebijakan privasi sesuai sebelum mengindeks dokumen pribadi.

Demo ini ditujukan untuk satu pengguna lokal. Sebelum dipublikasikan, tambahkan autentikasi/otorisasi, batas akses dokumen per pengguna, HTTPS, pembatasan laju, kebijakan retensi, dan pengelolaan secret. Jangan mengekspos server demo langsung ke internet.

## Batas paket

Materi ini adalah edisi belajar terstruktur, bukan pengganti dokumentasi resmi. Eksperimen dengan model/API eksternal dapat memerlukan akun, akses internet, biaya, dan penyesuaian versi. Baca lisensi model dan data sebelum penggunaan.
