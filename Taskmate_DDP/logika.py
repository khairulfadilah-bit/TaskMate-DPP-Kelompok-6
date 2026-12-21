from datetime import datetime
from typing import Dict, List, Optional

class Task:
    """merepresentasikan satu objek tugas beserta atribut status dan prioritas."""

    STATUS_VALID = ("Belum Dikerjakan", "Sedang Dikerjakan", "Selesai")
    PRIORITAS_VALID = ("Rendah", "Sedang", "Tinggi")

    def __init__(
        self,
        task_id: int,
        judul: str,
        deadline: str,  # Format: YYYY-MM-DD
        progress: str = "Belum Dikerjakan",
        prioritas: str = "Sedang",
    ) -> None:
        self.task_id = task_id
        self.judul = judul
        self.deadline = deadline
        self.progress = progress
        self.prioritas = prioritas

    def __str__(self) -> str:
        return (
            f"[{self.task_id}] {self.judul} | Deadline: {self.deadline} | "
            f"Progress: {self.progress} | Prioritas: {self.prioritas}"
        )


def validasi_input(
    judul: str,
    deadline: str,
    progress: str = "Belum Dikerjakan",
    prioritas: str = "Sedang",
) -> None:
    """memvalidasi input tugas sebelum disimpan atau diubah; raise ValueError jika tidak valid.-"""
    if not judul or not judul.strip():
        raise ValueError("Judul tugas tidak boleh kosong.")

    try:
        datetime.strptime(deadline, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError("Format deadline harus YYYY-MM-DD (contoh: 2026-12-25).") from exc

    if progress not in Task.STATUS_VALID:
        raise ValueError(f"Progress harus salah satu dari: {', '.join(Task.STATUS_VALID)}")

    if prioritas not in Task.PRIORITAS_VALID:
        raise ValueError(f"Prioritas harus salah satu dari: {', '.join(Task.PRIORITAS_VALID)}")

def tambah_tugas(
    daftar_tugas: List[Task],
    judul: str,
    deadline: str,
    progress: str = "Belum Dikerjakan",
    prioritas: str = "Sedang",
) -> Task:
    """Menambahkan tugas baru ke dalam daftar setelah melalui validasi_input()."""
    validasi_input(judul, deadline, progress, prioritas)

    next_id = max((t.task_id for t in daftar_tugas), default=0) + 1

    tugas_baru = Task(
        task_id=next_id,
        judul=judul.strip(),
        deadline=deadline,
        progress=progress,
        prioritas=prioritas,
    )
    daftar_tugas.append(tugas_baru)
    return tugas_baru


def edit_tugas(
    daftar_tugas: List[Task],
    task_id: int,
    judul: Optional[str] = None,
    deadline: Optional[str] = None,
    progress: Optional[str] = None,
    prioritas: Optional[str] = None,
) -> bool:
    """Mengubah data tugas berdasarkan task_id; mengembalikan True jika berhasil."""
    for tugas in daftar_tugas:
        if tugas.task_id == task_id:
            judul_baru = judul.strip() if judul is not None else tugas.judul
            deadline_baru = deadline if deadline is not None else tugas.deadline
            progress_baru = progress if progress is not None else tugas.progress
            prioritas_baru = prioritas if prioritas is not None else tugas.prioritas

            validasi_input(judul_baru, deadline_baru, progress_baru, prioritas_baru)

            tugas.judul = judul_baru
            tugas.deadline = deadline_baru
            tugas.progress = progress_baru
            tugas.prioritas = prioritas_baru
            return True
    return False


def hapus_tugas(daftar_tugas: List[Task], task_id: int) -> bool:
    """Menghapus tugas berdasarkan task_id; mengembalikan True jika ditemukan dan terhapus."""
    for i, tugas in enumerate(daftar_tugas):
        if tugas.task_id == task_id:
            daftar_tugas.pop(i)
            return True
    return False

def filter_deadline(daftar_tugas: List[Task], tanggal_batas: str) -> List[Task]:
    """Mengembalikan tugas yang tenggatnya <= tanggal_batas (YYYY-MM-DD)."""
    batas_dt = datetime.strptime(tanggal_batas, "%Y-%m-%d").date()

    hasil = [
        t for t in daftar_tugas
        if datetime.strptime(t.deadline, "%Y-%m-%d").date() <= batas_dt
    ]
    hasil.sort(key=lambda t: t.deadline)
    return hasil


def hitung_statistik(daftar_tugas: List[Task]) -> Dict[str, object]:
    """Menghitung ringkasan jumlah tugas berdasarkan total, progress, dan prioritas."""
    statistik_progress = {status: 0 for status in Task.STATUS_VALID}
    statistik_prioritas = {prio: 0 for prio in Task.PRIORITAS_VALID}

    for tugas in daftar_tugas:
        statistik_progress[tugas.progress] = statistik_progress.get(tugas.progress, 0) + 1
        statistik_prioritas[tugas.prioritas] = statistik_prioritas.get(tugas.prioritas, 0) + 1

    return {
        "total": len(daftar_tugas),
        "per_progress": statistik_progress,
        "per_prioritas": statistik_prioritas,
    }

def tampilkan_daftar_tugas(daftar_tugas: List[Task], judul_bagian: str = "Daftar Tugas") -> None:
    """Mencetak daftar tugas ke terminal."""
    print(f"\n=== {judul_bagian} ===")
    if not daftar_tugas:
        print("Belum ada tugas.")
        return
    for tugas in daftar_tugas:
        print(tugas)


def tampilkan_dashboard(daftar_tugas: List[Task], tanggal_acuan: str = "2026-12-20") -> None:
    """Menampilkan ringkasan statistik, pengingat deadline, dan daftar tugas."""
    stats = hitung_statistik(daftar_tugas)
    mendekati = filter_deadline(daftar_tugas, tanggal_acuan)

    print("\n================ DASHBOARD TUGAS ================")
    print(f"Total Tugas       : {stats['total']}")
    print("Ringkasan Progress:")
    for status, jumlah in stats["per_progress"].items():
        print(f"  - {status}: {jumlah}")
    print("Ringkasan Prioritas:")
    for prio, jumlah in stats["per_prioritas"].items():
        print(f"  - {prio}: {jumlah}")

    print(f"\nDeadline Reminder (<= {tanggal_acuan}):")
    if mendekati:
        for t in mendekati:
            print(f"  ! {t}")
    else:
        print("  Tidak ada tugas yang mendekati deadline.")

    tampilkan_daftar_tugas(daftar_tugas, "Semua Tugas")

if __name__ == "__main__":
    tugas_saya: List[Task] = []

    tambah_tugas(tugas_saya, "Buat laporan PPL", "2026-12-19", "Sedang Dikerjakan", "Tinggi")
    tambah_tugas(tugas_saya, "Review PR tim", "2026-12-25", "Belum Dikerjakan", "Sedang")
    tambah_tugas(tugas_saya, "Bersihkan repo", "2026-12-18", "Selesai", "Rendah")

    edit_tugas(tugas_saya, task_id=1, progress="Selesai", prioritas="Tinggi")

    tampilkan_dashboard(tugas_saya, tanggal_acuan="2026-12-20")