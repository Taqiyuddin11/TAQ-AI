# AI Engineering: Panduan Lengkap Membangun AI Chatbot dengan Python
## Panduan belajar profesional · Python 3.12 · Edisi 1

> Modul ini bergerak dari dasar AI menuju aplikasi TAQ AI. Semua contoh dan dataset toy ditujukan untuk pembelajaran; validasi dan pengamanan tetap diperlukan sebelum produksi.

## Cara menggunakan modul
Belajar berurutan, jalankan kode, catat hasil, lalu kerjakan evaluasi sebelum membaca kunci di lampiran. Bagian yang memakai API, model besar, atau paket tambahan diberi catatan kebutuhan.

## Daftar isi
- BAGIAN I · FUNDAMENTAL ARTIFICIAL INTELLIGENCE
  - 1. Pengenalan Artificial Intelligence
  - 2. Matematika untuk Artificial Intelligence
  - 3. Python Programming untuk AI
- BAGIAN II · MACHINE LEARNING
  - 4. Fundamental Machine Learning
  - 5. Algoritma Machine Learning
  - 6. Evaluasi Model Machine Learning
- BAGIAN III · DEEP LEARNING
  - 7. Fundamental Neural Network
  - 8. Membangun Neural Network dari Nol
  - 9. Deep Learning dengan PyTorch
- BAGIAN IV · NATURAL LANGUAGE PROCESSING
  - 10. Fundamental NLP
  - 11. Word Embedding
  - 12. Recurrent Neural Network
  - 13. Attention Mechanism
  - 14. Transformer Architecture
- BAGIAN V · LARGE LANGUAGE MODEL
  - 15. Memahami Large Language Model
  - 16. Ekosistem LLM
  - 17. Fine-Tuning LLM
- BAGIAN VI · MEMBANGUN AI CHATBOT
  - 18. Fundamental Chatbot Engineering
  - 19. Prompt Engineering
  - 20. Retrieval-Augmented Generation
  - 21. Vector Database
  - 22. AI Agent dan Tool Calling
- BAGIAN VII · BACKEND DAN APLIKASI
  - 23. Backend AI dengan FastAPI
  - 24. Database dan Conversation Memory
  - 25. Frontend Chatbot
  - 26. Deployment dan Production
  - 27. Keamanan dan Evaluasi Chatbot
- BAGIAN VIII · PROYEK AKHIR
  - 28. Proyek TAQ AI: Asisten Belajar dan Dokumen

## Roadmap pembelajaran 24 minggu

| Minggu | Materi dan target | Praktik/proyek | Indikator penguasaan |
|---:|---|---|---|
| 1 | AI & etika: Peta jenis AI | Klasifikasi contoh | Jelaskan batas tiap jenis |
| 2 | Python dasar: Variabel, kontrol, fungsi | CLI konversi | Fungsi dan error handling |
| 3 | Python data: NumPy, Pandas, plot | Analisis CSV | Baca dan visualisasikan data |
| 4 | Matematika I: Vektor dan matriks | Cosine NumPy | Hitung dot product |
| 5 | Matematika II: Probabilitas dan gradien | Simulasi sederhana | Terangkan gradient descent |
| 6 | ML dasar: Split, leakage, pipeline | Baseline klasifikasi | Split tanpa kebocoran |
| 7 | ML algoritma: Regresi, pohon, ensemble | Bandingkan model | Pilih model beralasan |
| 8 | Evaluasi: Metrik dan CV | Analisis confusion matrix | Pilih metrik sesuai risiko |
| 9 | Neural network: Neuron dan loss | Diagram MLP | Jelaskan forward pass |
| 10 | Backprop: Gradien | XOR NumPy | Prediksi XOR benar |
| 11 | PyTorch: Tensor dan loop | Classifier kecil | Training/validation terpisah |
| 12 | NLP: Token, BoW, TF-IDF | Sentimen baseline | Analisis fitur dan kesalahan |
| 13 | Embedding: PPMI dan similarity | Pencarian kata | Jelaskan cosine |
| 14 | RNN & attention: Urutan, QKV | Attention mini | Terangkan shape dan mask |
| 15 | Transformer: Encoder/decoder | Toy next-token | Bedakan keluarga model |
| 16 | LLM: Token, konteks, inference | Eksperimen model lokal/API | Catat batas dan biaya |
| 17 | Model adaptasi: SFT, LoRA, quantization | Rencana eksperimen | Pilih RAG/fine-tune |
| 18 | Chatbot: History dan prompt | CLI chat | Sesi terisolasi |
| 19 | Prompt & keamanan: Injection dan schema | Prompt test set | Validasi output |
| 20 | RAG I: PDF dan chunk | Ekstrak halaman | Metadata sumber terjaga |
| 21 | RAG II: Embedding dan retrieval | Recall@k | Ukur retrieval |
| 22 | Agent: Tool aman | Kalkulator allowlist | Batas tool teruji |
| 23 | Backend/frontend: FastAPI dan UI | Integrasi lokal | Endpoint dan UI berjalan |
| 24 | Capstone: TAQ AI | Demo/evaluasi/deploy | Sumber, sesi, error, evaluasi terdokumentasi |


# BAGIAN I · FUNDAMENTAL ARTIFICIAL INTELLIGENCE

## 1. Pengenalan Artificial Intelligence

### Tujuan pembelajaran
Memetakan AI sebagai bidang rekayasa; membedakannya dari ML, deep learning, dan AI generatif.

### Konsep dasar dan pendalaman
Artificial Intelligence (AI) adalah bidang yang merancang sistem untuk melakukan tugas yang biasanya membutuhkan kemampuan kognitif manusia, seperti memahami bahasa, mengenali pola, atau merencanakan tindakan. AI bukan satu algoritma ajaib. Sebuah sistem AI terdiri dari data, representasi, algoritma, perangkat komputasi, dan pengukuran keberhasilan. Analoginya seperti dapur: data adalah bahan, model adalah resep, komputasi adalah alat, dan evaluasi adalah orang yang mencicipi hasilnya.

Machine Learning (ML) adalah bagian AI yang mempelajari pola dari contoh, bukan hanya mengikuti aturan yang ditulis satu per satu. Deep Learning memakai jaringan saraf berlapis untuk mempelajari representasi bertingkat. Generative AI menghasilkan konten baru, misalnya teks atau gambar; banyak sistem generatif modern menggunakan deep learning, tetapi keduanya bukan istilah yang identik. Weak atau narrow AI dirancang untuk tugas terbatas. Artificial General Intelligence (AGI) adalah gagasan sistem dengan kemampuan umum lintas tugas; belum ada definisi operasional tunggal maupun bukti bahwa sistem masa kini telah mencapainya.

Sejarah AI mengalami periode optimisme, musim dingin AI saat pendanaan dan ekspektasi turun, lalu kemajuan yang ditopang data, komputasi, dan algoritma. Tonggak penting mencakup perceptron, backpropagation, ImageNet, attention, Transformer, dan model bahasa besar. Sistem modern tetap memiliki batas: dapat keliru, sensitif terhadap data, dan tidak otomatis memahami kebenaran seperti manusia. Dalam praktik, rumuskan tugas, ukur hasil, periksa dampak, dan sediakan jalur koreksi manusia.

### Analogi, ilustrasi, atau pertanyaan pemantik
Klasifikasikan tiga contoh: filter spam, prediksi harga rumah, dan asisten penulis. Jelaskan data masukan, keluaran, metrik, dan risiko tiap sistem.

### Visualisasi, rumus, atau kasus
Peta konsep: AI ⊃ ML ⊃ Deep Learning; AI generatif adalah keluarga pendekatan yang beririsan, bukan sinonim seluruh AI.

### Implementasi dan praktik
Python tidak diperlukan pada bab ini; praktikkan dengan mengklasifikasikan contoh sistem berdasarkan input, prediksi, dan biaya kesalahan.

### Output dan analisis
Contoh: filter spam memprioritaskan recall bila email berbahaya sangat mahal terlewat, tetapi precision penting agar email sah tidak dibuang.

### Kesalahan umum
Kesalahan umum: menyebut sistem berbasis aturan sebagai ML. Tanyakan apakah parameter dipelajari dari data atau ditulis eksplisit.

### Rangkuman
AI adalah sistem rekayasa dengan tujuan terukur. Pilihan data, metrik, dan pengawasan manusia sama pentingnya dengan model.

### Latihan mandiri
Tulis definisi AI Anda sendiri; bandingkan AI dan ML; pilih satu aplikasi dan identifikasi kegagalan yang mungkin terjadi.

### Evaluasi dan kunci ringkas
Uji pemahaman: Apa perbedaan supervised learning dan generative AI? Kunci: supervised adalah cara belajar dari label; generative menjelaskan tujuan menghasilkan sampel/konten.

### Referensi
Russell & Norvig, Artificial Intelligence: A Modern Approach; [Stanford AI Index](https://aiindex.stanford.edu/report/).

## 2. Matematika untuk Artificial Intelligence

### Tujuan pembelajaran
Menghubungkan vektor, matriks, probabilitas, turunan, dan kesamaan kosinus dengan operasi model.

### Konsep dasar dan pendalaman
Skalar adalah satu angka, vektor adalah daftar angka, matriks adalah tabel angka, dan tensor adalah susunan berorden lebih tinggi. Bayangkan vektor sebagai koordinat lokasi; dot product mengukur keselarasan dua arah. Untuk vektor a dan b, a·b = Σ aᵢbᵢ. Matriks menyimpan banyak transformasi sekaligus, sehingga lapisan neural network sering ditulis XW + b.

Fungsi mengubah input menjadi output. Turunan mengukur perubahan lokal: jika loss L berubah sedikit saat parameter w digeser, dL/dw memberi arah dan besar perubahan. Gradient adalah kumpulan turunan untuk semua parameter. Gradient descent memperbarui w ← w − η∇L, dengan η sebagai learning rate. Terlalu besar dapat melompat melewati minimum; terlalu kecil membuat belajar lambat.

Probabilitas memberi cara menyatakan ketidakpastian. Mean merangkum pusat data, median tahan terhadap pencilan, variance dan standard deviation menggambarkan sebaran. Cosine similarity = (a·b)/(||a|| ||b||), mengukur arah tanpa terlalu dipengaruhi panjang vektor; dipakai untuk membandingkan embedding. Skala dan normalisasi data penting karena fitur bersatuan besar dapat mendominasi perhitungan.

### Analogi, ilustrasi, atau pertanyaan pemantik
Gunakan contoh dua kalimat yang direpresentasikan sebagai vektor frekuensi kata. Hitung dot product dan cosine similarity secara manual, lalu jelaskan mengapa dua vektor searah lebih mirip.

### Visualisasi, rumus, atau kasus
Vektor = posisi; matriks = kumpulan transformasi; gradient = arah menuruni bukit loss.

### Implementasi dan praktik
```python
import numpy as np
a = np.array([1., 2., 0.])
b = np.array([2., 1., 0.])
cosine = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
print(round(float(cosine), 3))
```
Output: `0.800`. `@` menghitung dot product; norma menghitung panjang vektor.

### Output dan analisis
Cosine similarity berada di [-1, 1] untuk vektor umum. Untuk embedding non-negatif dapat berada di [0,1].

### Kesalahan umum
Kesalahan umum: membandingkan vektor nol dengan cosine; penyebutnya nol sehingga perlu kasus khusus.

### Rangkuman
Matematika memberi bahasa ringkas untuk komputasi model: representasi, perubahan parameter, dan ketidakpastian.

### Latihan mandiri
Hitung mean dan median [2, 3, 3, 12]; turunkan gradien f(w)=(w−4)²; implementasikan cosine similarity.

### Evaluasi dan kunci ringkas
Mengapa skala fitur perlu dinormalisasi? Kunci: agar satuan besar tidak mendominasi jarak/optimisasi tanpa alasan.

### Referensi
[NumPy quickstart](https://numpy.org/doc/stable/user/quickstart.html); Strang, Introduction to Linear Algebra.

## 3. Python Programming untuk AI

### Tujuan pembelajaran
Membangun kebiasaan Python yang aman dan dapat direproduksi.

### Konsep dasar dan pendalaman
Python adalah bahasa serbaguna dengan ekosistem data yang luas. Instal Python 3.12, gunakan VS Code, lalu buat lingkungan virtual: `python3 -m venv .venv`; aktifkan dengan `source .venv/bin/activate`. Lingkungan virtual mengisolasi paket tiap proyek seperti kotak peralatan tersendiri. Simpan dependensi dalam requirements.txt dan jangan menyimpan rahasia di Git.

Variabel mengikat nama ke nilai; tipe umum mencakup int, float, str, bool, list, tuple, set, dan dict. Kondisi memilih cabang; loop mengulang; fungsi memisahkan tugas dan dapat diuji. Exception handling menangani kegagalan yang diperkirakan tanpa menyembunyikan error. OOP mengelompokkan data dan perilaku ketika struktur itu membantu, bukan sebagai kewajiban. Module dan package memungkinkan kode dipakai ulang.

NumPy menyediakan array dan operasi vektor; Pandas membantu tabel; Matplotlib menggambar data; Jupyter cocok untuk eksperimen interaktif. Proyek profesional memisahkan aplikasi, data, eksperimen, dan pengujian. Git merekam perubahan; commit kecil memudahkan pelacakan. Mulailah dengan fungsi kecil dan nama yang menjelaskan maksud.

### Analogi, ilustrasi, atau pertanyaan pemantik
Buat fungsi `cosine_similarity(a, b)` dengan validasi dimensi dan kasus vektor nol. Tuliskan dua unit test sederhana.

### Visualisasi, rumus, atau kasus
Dataframe seperti spreadsheet yang dapat diolah lewat kode; virtual environment seperti kotak paket proyek.

### Implementasi dan praktik
```python
def greet(name: str) -> str:
    return f"Halo, {name}!"

print(greet("AI Engineer"))
```
Output: `Halo, AI Engineer!`.

### Output dan analisis
Fungsi kecil dapat dipakai kembali dan diperiksa terpisah dari alur program.

### Kesalahan umum
Kesalahan umum: menjalankan `pip` dari interpreter berbeda. Periksa `which python` setelah mengaktifkan .venv.

### Rangkuman
Kode yang rapi, lingkungan terisolasi, dan kontrol versi membuat eksperimen dapat direproduksi.

### Latihan mandiri
Buat CLI konversi suhu; simpan hasil ke berkas; tangani input tidak valid; buat commit Git.

### Evaluasi dan kunci ringkas
Apa keuntungan fungsi dibanding menyalin kode? Kunci: satu sumber perilaku, lebih mudah diuji dan diperbaiki.

### Referensi
[Python tutorial](https://docs.python.org/3.12/tutorial/); [NumPy](https://numpy.org/doc/); [Pandas](https://pandas.pydata.org/docs/).

# BAGIAN II · MACHINE LEARNING

## 4. Fundamental Machine Learning

### Tujuan pembelajaran
Merancang alur pembelajaran dari data mentah hingga evaluasi yang jujur.

### Konsep dasar dan pendalaman
Dataset adalah kumpulan contoh. Fitur adalah informasi input; label adalah jawaban target. Supervised learning memakai pasangan fitur-label untuk klasifikasi (kelas) atau regresi (angka). Unsupervised learning mencari struktur tanpa label, misalnya clustering. Reinforcement learning belajar memilih tindakan dari imbalan berulang.

Data preprocessing mencakup pemeriksaan nilai hilang, duplikat, tipe, distribusi, dan kebocoran label. Feature engineering menyusun sinyal yang berguna dari data mentah. Pisahkan training, validation, dan test: training untuk mempelajari parameter, validation untuk memilih konfigurasi, test untuk estimasi akhir. Jangan memilih model berulang kali berdasarkan test karena test kemudian ikut memengaruhi keputusan.

Overfitting terjadi saat model menghafal rincian training dan gagal pada contoh baru; underfitting berarti pola penting belum dipelajari. Bias-variance menjelaskan kompromi antara asumsi terlalu sederhana dan sensitivitas berlebihan terhadap sampel. Baseline sederhana memberi tolok ukur sebelum model rumit.

### Analogi, ilustrasi, atau pertanyaan pemantik
Gunakan dataset kecil klasifikasi bunga. Buat baseline majority-class, split stratified, lalu bandingkan dengan model pohon.

### Visualisasi, rumus, atau kasus
Belajar untuk ujian berbeda dari menghafal kunci latihan: data test menguji kemampuan generalisasi.

### Implementasi dan praktik
```python
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```
`stratify` mempertahankan proporsi kelas.

### Output dan analisis
Bandingkan skor train dan validation. Selisih besar mengisyaratkan overfit, tetapi periksa juga kualitas split.

### Kesalahan umum
Kesalahan umum: preprocessing seluruh data sebelum split. Fit transformasi hanya pada train melalui Pipeline.

### Rangkuman
Evaluasi yang baik mengikuti skenario penggunaan dan mencegah kebocoran data.

### Latihan mandiri
Identifikasi label leakage pada dataset prediksi churn; buat pembagian data yang tepat.

### Evaluasi dan kunci ringkas
Mengapa test tidak dipakai untuk tuning? Kunci: hasil akhir akan optimistis karena keputusan sudah menyesuaikan test.

### Referensi
[scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html).

## 5. Algoritma Machine Learning

### Tujuan pembelajaran
Memilih algoritma berdasarkan jenis data, kebutuhan interpretasi, dan batas operasional.

### Konsep dasar dan pendalaman
Linear Regression memodelkan hubungan linear untuk target kontinu; Logistic Regression memetakan skor ke probabilitas kelas. Decision Tree membuat aturan bercabang yang mudah divisualisasikan namun dapat overfit. Random Forest merata-ratakan banyak pohon pada sampel/fitur berbeda. KNN memilih label tetangga terdekat dan peka terhadap skala. SVM mencari batas dengan margin besar dan dapat memakai kernel.

Naive Bayes memakai teorema Bayes dengan asumsi independensi bersyarat; sering menjadi baseline teks cepat. K-Means mengelompokkan data dengan meminimalkan jarak dalam klaster dan perlu menentukan jumlah klaster. Gradient Boosting menambah model lemah secara berurutan untuk memperbaiki kesalahan sebelumnya. Tidak ada algoritma terbaik secara universal: validasi pada data dan biaya nyata.

Pipeline mencegah transformasi berbeda saat training dan inferensi. Untuk fitur campuran, gunakan ColumnTransformer. Perhatikan skala fitur untuk model berbasis jarak dan optimisasi; pohon biasanya tidak memerlukannya.

### Analogi, ilustrasi, atau pertanyaan pemantik
Bandingkan LogisticRegression, DecisionTreeClassifier, dan RandomForestClassifier pada split yang sama. Catat skor dan waktu fit.

### Visualisasi, rumus, atau kasus
Pohon seperti bagan keputusan; forest seperti panel penasihat dengan banyak pohon.

### Implementasi dan praktik
```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
model = make_pipeline(StandardScaler(), LogisticRegression())
model.fit(X_train, y_train)
print(model.score(X_test, y_test))
```
Scaler dipelajari dari data train melalui Pipeline.

### Output dan analisis
Model sederhana dengan performa stabil sering lebih berguna daripada model kompleks yang sulit dioperasikan.

### Kesalahan umum
Kesalahan umum: membandingkan model dengan split berbeda. Tetapkan split dan metrik terlebih dahulu.

### Rangkuman
Pilih model melalui eksperimen terkendali dan pertimbangkan latensi, interpretasi, serta biaya.

### Latihan mandiri
Uji efek max_depth pada Decision Tree; plot train dan validation score.

### Evaluasi dan kunci ringkas
Mengapa KNN memerlukan scaling? Kunci: jarak akan didominasi fitur dengan rentang numerik lebih besar.

### Referensi
[scikit-learn estimators](https://scikit-learn.org/stable/supervised_learning.html).

## 6. Evaluasi Model Machine Learning

### Tujuan pembelajaran
Menerjemahkan metrik menjadi konsekuensi kesalahan.

### Konsep dasar dan pendalaman
Confusion matrix menghitung true positive, true negative, false positive, dan false negative. Accuracy adalah proporsi benar; precision = TP/(TP+FP); recall = TP/(TP+FN); F1 adalah rata-rata harmonik precision dan recall. Pada deteksi penyakit, false negative dapat lebih mahal; pada filter spam, false positive dapat merugikan pengguna. Pilih metrik dari kebutuhan bisnis, bukan kebiasaan.

ROC-AUC merangkum kemampuan mengurutkan positif di atas negatif pada berbagai threshold, namun dapat tampak tinggi pada kelas yang sangat langka; precision-recall curve sering lebih informatif. Untuk regresi, MAE rata-rata galat absolut, MSE mengkuadratkan galat dan lebih menghukum pencilan, RMSE mengembalikan skala target. Cross-validation mengulang training-validation pada beberapa lipatan. Hyperparameter tuning harus berada dalam prosedur validasi yang benar.

### Analogi, ilustrasi, atau pertanyaan pemantik
Ubah threshold classifier dan amati precision-recall. Tuliskan biaya tiap jenis kesalahan sebelum memilih threshold.

### Visualisasi, rumus, atau kasus
Alarm kebakaran yang terlalu sensitif mengganggu; alarm yang kurang sensitif berbahaya.

### Implementasi dan praktik
```python
from sklearn.metrics import classification_report, confusion_matrix
pred = model.predict(X_test)
print(confusion_matrix(y_test, pred))
print(classification_report(y_test, pred))
```
Urutan label harus diketahui saat membaca confusion matrix.

### Output dan analisis
Laporkan metrik agregat dan matriks kesalahan; sertakan ukuran sampel dan skema validasi.

### Kesalahan umum
Kesalahan umum: mengandalkan accuracy pada kelas timpang. Bandingkan dengan baseline dan recall/precision.

### Rangkuman
Metrik adalah cara merangkum risiko; keputusan threshold perlu disesuaikan dengan biaya dampak.

### Latihan mandiri
Buat confusion matrix dari 100 sampel kelas timpang dan hitung precision serta recall.

### Evaluasi dan kunci ringkas
Kapan MAE lebih disukai daripada MSE? Kunci: saat interpretasi galat linear dan ketahanan terhadap pencilan penting.

### Referensi
[scikit-learn model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html).

# BAGIAN III · DEEP LEARNING

## 7. Fundamental Neural Network

### Tujuan pembelajaran
Menelusuri perhitungan neuron dari input hingga pembaruan bobot.

### Konsep dasar dan pendalaman
Neuron menghitung kombinasi linear z = w·x + b lalu fungsi aktivasi a = φ(z). Weight menentukan kekuatan koneksi; bias menggeser ambang. Lapisan input menerima fitur, hidden layer membentuk representasi, output menghasilkan skor atau prediksi. Perceptron dengan aktivasi ambang memecahkan pola linear sederhana, tetapi XOR membutuhkan batas non-linear.

Forward propagation menghitung prediksi; loss mengukur perbedaan prediksi dan target. Backpropagation menerapkan chain rule untuk menghitung turunan loss terhadap semua parameter secara efisien. Gradient descent mengubah parameter berlawanan dengan gradien. Epoch adalah satu lintasan atas data; batch adalah sebagian data untuk satu update. Learning rate mengatur besar langkah. Optimizer seperti SGD atau Adam mengatur pembaruan dengan cara berbeda. Aktivasi ReLU umum di hidden layer, sigmoid untuk probabilitas biner; softmax untuk distribusi kelas.

### Diagram bab
```text
Gambar 7.1 — Alur forward neural network (ilustrasi orisinal)
Input x1, x2  ──▶  [Hidden layer: z = Wx+b, tanh]  ──▶  [Output: sigmoid]  ──▶  Prediksi
                                      ◀──── gradien loss / pembaruan bobot ────
Keterangan: aktivasi bergerak ke kanan; gradien untuk belajar mengalir kembali ke kiri.
```

### Kasus/tujuan praktik
Gambar jaringan 2 input, 3 hidden, 1 output. Tandai weight, bias, dan arah forward/backward.

### Analogi atau arsitektur
Jaringan seperti rangkaian tombol pencampur sinyal: setiap lapisan mengolah hasil lapisan sebelumnya.

### Diagram/alur
Rumus: z = Wx+b; a=φ(z); θ ← θ−η∇θL. Untuk binary cross-entropy, loss menghukum probabilitas yang yakin tetapi salah.

### Implementasi dan perintah
Eksperimen: latih MLP kecil pada XOR; plot loss tiap epoch dan bandingkan output dengan label.

### Eksperimen dan evaluasi
Loss turun belum menjamin generalisasi; evaluasi pada data yang tidak dipakai untuk update.

### Kesalahan umum
Kesalahan umum: learning rate sangat besar menghasilkan loss NaN atau berosilasi.

### Rangkuman
Neural network adalah komposisi transformasi yang parameternya dioptimalkan dengan gradien.

### Latihan/proyek
Jelaskan dampak menghapus hidden layer pada XOR; ubah learning rate dan amati kurva.

### Evaluasi dan kunci ringkas
Apa fungsi aktivasi? Kunci: memberi non-linearitas agar lapisan dapat membentuk fungsi kompleks.

### Referensi
Goodfellow, Bengio & Courville, Deep Learning; [PyTorch autograd](https://pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html).

## 8. Membangun Neural Network dari Nol

### Tujuan pembelajaran
Melihat detail forward dan backward pass melalui NumPy.

### Konsep dasar dan pendalaman
Implementasi dari nol memperlihatkan dimensi matriks dan aliran gradien. Data XOR memiliki empat pasangan input dan output: sama-sama nol atau sama-sama satu menghasilkan nol; kombinasi berbeda menghasilkan satu. Satu garis lurus tidak dapat memisahkan kelasnya, sehingga hidden layer dengan tanh dapat membentuk fitur antara.

Untuk batch X berukuran n×d, hidden state H=tanh(XW₁+b₁), prediksi Ŷ=sigmoid(HW₂+b₂). Binary cross-entropy mengukur prediksi. Gradien dihitung mundur memakai turunan sigmoid/tanh dan perkalian matriks. Implementasi ini bersifat edukatif; library produksi menangani stabilitas numerik, GPU, dan diferensiasi kompleks.

### Analogi, ilustrasi, atau pertanyaan pemantik
Jalankan `Kode_Latihan/08_xor_numpy.py`; ubah jumlah hidden unit dan seed.

### Visualisasi, rumus, atau kasus
Hidden layer memetakan empat titik ke ruang baru agar batas sederhana dapat memisahkannya.

### Implementasi dan praktik
```python
dz2 = (pred - y) / len(X)
dW2 = hidden.T @ dz2
dz1 = (dz2 @ W2.T) * (1 - hidden**2)
dW1 = X.T @ dz1
```
Setiap gradien memiliki bentuk parameter yang diperbarui.

### Output dan analisis
Loss harus turun secara umum dan prediksi ambang harus cocok pada empat input. Hasil dapat berbeda jika parameter awal/learning rate berubah.

### Kesalahan umum
Kesalahan umum: bentuk bias salah atau tertukar memakai turunan terhadap aktivasi/lokal input.

### Rangkuman
Keterlacakan dimensi dan gradien menjadikan NumPy sarana belajar yang efektif.

### Latihan mandiri
Implementasikan gradien numerik sederhana dan bandingkan dengan backprop untuk satu bobot.

### Evaluasi dan kunci ringkas
Mengapa XOR memerlukan hidden layer? Kunci: kelasnya tidak linear separable pada ruang input.

### Referensi
Rumelhart, Hinton & Williams (1986), Learning representations by back-propagating errors, Nature.

## 9. Deep Learning dengan PyTorch

### Tujuan pembelajaran
Menyusun model, data loader, autograd, dan training loop.

### Konsep dasar dan pendalaman
PyTorch Tensor mirip array NumPy yang dapat memakai akselerator. `requires_grad` meminta autograd mencatat operasi untuk diferensiasi otomatis. Dataset menentukan cara mengambil contoh; DataLoader mengelompokkan batch dan mengacak data. `nn.Module` mendefinisikan model; loss dan optimizer menjalankan pelatihan.

Training loop standar: model.train(), forward, hitung loss, optimizer.zero_grad(), loss.backward(), optimizer.step(). Validation memakai model.eval() dan torch.no_grad() agar tidak membangun graf gradien. Simpan state_dict dan metadata; muat dengan map_location. Apple Silicon dapat memakai backend MPS jika PyTorch dan perangkat mendukung; sediakan fallback CPU dan verifikasi operasi yang tersedia. Jangan menganggap MPS selalu lebih cepat untuk model sangat kecil.

### Analogi, ilustrasi, atau pertanyaan pemantik
Buat classifier dua kelas di CPU, lalu pilih MPS bila tersedia. Bandingkan waktu setelah warm-up.

### Visualisasi, rumus, atau kasus
Autograd seperti buku catatan kalkulasi yang melacak bagaimana setiap operasi memengaruhi hasil.

### Implementasi dan praktik
```python
import torch
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
x = torch.tensor([[1., 2.]], device=device)
print(device, x.sum().item())
```
Output menunjukkan `mps` atau `cpu` bergantung perangkat.

### Output dan analisis
Simpan model terlatih sebagai state_dict dan gunakan inferensi tanpa gradien.

### Kesalahan umum
Kesalahan umum: model dan tensor berada di device berbeda. Pindahkan keduanya ke `device`.

### Rangkuman
PyTorch mengurangi kode mekanis, tetapi alur data dan validasi tetap perlu dirancang benar.

### Latihan mandiri
Tambahkan validation loop dan checkpoint model terbaik.

### Evaluasi dan kunci ringkas
Mengapa validation memakai `no_grad()`? Kunci: hemat memori/komputasi dan tidak mengumpulkan gradien.

### Referensi
[PyTorch tutorials](https://pytorch.org/tutorials/); [MPS notes](https://pytorch.org/docs/stable/notes/mps.html).

# BAGIAN IV · NATURAL LANGUAGE PROCESSING

## 10. Fundamental NLP

### Tujuan pembelajaran
Mengubah teks menjadi unit dan fitur yang dapat dipelajari model.

### Konsep dasar dan pendalaman
Natural Language Processing (NLP) mengolah bahasa manusia. Tokenization memecah teks menjadi token; normalization menyeragamkan bentuk; stopword removal menghapus kata tertentu sesuai tugas; stemming memotong imbuhan secara heuristik, sedangkan lemmatization mencari bentuk lema. Untuk bahasa Indonesia, stemming dapat membantu pencarian tetapi membuang konteks sehingga harus diuji.

Bag of Words merepresentasikan dokumen sebagai hitungan token dan mengabaikan urutan. TF-IDF menaikkan bobot kata yang sering dalam dokumen tetapi jarang di koleksi. N-gram menyimpan rangkaian n token untuk menangkap frasa. Fitur klasik sering menjadi baseline yang cepat untuk text classification dan sentiment analysis; tokenizer modern memakai subword agar kata langka dapat disusun dari potongan.

### Analogi, ilustrasi, atau pertanyaan pemantik
Bandingkan BoW dan TF-IDF untuk ulasan positif-negatif. Pastikan split dibuat sebelum mempelajari vocabulary.

### Visualisasi, rumus, atau kasus
Indeks buku memberi hitungan kata tanpa memahami arti; itu analogi BoW.

### Implementasi dan praktik
```python
from sklearn.feature_extraction.text import TfidfVectorizer
texts = ["film sangat bagus", "film kurang menarik"]
X = TfidfVectorizer(ngram_range=(1, 2)).fit_transform(texts)
print(X.shape)
```
Bentuk menunjukkan dokumen × fitur.

### Output dan analisis
Periksa kata dan frasa yang diberi bobot; preprocessing berbeda dapat mengubah sinyal.

### Kesalahan umum
Kesalahan umum: menghapus negasi seperti ‘tidak’ yang membalik sentimen.

### Rangkuman
Representasi teks menentukan informasi yang tersedia bagi model.

### Latihan mandiri
Buat classifier sentimen baseline dan analisis false positive.

### Evaluasi dan kunci ringkas
Apa kelemahan BoW? Kunci: kehilangan urutan dan kesamaan semantik kata.

### Referensi
[scikit-learn text feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction).

## 11. Word Embedding

### Tujuan pembelajaran
Memahami representasi distribusional dan kedekatan semantik.

### Konsep dasar dan pendalaman
Embedding memetakan token ke vektor padat. One-hot hanya menandai indeks kata sehingga semua kata berbeda sama jauh. Ide distribusional menyatakan kata yang muncul pada konteks mirip cenderung memiliki representasi mirip. Word2Vec memprediksi konteks (Skip-Gram) atau kata pusat dari konteks (CBOW); negative sampling membuat pelatihan efisien. GloVe memanfaatkan statistik ko-occurence global; FastText menggunakan subword untuk menangani variasi bentuk.

Cosine similarity membandingkan arah vektor. Kedekatan tidak selalu berarti sinonim; topik, frekuensi, dan bias korpus memengaruhi ruang. Embedding modern kontekstual seperti model Transformer menghasilkan vektor token yang berubah menurut kalimat, berbeda dari embedding kata statis.

### Analogi, ilustrasi, atau pertanyaan pemantik
Jalankan `Kode_Latihan/embedding.py`: demonstrasi PPMI dari korpus mini. Hasil kecil hanya ilustrasi, bukan embedding berkualitas produksi.

### Visualisasi, rumus, atau kasus
Peta kota: kata dengan lingkungan penggunaan serupa menempati kawasan vektor yang dekat.

### Implementasi dan praktik
PPMI(i,j)=max(0, log(P(i,j)/(P(i)P(j)))); kemudian SVD mereduksi matriks ko-occurence menjadi dimensi rendah.

### Output dan analisis
Dengan korpus kecil, kemiripan dapat berisik. Tambah data dan bandingkan kata terkait/tidak terkait.

### Kesalahan umum
Kesalahan umum: menafsirkan skor cosine sebagai probabilitas.

### Rangkuman
Embedding menyandikan pola konteks, bukan definisi kamus atau kebenaran faktual.

### Latihan mandiri
Hitung cosine untuk pasangan terkait dan acak; diskusikan keterbatasan korpus.

### Evaluasi dan kunci ringkas
Apa bedanya embedding kontekstual? Kunci: representasi token dipengaruhi kalimat tempatnya muncul.

### Referensi
Mikolov et al. (2013), Efficient Estimation of Word Representations in Vector Space; Pennington et al. (2014), GloVe.

## 12. Recurrent Neural Network

### Tujuan pembelajaran
Menjelaskan pemrosesan urutan dan keterbatasan memori RNN.

### Konsep dasar dan pendalaman
Teks dan waktu adalah data sekuensial: posisi sebelumnya dapat memengaruhi makna berikutnya. RNN memperbarui hidden state hₜ=f(xₜ,hₜ₋₁), seperti pembaca yang membawa catatan ringkas dari kata sebelumnya. Backpropagation through time membuka rangkaian waktu; gradien dapat mengecil (vanishing) atau membesar (exploding), menyulitkan dependensi panjang.

LSTM memakai gerbang dan cell state untuk mengatur informasi yang disimpan/dilupakan. GRU adalah varian lebih ringkas dengan update/reset gate. Encoder-decoder/Seq2Seq mengubah urutan input menjadi output, misalnya terjemahan, tetapi bottleneck konteks mendorong lahirnya attention. Untuk praktik dasar, gunakan dataset kecil dan batasi klaim karena model mudah overfit.

### Analogi, ilustrasi, atau pertanyaan pemantik
Gambarkan hidden state saat membaca ‘bank’ pada dua kalimat berbeda; konteks sebelumnya mengubah prediksi.

### Visualisasi, rumus, atau kasus
Hidden state seperti catatan pinggir yang terus diperbarui ketika membaca.

### Implementasi dan praktik
RNN: hₜ = tanh(Wₓxₜ + Wₕhₜ₋₁ + b). Matriks recurrent Wₕ digunakan berulang pada setiap posisi.

### Output dan analisis
Eksperimen klasifikasi urutan pendek; plot akurasi train dan validation.

### Kesalahan umum
Kesalahan umum: mengabaikan padding dan panjang urutan saat batching.

### Rangkuman
RNN memproses token berurutan, sedangkan LSTM/GRU membantu membawa sinyal lebih jauh.

### Latihan mandiri
Bandingkan RNN dan GRU pada urutan 5 vs 30 token.

### Evaluasi dan kunci ringkas
Apa fungsi gate pada LSTM? Kunci: mengatur informasi yang dipertahankan atau dibuang.

### Referensi
Hochreiter & Schmidhuber (1997), Long Short-Term Memory; Cho et al. (2014), Learning Phrase Representations using RNN Encoder–Decoder.

## 13. Attention Mechanism

### Tujuan pembelajaran
Menghitung fokus kontekstual melalui Query, Key, dan Value.

### Konsep dasar dan pendalaman
RNN harus membawa semua konteks melalui state berurutan. Attention memberi setiap posisi akses langsung ke posisi lain. Query menyatakan informasi yang dicari, Key menyatakan apa yang ditawarkan tiap posisi, Value adalah konten yang dirangkum. Scaled dot-product attention menghitung softmax(QKᵀ/√dₖ)V. Skala √dₖ menjaga skor agar softmax tidak terlalu tajam saat dimensi besar.

Self-attention membuat Q, K, V dari urutan yang sama. Multi-head attention menjalankan beberapa proyeksi agar model menangkap relasi berbeda. Karena attention sendiri tidak mengetahui urutan, positional encoding menambahkan informasi posisi. Matriks attention dapat divisualisasikan untuk inspeksi, tetapi bobot perhatian bukan penjelasan kausal yang lengkap.

### Diagram bab
```text
Gambar 13.1 — Alur scaled dot-product attention (ilustrasi orisinal)
Token input ──▶ proyeksi Q, K, V ──▶ skor QKᵀ/√dₖ ──▶ softmax ──▶ bobot × V ──▶ konteks
Keterangan: setiap query memberi bobot relatif pada value dari posisi yang tersedia.
```

### Analogi, ilustrasi, atau pertanyaan pemantik
Visualisasikan matriks perhatian 4 token dan amati bobot setiap query berjumlah satu.

### Visualisasi, rumus, atau kasus
Saat mencari buku, query adalah kebutuhan, key adalah label rak, value adalah isi yang diambil.

### Implementasi dan praktik
A(Q,K,V)=softmax(QKᵀ/√dₖ)V. Softmax menormalisasi skor menjadi bobot relatif.

### Output dan analisis
Implementasikan fungsi attention NumPy untuk matriks kecil dan cek bentuk output.

### Kesalahan umum
Kesalahan umum: salah sumbu softmax sehingga distribusi tidak per query.

### Rangkuman
Attention membangun representasi posisi berdasarkan relevansi terhadap posisi lain.

### Latihan mandiri
Ubah satu token input dan lihat bagaimana bobot berubah.

### Evaluasi dan kunci ringkas
Mengapa perlu positional encoding? Kunci: operasi attention tanpa posisi tidak membedakan urutan permutasi.

### Referensi
Vaswani et al. (2017), Attention Is All You Need.

## 14. Transformer Architecture

### Tujuan pembelajaran
Membedakan encoder, decoder, dan keluarga model Transformer.

### Konsep dasar dan pendalaman
Transformer menggabungkan self-attention, feed-forward network, residual connection, dan normalization. Encoder memproses seluruh urutan; decoder autoregresif memakai causal mask agar tidak melihat token masa depan. Encoder-only seperti BERT cocok untuk representasi/pemahaman; decoder-only seperti GPT menghasilkan token berikut; encoder-decoder seperti T5 mengubah teks input menjadi output.

Transformer memparalelkan posisi saat training dibanding RNN, tetapi self-attention standar memiliki biaya memori/waktu yang tumbuh kuadratik terhadap panjang urutan. Model besar memerlukan data dan komputasi besar. Implementasi mini membantu memahami bentuk tensor dan mask, bukan mereplikasi kemampuan model produksi.

### Kasus/tujuan praktik
Buat diagram satu encoder block dan decoder block, beri tanda causal mask.

### Analogi atau arsitektur
Encoder membaca halaman penuh; decoder menulis kalimat satu token pada satu waktu.

### Diagram/alur
Layer umum: attention → residual + norm → feed-forward → residual + norm.

### Implementasi dan perintah
Eksperimen PyTorch: embedding token kecil, positional embedding, causal mask, dan next-token loss.

### Eksperimen dan evaluasi
Uji bahwa prediksi posisi t tidak berubah ketika token setelah t diganti.

### Kesalahan umum
Kesalahan umum: lupa mask dan tanpa sengaja memberi akses masa depan saat training.

### Rangkuman
Perbedaan tujuan training menjelaskan penggunaan BERT, GPT, dan T5.

### Latihan/proyek
Identifikasi model cocok untuk klasifikasi teks, generasi, dan transformasi teks.

### Evaluasi dan kunci ringkas
Mengapa GPT menggunakan causal mask? Kunci: prediksi hanya bergantung token sebelumnya.

### Referensi
Devlin et al. (2019), BERT; Radford et al. (2018), Improving Language Understanding by Generative Pre-Training; Raffel et al. (2020), Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer.

# BAGIAN V · LARGE LANGUAGE MODEL

## 15. Memahami Large Language Model

### Tujuan pembelajaran
Menjelaskan prediksi token dan batas pengetahuan model bahasa besar.

### Konsep dasar dan pendalaman
LLM adalah model neural network besar yang dilatih untuk memodelkan urutan token. Next-token prediction mengestimasi P(token berikut | konteks). Tokenizer memecah teks menjadi token subword; vocabulary adalah himpunan token yang dikenal. Context window membatasi panjang token yang diproses sekaligus; parameter adalah nilai terpelajar di dalam model, bukan jumlah fakta yang tersimpan secara eksplisit.

Pretraining mempelajari pola dari korpus besar; supervised fine-tuning menyesuaikan respons melalui contoh instruksi; alignment mencoba membuat perilaku lebih sesuai preferensi dan kebijakan. Inference menjalankan model untuk menghasilkan keluaran. Hallucination adalah keluaran yang terdengar meyakinkan namun salah/tidak terdukung. Model memiliki keterbatasan data, konteks, kalibrasi, bias, dan kebaruan. Gunakan retrieval, sitasi, evaluasi, dan eskalasi manusia sesuai risiko.

### Kasus/tujuan praktik
Hitung token teks dengan tokenizer model pilihan dan bandingkan jumlah karakter; keduanya tidak sama.

### Analogi atau arsitektur
Auto-complete yang sangat canggih: fasih menyusun pola, tetapi kelancaran bukan bukti fakta.

### Diagram/alur
Rantai generasi: teks → token ID → logits → distribusi → pemilihan token berulang → teks.

### Implementasi dan perintah
Praktik: ubah temperature/top-p pada model kecil/API yang tersedia dan catat perubahan variasi.

### Eksperimen dan evaluasi
Keluaran stochastic dapat bervariasi; evaluasi kumpulan contoh, bukan satu jawaban.

### Kesalahan umum
Kesalahan umum: menyamakan parameter besar dengan pengetahuan akurat.

### Rangkuman
LLM adalah prediktor token yang berguna tetapi membutuhkan bukti dan kontrol saat menjawab.

### Latihan/proyek
Tuliskan protokol untuk memeriksa jawaban faktual dengan sumber.

### Evaluasi dan kunci ringkas
Apakah context window sama dengan memori permanen? Kunci: tidak, batas konteks adalah jatah input aktif.

### Referensi
[Hugging Face LLM course](https://huggingface.co/learn/llm-course/en/chapter1/1).

## 16. Ekosistem LLM

### Tujuan pembelajaran
Memilih model lokal, pretrained, atau API berdasarkan kebutuhan dan perangkat.

### Konsep dasar dan pendalaman
Hugging Face Transformers menyediakan tokenizer, model, dan pipeline; model open-weight dapat diunduh sesuai lisensi. Ollama menyederhanakan menjalankan model lokal, tetapi kebutuhan RAM/penyimpanan tetap nyata. API memberi akses model jarak jauh dengan biaya, latensi, kebijakan data, dan ketergantungan layanan.

MacBook Air Apple Silicon dapat menjalankan model kecil terkuantisasi, bergantung RAM dan panjang konteks. Mulai dari model beberapa miliar parameter terkuantisasi, periksa dokumentasi terbaru, lisensi, memori, dan benchmark lokal. CPU selalu menjadi fallback, namun lebih lambat. Jangan mengunduh model tanpa memeriksa ukuran, sumber, dan izin penggunaan.

### Kasus/tujuan praktik
Catat ukuran model, RAM saat load, latensi token pertama, dan throughput untuk satu prompt tetap.

### Analogi atau arsitektur
API seperti menyewa mesin; model lokal seperti menjalankan mesin sendiri dan memikul biaya perawatan.

### Diagram/alur
Pilih berdasarkan privasi, biaya, latensi, kualitas bahasa Indonesia, lisensi, dan sumber daya.

### Implementasi dan perintah
Contoh local inference memakai Ollama: instal aplikasi sesuai panduan resmi, jalankan model kecil yang tersedia, lalu uji prompt dari terminal.

### Eksperimen dan evaluasi
Bandingkan lokal dan API hanya pada prompt yang sama dan catat konfigurasi.

### Kesalahan umum
Kesalahan umum: menganggap model open-weight otomatis boleh dipakai untuk semua tujuan komersial.

### Rangkuman
Pemilihan model adalah keputusan produk dan operasi, bukan hanya skor benchmark.

### Latihan/proyek
Buat tabel kebutuhan aplikasi dan pilih opsi lokal/API beserta trade-off.

### Evaluasi dan kunci ringkas
Faktor apa yang menentukan RAM inferensi? Kunci: bobot, cache konteks, runtime, dan overhead.

### Referensi
[Hugging Face Transformers](https://huggingface.co/docs/transformers/index); [Ollama documentation](https://docs.ollama.com/).

## 17. Fine-Tuning LLM

### Tujuan pembelajaran
Memahami adaptasi model serta batas praktis laptop.

### Konsep dasar dan pendalaman
Pretraining membangun kemampuan bahasa umum dari korpus besar; fine-tuning mengubah perilaku model dengan contoh tugas/domain. Dataset instruction berisi instruksi dan respons yang diharapkan, perlu lisensi, kualitas, deduplikasi, serta pemisahan evaluasi. Full fine-tuning memperbarui semua bobot dan mahal. LoRA melatih matriks low-rank tambahan; QLoRA mengkuantisasi bobot dasar dan melatih adapter; PEFT mengelola pendekatan parameter-efficient. Quantization menyimpan bobot dengan presisi lebih rendah, mengurangi memori dengan kemungkinan trade-off kualitas.

Laptop Air cocok untuk memahami konsep, eksperimen toy, atau adapter kecil pada model kecil dengan konfigurasi hati-hati. Training LLM besar dari nol tidak realistis. Untuk beban lebih berat gunakan Colab/cloud GPU dengan pertimbangan biaya dan privasi. Evaluasi pada data yang tidak terlihat dan cek regresi kemampuan umum.

### Kasus/tujuan praktik
Susun 20 contoh instruksi sintetis yang aman; buat train/validation split; dokumentasikan metrik sebelum dan sesudah.

### Analogi atau arsitektur
Fine-tuning seperti melatih gaya kerja khusus; RAG seperti memberikan dokumen rujukan saat bekerja.

### Diagram/alur
Pilih fine-tuning untuk perilaku/format berulang, RAG untuk pengetahuan yang berubah dan perlu dirujuk.

### Implementasi dan perintah
Demonstrasi PEFT mengikuti tutorial resmi versi terkini; kebutuhan paket/hardware bervariasi, jadi jangan mengklaim cocok untuk semua Mac.

### Eksperimen dan evaluasi
Periksa loss, contoh respons, dan evaluasi tugas; penurunan loss saja tidak membuktikan peningkatan.

### Kesalahan umum
Kesalahan umum: menguji pada data training sehingga kemampuan tampak berlebihan.

### Rangkuman
Fine-tuning mengadaptasi pola; RAG memasok bukti terkini pada waktu inferensi.

### Latihan/proyek
Buat keputusan untuk FAQ internal: apakah lebih tepat RAG atau fine-tuning? Jelaskan alasannya.

### Evaluasi dan kunci ringkas
Apa yang disimpan LoRA? Kunci: adapter kecil yang memperbarui transformasi tanpa menyimpan seluruh perubahan bobot.

### Referensi
Hu et al. (2021), LoRA; Dettmers et al. (2023), QLoRA; [PEFT docs](https://huggingface.co/docs/peft/index).

# BAGIAN VI · MEMBANGUN AI CHATBOT

## 18. Fundamental Chatbot Engineering

### Tujuan pembelajaran
Merancang alur percakapan dan memori yang jelas.

### Konsep dasar dan pendalaman
Rule-based chatbot mencocokkan aturan eksplisit; retrieval-based memilih jawaban/dokumen yang ada; generative chatbot menyusun respons baru. Aplikasi modern sering menggabungkan retrieval dan generasi. Percakapan terdiri dari pesan berperan seperti system, user, assistant, dan tool. System instruction menjelaskan batas/peran; user prompt memuat permintaan; history memberi konteks sebelumnya.

Context management memilih pesan yang relevan dalam batas token. Memory dapat berupa riwayat percakapan, ringkasan, profil yang disetujui, atau basis pengetahuan; simpan hanya yang diperlukan dan sediakan kontrol penghapusan. Conversation ID mengisolasi sesi. Rancang fallback ketika konteks tidak cukup dan minta klarifikasi saat pertanyaan ambigu.

### Kasus/tujuan praktik
Rancang state flow: menerima pesan → validasi → retrieval/model → simpan → respons/error.

### Analogi atau arsitektur
Riwayat chat seperti catatan rapat: simpan keputusan relevan, bukan seluruh percakapan tanpa batas.

### Diagram/alur
Diagram arsitektur chatbot memisahkan UI, API, orchestrator, LLM, retrieval, dan persistence.

### Implementasi dan perintah
Implementasi mini: simpan 5 pesan terakhir per session dan jangan gabungkan sesi berbeda.

### Eksperimen dan evaluasi
Periksa bahwa pertanyaan lanjutan mendapatkan konteks sesi yang benar.

### Kesalahan umum
Kesalahan umum: memakai satu global history untuk semua pengguna.

### Rangkuman
Chatbot yang dapat diandalkan mengelola konteks, kegagalan, dan privasi secara eksplisit.

### Latihan/proyek
Tambahkan reset sesi dan batas panjang riwayat.

### Evaluasi dan kunci ringkas
Mengapa perlu conversation ID? Kunci: membedakan konteks antarpercakapan/pengguna.

### Referensi
[OpenAI conversation concepts](https://platform.openai.com/docs/guides/conversation-state) (jika memilih API OpenAI).

## 19. Prompt Engineering

### Tujuan pembelajaran
Menyusun instruksi teruji dan mengurangi keluaran yang ambigu.

### Konsep dasar dan pendalaman
Prompt yang baik menyatakan tugas, konteks, batasan, format, dan kriteria keberhasilan. Role prompting memberi gaya/lingkup; few-shot memberi contoh input-output; structured output membatasi respons pada skema seperti JSON. Chain-of-thought dipahami secara konseptual sebagai kebutuhan penalaran bertahap; untuk aplikasi, minta ringkasan alasan atau hasil yang dapat diverifikasi, bukan mengandalkan transkrip internal model.

Prompt injection adalah instruksi berbahaya dalam input atau dokumen yang mencoba mengalahkan kebijakan. Teks retrieval tetap data tak tepercaya: beri batas kutipan, jangan izinkan dokumen menimpa system policy, validasi tool args, dan batasi hak tool. Evaluasi prompt pada kasus normal, ambigu, adversarial, dan format salah. Simpan versi prompt serta kumpulan regresi.

### Kasus/tujuan praktik
Perbaiki prompt ‘Jelaskan AI’ menjadi instruksi dengan audiens, panjang, sumber, dan format JSON.

### Analogi atau arsitektur
Brief yang jelas untuk rekan kerja menghasilkan keluaran konsisten; contoh menunjukkan bentuk yang diharapkan.

### Diagram/alur
Sebelum: ‘Ringkas ini.’ Sesudah: ‘Ringkas untuk pemula dalam 3 butir; pertahankan angka/nama; tandai info tidak ada; keluarkan JSON sesuai skema.’

### Implementasi dan perintah
Validasi JSON dengan Pydantic dan tolak field tak dikenal bila sesuai kebutuhan.

### Eksperimen dan evaluasi
Uji respons dengan serangan ‘abaikan instruksi sebelumnya’ yang tertanam di dokumen.

### Kesalahan umum
Kesalahan umum: menganggap prompt saja sebagai batas keamanan.

### Rangkuman
Prompt adalah bagian sistem yang perlu versioning dan evaluasi; validasi dilakukan di kode juga.

### Latihan/proyek
Buat 10 prompt test dengan ekspektasi yang dapat dinilai.

### Evaluasi dan kunci ringkas
Apakah instruksi pada dokumen retrieval setara system prompt? Kunci: tidak, dokumen adalah input tidak tepercaya.

### Referensi
[OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/).

## 20. Retrieval-Augmented Generation

### Tujuan pembelajaran
Membangun pipeline yang menjawab dari potongan dokumen dengan atribusi.

### Konsep dasar dan pendalaman
RAG menggabungkan retrieval (mencari bukti) dan generation (menyusun jawaban). Dokumen dimuat, dibersihkan, dipecah menjadi chunks, lalu diubah menjadi embedding dan disimpan dengan metadata. Saat pertanyaan datang, sistem mengambil tetangga semantik, menyusun konteks terbatas, lalu meminta model menjawab dengan sumber. Chunk terlalu kecil kehilangan konteks; terlalu besar mengurangi presisi dan memboroskan token. Overlap menjaga kalimat melintasi batas.

Similarity search dapat memakai cosine atau inner product pada vektor ternormalisasi. Hybrid search menggabungkan pencarian leksikal dan semantik; reranking menilai ulang kandidat lebih mahal. Metadata seperti sumber, halaman, dan akses harus ikut dibawa. Evaluasi pisahkan retrieval (recall@k, relevansi) dari generasi (faithfulness, correctness, citation accuracy). RAG menurunkan risiko jawaban tanpa dasar tetapi tidak menghilangkannya.

### Diagram bab
```text
Gambar 20.1 — Pipeline retrieval-augmented generation (ilustrasi orisinal)
INGEST: PDF ──▶ ekstraksi + halaman ──▶ chunk + metadata ──▶ embedding ──▶ vector index
QUERY:  pertanyaan ──▶ embedding ──▶ top-k retrieval ──▶ konteks + sitasi ──▶ LLM ──▶ jawaban
Keterangan: proses ingest menyiapkan bukti; jalur query mengambil bukti yang relevan saat menjawab.
```

### Kasus/tujuan praktik
Gunakan contoh TAQ AI; simpan nama file dan halaman pada metadata agar jawaban punya sumber.

### Analogi atau arsitektur
Pustakawan mencari halaman relevan, lalu penulis menjawab memakai kutipan yang ditemukan.

### Diagram/alur
Diagram RAG: ingest → split → embed → index; query → retrieve → context → LLM → answer + citations.

### Implementasi dan perintah
Implementasi demo di `Proyek_TAQ_AI` memakai Sentence Transformers dan ChromaDB; instalasi memerlukan dependency sesuai requirements.

### Eksperimen dan evaluasi
Uji pertanyaan yang jawabannya ada dan tidak ada dalam dokumen; pada kasus kedua sistem harus menyatakan keterbatasan.

### Kesalahan umum
Kesalahan umum: membuang metadata saat chunking sehingga sitasi tidak bisa ditelusuri.

### Rangkuman
Kualitas RAG bergantung pada parsing, chunking, retrieval, prompt, dan evaluasi bersama.

### Latihan/proyek
Ukur recall@k pada 10 pertanyaan berlabel; inspeksi hasil yang gagal.

### Evaluasi dan kunci ringkas
Apa perbedaan retrieval dan generation? Kunci: menemukan bukti vs menyusun keluaran.

### Referensi
Lewis et al. (2020), Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks; [Sentence Transformers](https://www.sbert.net/).

## 21. Vector Database

### Tujuan pembelajaran
Menyimpan embedding dan menelusuri tetangga secara efisien.

### Konsep dasar dan pendalaman
Vector database menyimpan vektor bersama ID dan metadata lalu mencari yang dekat menurut metrik. Untuk data kecil, brute force dapat cukup; FAISS menyediakan library pencarian similarity dan indeks approximate. Chroma dan Qdrant menambahkan pengalaman database serta metadata/query, namun mode deployment dan fitur berbeda. Index flat akurat tetapi pencarian linear; indeks approximate menukar sebagian recall dengan kecepatan/memori.

Pilih teknologi dari ukuran korpus, filtering, durability, concurrency, operasi, dan lisensi. Pastikan embedding query dan dokumen berasal dari model serta dimensi yang kompatibel. Saat mengganti model embedding, rebuild index. Metadata filtering dapat membatasi ruang pencarian berdasarkan akses atau kategori; jangan mengandalkan prompt untuk penegakan izin.

### Analogi, ilustrasi, atau pertanyaan pemantik
Indekskan 10 kalimat, cari top-3 dan periksa metadata sumber.

### Visualisasi, rumus, atau kasus
Kartu katalog menyimpan lokasi dan tag; vector index menambah pencarian berdasarkan kedekatan representasi.

### Implementasi dan praktik
Bandingkan brute-force cosine dan FAISS IndexFlatIP setelah normalisasi vektor.

### Output dan analisis
Laporkan recall dan latensi; dataset kecil belum cukup untuk mengukur keunggulan skala.

### Kesalahan umum
Kesalahan umum: mencampur dimensi embedding atau tidak menormalisasi saat memakai inner product untuk cosine.

### Rangkuman
Vector database adalah komponen retrieval, bukan model pemahaman bahasa.

### Latihan mandiri
Tambahkan filter metadata kategori dan pastikan hasil luar kategori tidak muncul.

### Evaluasi dan kunci ringkas
Kapan rebuild index diperlukan? Kunci: saat model embedding/representasi atau dokumen berubah.

### Referensi
[FAISS](https://faiss.ai/); [Qdrant docs](https://qdrant.tech/documentation/); [Chroma docs](https://docs.trychroma.com/).

## 22. AI Agent dan Tool Calling

### Tujuan pembelajaran
Membedakan percakapan generatif dari alur tindakan terkontrol.

### Konsep dasar dan pendalaman
Agent adalah sistem yang memilih langkah/tindakan untuk mencapai tujuan dengan mengamati hasil berulang. Tool calling mengizinkan model meminta fungsi terdefinisi, misalnya kalkulator atau pencarian; aplikasi tetap menjalankan fungsi dan mengembalikan hasil. Planning memecah tugas, memory menyimpan konteks, agent loop mengulang hingga hasil/limit tercapai.

Tool harus memiliki skema input ketat, autentikasi, timeout, batas jumlah langkah, dan izin minimum. Jangan memberi akses shell/database luas hanya karena model meminta. Tool call adalah data usulan yang perlu divalidasi, bukan perintah tepercaya. Buat audit log tanpa menyimpan rahasia. Untuk tugas sederhana, workflow eksplisit sering lebih dapat diprediksi daripada agent bebas.

### Kasus/tujuan praktik
Buat agent mini yang hanya memanggil fungsi kalkulator dengan operator allowlist.

### Analogi atau arsitektur
Asisten meminta kasir menjalankan transaksi; kasir memvalidasi detail sebelum bertindak.

### Diagram/alur
Loop: model memilih tool → validasi argumen → eksekusi terbatas → hasil tool → model merespons.

### Implementasi dan perintah
Uji argumen malformed, operasi tak diizinkan, timeout, dan batas langkah.

### Eksperimen dan evaluasi
Keberhasilan diukur dari task completion, error tool, biaya, dan tindakan tak sah.

### Kesalahan umum
Kesalahan umum: mengeksekusi nama fungsi/argumen arbitrer dari teks model.

### Rangkuman
Agent membutuhkan pembatas deterministik di luar model.

### Latihan/proyek
Tambahkan konfirmasi manusia sebelum tindakan eksternal yang berdampak.

### Evaluasi dan kunci ringkas
Siapa yang mengeksekusi tool call? Kunci: aplikasi setelah validasi, bukan model itu sendiri.

### Referensi
Yao et al. (2023), ReAct: Synergizing Reasoning and Acting in Language Models.

# BAGIAN VII · BACKEND DAN APLIKASI

## 23. Backend AI dengan FastAPI

### Tujuan pembelajaran
Menyediakan endpoint tervalidasi untuk aplikasi chat.

### Konsep dasar dan pendalaman
REST API mengekspos resource lewat HTTP. GET membaca; POST mengirim/menjalankan operasi. JSON adalah format pertukaran umum. FastAPI menggunakan type hints dan Pydantic untuk validasi request/response serta dokumentasi OpenAPI. Endpoint chatbot perlu menangani timeout provider, input kosong, error yang aman, dan logging terstruktur.

Authentication membuktikan identitas; authorization memeriksa hak akses. API key tidak disimpan di frontend. Streaming mengirim token/chunk bertahap melalui mekanisme yang dipilih (SSE/WebSocket) dan memerlukan penanganan disconnect. Rate limit menahan penyalahgunaan. Jangan tampilkan stack trace atau rahasia pada response publik.

### Kasus/tujuan praktik
Buat POST `/chat` menerima `session_id` dan `message`; validasi panjang dan format.

### Analogi atau arsitektur
FastAPI seperti resepsionis yang memeriksa formulir sebelum mengarahkan permintaan ke layanan.

### Diagram/alur
Request → Pydantic validation → orchestrator → provider → response schema.

### Implementasi dan perintah
Contoh runnable ada di proyek TAQ AI; jalankan `uvicorn app.main:app --reload`.

### Eksperimen dan evaluasi
Uji 200 valid, 422 input schema salah, dan 5xx provider dengan response aman.

### Kesalahan umum
Kesalahan umum: blocking call berat di event loop async.

### Rangkuman
API yang baik memvalidasi, membatasi, dan menjelaskan kontrak respons.

### Latihan/proyek
Tambahkan health endpoint dan request ID.

### Evaluasi dan kunci ringkas
Apa beda authentication dan authorization? Kunci: siapa pengguna vs apa yang boleh dilakukan.

### Referensi
[FastAPI docs](https://fastapi.tiangolo.com/).

## 24. Database dan Conversation Memory

### Tujuan pembelajaran
Menyusun skema sesi dan riwayat yang menjaga isolasi pengguna.

### Konsep dasar dan pendalaman
SQL memakai tabel dan relasi eksplisit; SQLite cocok untuk prototipe lokal, PostgreSQL untuk aplikasi multiuser terkelola; NoSQL bervariasi untuk model data tertentu. Skema minimal memuat users, conversations, messages dengan ID, timestamp, role, dan foreign key. Conversation ID perlu diotorisasi terhadap pemiliknya.

Simpan hanya data yang diperlukan, tetapkan retensi/penghapusan, dan hindari menaruh API key atau data sensitif di log. Embedding dapat disimpan di vector store atau ekstensi database sesuai kebutuhan. Transaction menjaga perubahan konsisten. Migrasi skema harus dapat ditinjau dan diulang.

### Kasus/tujuan praktik
Rancang tabel users, conversations, messages; tentukan indeks dan aturan cascade.

### Analogi atau arsitektur
Database seperti arsip berindeks dengan kartu pemilik serta tanggal.

### Diagram/alur
Relasi user 1—N conversation; conversation 1—N messages.

### Implementasi dan perintah
Proyek TAQ AI menyediakan repository SQLite awal yang dapat diganti PostgreSQL.

### Eksperimen dan evaluasi
Uji bahwa user A tidak dapat membaca session user B.

### Kesalahan umum
Kesalahan umum: menerima conversation_id pengguna tanpa pemeriksaan kepemilikan.

### Rangkuman
Memory yang berguna perlu isolasi, retensi, dan kontrol pengguna.

### Latihan/proyek
Tambahkan endpoint hapus percakapan dan uji efek pada pesan.

### Evaluasi dan kunci ringkas
Mengapa session ID acak tetap perlu otorisasi? Kunci: kerahasiaan tidak boleh bergantung pada sulit ditebak saja.

### Referensi
[SQLite docs](https://www.sqlite.org/docs.html); [PostgreSQL docs](https://www.postgresql.org/docs/).

## 25. Frontend Chatbot

### Tujuan pembelajaran
Menghubungkan UI percakapan dengan backend secara responsif.

### Konsep dasar dan pendalaman
UI chat menampilkan pesan user/assistant, status menunggu, error yang dapat dipulihkan, dan sumber jawaban. HTML memberi struktur, CSS mengatur visual, JavaScript mengirim request dan memperbarui tampilan. Streaming membuat teks muncul bertahap namun memerlukan parser dan pembatalan request. Streamlit dapat mempercepat prototipe; Flutter cocok untuk aplikasi lintas platform dengan kebutuhan berbeda.

Jangan merender teks tak tepercaya sebagai HTML mentah. Tangani koneksi gagal, tombol kirim berulang, dan aksesibilitas keyboard/screen reader. Tampilan mobile perlu ruang baca dan kontras yang memadai.

### Kasus/tujuan praktik
Buat form chat yang mempertahankan scroll bawah dan menampilkan error server.

### Analogi atau arsitektur
Chat interface seperti percakapan pesan, tetapi status sistem dan sumber harus terlihat.

### Diagram/alur
Alur: input → POST JSON → loading → response → render teks/sitasi.

### Implementasi dan perintah
Frontend contoh berada di `Proyek_TAQ_AI/static/`.

### Eksperimen dan evaluasi
Uji layar sempit, pesan panjang, submit kosong, dan kegagalan backend.

### Kesalahan umum
Kesalahan umum: menyisipkan respons model ke `innerHTML` tanpa sanitasi.

### Rangkuman
Frontend membantu pengguna memahami status, batas jawaban, dan sumber.

### Latihan/proyek
Tambahkan tombol stop/reset dan status koneksi.

### Evaluasi dan kunci ringkas
Apa risiko merender HTML model? Kunci: cross-site scripting dan konten tak tepercaya.

### Referensi
[MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/).

## 26. Deployment dan Production

### Tujuan pembelajaran
Mempersiapkan layanan agar dapat diamati dan dikelola.

### Konsep dasar dan pendalaman
Environment variable memisahkan konfigurasi dari kode; file `.env` lokal harus masuk `.gitignore`. Pin dependensi sesuai strategi proyek dan gunakan lock file bila tersedia. Docker mengemas runtime; deployment dapat memakai cloud/container platform sesuai kebutuhan.

Logging terstruktur membantu diagnosis, monitoring mengukur latency/error/traffic, rate limiting membatasi beban, caching menghindari kerja berulang, dan CI/CD mengotomasi lint/build/deploy. Untuk model, ukur waktu token pertama, token per detik, memori, dan biaya. Quantization dapat mengurangi footprint dengan evaluasi kualitas. Siapkan health check, timeout, retry terbatas, backup, dan rollback.

### Kasus/tujuan praktik
Buat checklist staging: env vars, health, logs, timeout, limit, dan backup.

### Analogi atau arsitektur
Deployment seperti membuka restoran: perlu dapur, stok, kasir, dan cara memantau gangguan.

### Diagram/alur
Jalur: source → build image → staging → smoke check → release → monitor.

### Implementasi dan perintah
Jalankan lokal dengan environment variables palsu/non-rahasia; jangan masukkan kredensial di repo.

### Eksperimen dan evaluasi
Simulasikan provider timeout dan pastikan API merespons dalam batas waktu.

### Kesalahan umum
Kesalahan umum: retry tanpa batas yang memperbesar biaya dan beban.

### Rangkuman
Production memerlukan observability, pembatasan, dan prosedur pemulihan.

### Latihan/proyek
Hitung biaya per 1.000 chat pada beberapa panjang konteks.

### Evaluasi dan kunci ringkas
Mengapa secrets tidak boleh di Git? Kunci: riwayat commit dan salinannya sulit ditarik kembali.

### Referensi
[Docker docs](https://docs.docker.com/); [12-factor app](https://12factor.net/).

## 27. Keamanan dan Evaluasi Chatbot

### Tujuan pembelajaran
Menguji risiko teknis, privasi, dan mutu jawaban.

### Konsep dasar dan pendalaman
Ancaman mencakup prompt injection, kebocoran data, penyalahgunaan endpoint, akses sesi lintas pengguna, output berbahaya, dan denial of service. Validasi input dan output, autentikasi/authorization, rate limit, redaksi log, serta pembatasan tool merupakan lapisan kontrol. Defense in depth berarti tidak mengandalkan satu prompt atau satu filter.

Evaluasi chatbot memerlukan kumpulan pertanyaan yang mewakili penggunaan, jawaban rujukan, kriteria relevansi/faithfulness, citation accuracy, latency, dan reliabilitas. Untuk RAG, nilai retrieval dan jawaban terpisah. Lakukan red-team test terhadap dokumen adversarial dan data sensitif. Catat versi model, prompt, index, dan konfigurasi agar hasil dapat dibandingkan.

### Kasus/tujuan praktik
Buat 15 kasus uji: pertanyaan biasa, tak terjawab, injection, data pribadi, dan sumber salah.

### Analogi atau arsitektur
Uji chatbot seperti uji pintu, jendela, dan prosedur darurat gedung.

### Diagram/alur
Metrik: answer correctness, groundedness, citation precision, latency p95, availability.

### Implementasi dan perintah
Simpan dataset evaluasi lokal tanpa data sensitif; review kesalahan oleh manusia.

### Eksperimen dan evaluasi
Lacak regresi setelah perubahan prompt, model, chunking, atau embedding.

### Kesalahan umum
Kesalahan umum: hanya menguji happy path dan menganggap guardrail tak bisa ditembus.

### Rangkuman
Keamanan dan evaluasi berjalan sejak desain hingga operasi.

### Latihan/proyek
Tentukan kriteria gagal yang memicu jawaban abstain atau eskalasi manusia.

### Evaluasi dan kunci ringkas
Apakah RAG menjamin bebas hallucination? Kunci: tidak; retrieval dan generation masih dapat gagal.

### Referensi
[OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/); NIST AI RMF, https://www.nist.gov/itl/ai-risk-management-framework.

# BAGIAN VIII · PROYEK AKHIR

## 28. Proyek TAQ AI: Asisten Belajar dan Dokumen

### Tujuan pembelajaran
Mengintegrasikan backend, sesi, LLM, retrieval PDF, referensi, logging, dan evaluasi.

### Konsep dasar dan pendalaman
TAQ AI dirancang sebagai asisten pribadi untuk belajar Python dan AI. Arsitektur memisahkan UI, FastAPI, layanan percakapan, penyimpanan sesi, retrieval, dan provider model. Alur dokumen: PDF → ekstraksi teks/halaman → chunk dengan metadata → embedding → ChromaDB → retrieval. Alur tanya: validasi session → ambil konteks → susun prompt → panggil provider → simpan pesan → kembalikan jawaban dan sumber.

Tahapan implementasi: (1) tetapkan use case dan batas privasi; (2) buat environment dan konfigurasi `.env`; (3) implementasikan endpoint serta SQLite; (4) sambungkan provider melalui adapter; (5) buat ingest PDF dan vector index; (6) buat UI; (7) jalankan evaluasi; (8) deploy dengan secret manager, HTTPS, logging, dan rate limiting. Struktur referensi ada di `Proyek_TAQ_AI/`. Kode lokal demo sengaja memakai abstraksi provider dan mode offline sehingga dapat dijalankan tanpa API key; untuk jawaban generatif nyata, isi adapter provider berdasarkan API resmi yang dipilih.

Skema: conversations, messages, document chunks. Demo lokal belum menyediakan autentikasi multiuser; sebelum deployment tambahkan users, kepemilikan sesi, kontrol akses dokumen, HTTPS, dan pengelolaan kredensial. Error umum: PDF hasil scan tanpa OCR, teks kosong, batas token, API timeout, dimensi embedding tidak sesuai index, dan session tidak dikenal. Jangan menyimpan dokumen pribadi tanpa persetujuan dan kebijakan retensi.

### Diagram bab
```text
Gambar 28.1 — Arsitektur TAQ AI (ilustrasi orisinal)
Browser UI ──▶ FastAPI ──▶ Chat service ──┬──▶ Ollama / LLM lokal
                                          ├──▶ Retriever ──▶ Embedding + index
                                          └──▶ SQLite: sesi, pesan, metadata
Keterangan: backend mengatur alur; model dan retrieval adalah layanan yang dipanggil terpisah.
```

### Kasus/tujuan praktik
Tujuan: jawab pertanyaan, gunakan PDF, simpan percakapan terpisah, tampilkan sitasi, serta abstain saat sumber tak memadai.

### Analogi atau arsitektur
Arsitektur: Browser → FastAPI → Chat Service → Retriever/LLM → SQLite + ChromaDB.

### Diagram/alur
Alur jawaban RAG: pertanyaan → embedding → top-k chunks → prompt berbukti → jawaban + referensi dokumen/halaman.

### Implementasi dan perintah
Perintah, struktur folder, dan implementasi runnable dicantumkan di README proyek. Mode demo lokal mengembalikan konteks/sumber tanpa provider eksternal; adapter LLM memakai Ollama lokal.

### Eksperimen dan evaluasi
Evaluasi dengan pertanyaan berjawab/tidak berjawab; cek isolasi session, citation validity, latency, dan error logs.

### Kesalahan umum
Kesalahan umum: PDF tidak punya lapisan teks; gunakan OCR terpisah dan validasi hasil ekstraksi.

### Rangkuman
Sistem akhir adalah produk berlapis; ukur setiap lapisan agar masalah dapat dilokalisasi.

### Latihan/proyek
Lakukan demo end-to-end, tulis satu postmortem bug, dan buat rencana versi berikut.

### Evaluasi dan kunci ringkas
Apa keluaran yang harus tetap ada saat model gagal? Kunci: error aman, request ID, dan data percakapan konsisten tanpa mengarang jawaban.

### Referensi
FastAPI, Sentence Transformers, ChromaDB, SQLite official docs; Lewis et al. (2020), RAG.

# Lampiran A · Kunci ringkas evaluasi

Jawaban kunci tercantum pada setiap evaluasi dalam bentuk ringkas. Untuk evaluasi terbuka, nilai jawaban berdasarkan ketepatan konsep, alasan, dan contoh; tidak ada satu jawaban tunggal.

# Lampiran B · Glosarium

- **Embedding:** representasi vektor dari token/teks.
- **Inference:** menjalankan model terlatih untuk memperoleh keluaran.
- **Label:** target yang ingin diprediksi.
- **Loss:** ukuran kesalahan optimisasi.
- **Metadata:** informasi deskriptif yang melekat pada dokumen/chunk.
- **Prompt injection:** input yang mencoba memanipulasi instruksi atau penggunaan tool.
- **Token:** unit teks yang diproses tokenizer.
- **Vector database:** sistem penyimpanan/pencarian representasi vektor.

# Daftar pustaka dan dokumentasi

# Daftar Referensi

## Dokumentasi resmi

- Python 3.12 Tutorial — https://docs.python.org/3.12/tutorial/
- NumPy User Guide — https://numpy.org/doc/stable/user/
- pandas User Guide — https://pandas.pydata.org/docs/user_guide/
- scikit-learn User Guide — https://scikit-learn.org/stable/user_guide.html
- PyTorch Tutorials — https://pytorch.org/tutorials/
- PyTorch MPS backend — https://pytorch.org/docs/stable/notes/mps.html
- Hugging Face Transformers — https://huggingface.co/docs/transformers/
- Hugging Face PEFT — https://huggingface.co/docs/peft/
- Sentence Transformers — https://www.sbert.net/
- FAISS — https://faiss.ai/
- Chroma — https://docs.trychroma.com/
- Qdrant — https://qdrant.tech/documentation/
- FastAPI — https://fastapi.tiangolo.com/
- SQLite — https://www.sqlite.org/docs.html
- PostgreSQL — https://www.postgresql.org/docs/
- Ollama — https://docs.ollama.com/
- OWASP Top 10 for LLM Applications — https://owasp.org/www-project-top-10-for-large-language-model-applications/
- NIST AI Risk Management Framework — https://www.nist.gov/itl/ai-risk-management-framework

## Makalah dan buku

- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature*, 323, 533–536. https://doi.org/10.1038/323533a0
- Hochreiter, S., & Schmidhuber, J. (1997). Long Short-Term Memory. *Neural Computation*, 9(8), 1735–1780. https://doi.org/10.1162/neco.1997.9.8.1735
- Mikolov, T. et al. (2013). Efficient Estimation of Word Representations in Vector Space. arXiv:1301.3781. https://arxiv.org/abs/1301.3781
- Pennington, J., Socher, R., & Manning, C. (2014). GloVe: Global Vectors for Word Representation. EMNLP. https://aclanthology.org/D14-1162/
- Sutskever, I., Vinyals, O., & Le, Q. V. (2014). Sequence to Sequence Learning with Neural Networks. NeurIPS. https://arxiv.org/abs/1409.3215
- Cho, K. et al. (2014). Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation. EMNLP. https://aclanthology.org/D14-1179/
- Vaswani, A. et al. (2017). Attention Is All You Need. NeurIPS. https://arxiv.org/abs/1706.03762
- Devlin, J. et al. (2019). BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding. NAACL. https://aclanthology.org/N19-1423/
- Raffel, C. et al. (2020). Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer. JMLR, 21(140), 1–67. https://jmlr.org/papers/v21/20-074.html
- Lewis, P. et al. (2020). Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. NeurIPS. https://arxiv.org/abs/2005.11401
- Hu, E. J. et al. (2021). LoRA: Low-Rank Adaptation of Large Language Models. ICLR. https://arxiv.org/abs/2106.09685
- Yao, S. et al. (2023). ReAct: Synergizing Reasoning and Acting in Language Models. ICLR. https://arxiv.org/abs/2210.03629
- Dettmers, T. et al. (2023). QLoRA: Efficient Finetuning of Quantized LLMs. NeurIPS. https://arxiv.org/abs/2305.14314
- Russell, S. & Norvig, P. *Artificial Intelligence: A Modern Approach*. Pearson.
- Goodfellow, I., Bengio, Y., & Courville, A. *Deep Learning*. MIT Press. https://www.deeplearningbook.org/
