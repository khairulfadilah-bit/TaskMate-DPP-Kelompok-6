class Task:
    #merepresentasikan satu objek tugas beserta atribut status dan prioritas.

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
    #memvalidasi input tugas sebelum disimpan atau diubah; raise ValueError jika tidak valid.-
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
