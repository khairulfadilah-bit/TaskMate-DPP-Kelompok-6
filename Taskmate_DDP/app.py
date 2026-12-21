from typing import List
import streamlit as st

from logika import (
    Task,
    edit_tugas,
    filter_deadline,
    hapus_tugas,
    hitung_statistik,
    tambah_tugas,
)

st.set_page_config(page_title="TaskMate", page_icon="✅", layout="wide")

if "daftar_tugas" not in st.session_state:
    st.session_state.daftar_tugas = []

daftar_tugas = st.session_state.daftar_tugas

st.title("TaskMate - Your Academic Assistant")
st.caption("Kelola tugas, prioritas, progres, dan pengingat deadline.")

stats = hitung_statistik(daftar_tugas)
per_progress = stats["per_progress"]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Tugas", stats["total"])
col2.metric("Belum Dikerjakan", per_progress["Belum Dikerjakan"])
col3.metric("Sedang Dikerjakan", per_progress["Sedang Dikerjakan"])
col4.metric("Selesai", per_progress["Selesai"])

st.divider()

with st.sidebar:
    st.header("Tambah Tugas Baru")
    with st.form("form_tambah_tugas", clear_on_submit=True):
        judul = st.text_input("Judul Tugas", placeholder="Contoh: Laporan Praktikum")
        deadline_dt = st.date_input("Deadline")
        prioritas = st.selectbox("Prioritas", list(Task.PRIORITAS_VALID), index=1)
        progress = st.selectbox("Progress", list(Task.STATUS_VALID), index=0)
        submitted = st.form_submit_button("Simpan Tugas", use_container_width=True)

        if submitted:
            try:
                tambah_tugas(
                    daftar_tugas,
                    judul=judul,
                    deadline=deadline_dt.strftime("%Y-%m-%d"),
                    progress=progress,
                    prioritas=prioritas,
                )
                st.success("Tugas berhasil ditambahkan.")
                st.rerun()
            except ValueError as err:
                st.error(str(err))

tab_semua, tab_reminder = st.tabs(["Semua Tugas & Edit", "Deadline Reminder"])

with tab_semua:
    if not daftar_tugas:
        st.info("Belum ada tugas. Tambahkan lewat panel di sebelah kiri.")
    else:
        for tugas in list(daftar_tugas):
            with st.container(border=True):
                top_left, top_right = st.columns([3, 1])
                top_left.markdown(f"**[{tugas.task_id}] {tugas.judul}**")
                top_right.caption(f"Deadline: `{tugas.deadline}`")

                c_prog, c_prio, c_del = st.columns([2, 2, 1])
                progress_baru = c_prog.selectbox(
                    "Progress",
                    list(Task.STATUS_VALID),
                    index=list(Task.STATUS_VALID).index(tugas.progress),
                    key=f"prog_{tugas.task_id}",
                )
                prioritas_baru = c_prio.selectbox(
                    "Prioritas",
                    list(Task.PRIORITAS_VALID),
                    index=list(Task.PRIORITAS_VALID).index(tugas.prioritas),
                    key=f"prio_{tugas.task_id}",
                )

                if progress_baru != tugas.progress or prioritas_baru != tugas.prioritas:
                    edit_tugas(
                        daftar_tugas,
                        task_id=tugas.task_id,
                        progress=progress_baru,
                        prioritas=prioritas_baru,
                    )
                    st.rerun()

                if c_del.button("Hapus", key=f"del_{tugas.task_id}", use_container_width=True):
                    hapus_tugas(daftar_tugas, tugas.task_id)
                    st.rerun()

with tab_reminder:
    tanggal_acuan = st.date_input("Tampilkan deadline sampai tanggal", key="tgl_acuan")
    mendekati = filter_deadline(daftar_tugas, tanggal_acuan.strftime("%Y-%m-%d"))

    if not mendekati:
        st.success("Tidak ada tugas yang mendekati atau melewati tanggal tersebut.")
    else:
        for tugas in mendekati:
            st.warning(str(tugas))

