# 🔐 PANDUAN KEAMANAN & SETUP PROJECT

## ⚠️ PENTING - File yang TIDAK BOLEH di-Push ke GitHub

File-file berikut sudah dilindungi oleh `.gitignore` dan **TIDAK AKAN** ter-push:

### 1. File Sensitif & API Keys
- ✅ `.env` - Berisi API keys dan kredensial (SUDAH DILINDUNGI)
- ✅ `.env.local` dan variasi lainnya
- ✅ File config dengan kredensial

### 2. File Database (Besar & Dapat Di-generate Ulang)
- ✅ `*.sqlite3`, `*.sqlite`, `*.db` - File database ChromaDB
- ✅ Folder `chroma_db/` di semua lokasi
- ✅ File processed data

### 3. File System & Cache
- ✅ `.venv/` - Virtual environment Python
- ✅ `__pycache__/` - Cache Python
- ✅ File logs dan temporary

## 🚀 Setup untuk Pengguna Lain

Jika seseorang clone repository ini, mereka perlu:

### 1. Setup Environment Variables
```bash
# Copy file template
cp .env.example .env

# Edit file .env dan isi dengan API keys masing-masing
# GROQ_API_KEY=your_actual_groq_api_key
# HUGGINGFACE_API_KEY=your_actual_huggingface_api_key
```

### 2. Install Dependencies
```bash
# Buat virtual environment
python -m venv .venv

# Aktifkan virtual environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 3. Generate Database
```bash
# Database akan di-generate otomatis saat pertama kali run
# atau jalankan script khusus untuk setup database
python src/data/embeddings.py
```

## 📝 Checklist Sebelum Push ke GitHub

Sebelum melakukan `git push`, pastikan:

- [ ] File `.env` TIDAK terlihat di `git status`
- [ ] File `.sqlite3` TIDAK terlihat di `git status`
- [ ] Folder `.venv/` TIDAK terlihat di `git status`
- [ ] File `.env.example` sudah dibersihkan (tidak ada API key asli)
- [ ] Total file size yang di-push < 50MB

## 🔍 Cara Mengecek File yang Akan Di-Push

```bash
# Cek status file
git status

# Cek ukuran file yang akan di-commit
git ls-files | xargs du -h | sort -rh | head -20

# Jika ada file sensitif yang terdeteksi
git rm --cached <nama_file>
```

## ⚡ Cara Push ke GitHub dengan Aman

```bash
# 1. Initialize git (jika belum)
git init

# 2. Tambahkan remote repository
git remote add origin https://github.com/username/repo-name.git

# 3. Cek file yang akan di-commit
git status

# 4. Add files (hanya yang tidak di-ignore)
git add .

# 5. Commit
git commit -m "Initial commit: Pregnancy Assistant Chatbot"

# 6. Push ke GitHub
git push -u origin main
# atau jika branch bernama master:
# git push -u origin master
```

## 🛡️ Jika Sudah Terlanjur Push API Key

Jika API key sudah ter-push ke GitHub:

1. **SEGERA REVOKE/REGENERATE API KEY** di dashboard provider
2. Bersihkan history git:
```bash
# Gunakan BFG Repo-Cleaner atau git filter-branch
# HATI-HATI: Ini akan mengubah history git
```

3. Generate API key baru dan simpan di `.env` yang baru

## 📚 Informasi Tambahan

- File `make_ppt.py` - Jika tidak diperlukan di production, bisa ditambahkan ke .gitignore
- Database ChromaDB akan di-generate otomatis dari `pregnancy_knowledge_base.txt`
- Virtual environment `.venv/` tidak perlu di-push karena setiap developer akan membuat sendiri

## 🔗 Resources

- [GitHub: Removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [Git Large File Storage (LFS)](https://git-lfs.github.com/) - Untuk file besar jika diperlukan
