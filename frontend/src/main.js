// Base URL API diambil dari environment variable (VITE_API_URL), bukan ditulis langsung di kode
const API_URL = import.meta.env.VITE_API_URL;

async function loadRooms() {
  const container = document.getElementById("rooms");
  try {
    const res = await fetch(`${API_URL}/api/rooms`);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const rooms = await res.json();
    container.innerHTML = rooms.map(r => `
      <div class="card">
        <div>${r.kategori}</div>
        <strong>${r.nama_ruangan}</strong>
        <div>Kapasitas ${r.kapasitas} orang</div>
        <span class="badge">${r.status}</span>
      </div>`).join("");
  } catch (err) {
    container.textContent = "Gagal memuat ruangan: " + err.message;
  }
}

loadRooms();
