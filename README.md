# Pinjam Ruang

Sistem peminjaman ruangan kampus. Dikelola dalam satu repository (codebase) yang berisi frontend dan backend.

## Dependencies
- Backend: didefinisikan di `backend/requirements.txt` (install dengan `pip install -r requirements.txt`)
- Frontend: didefinisikan di `frontend/package.json` (install dengan `npm install`)

## Configuration
Salin `.env.example` menjadi `.env` lalu sesuaikan nilainya. Jangan commit file `.env`.

## Menjalankan
```
cd backend && python -m venv venv && source venv/bin/activate && pip install -r requirements.txt && python app.py
cd frontend && npm install && npm run dev
```
