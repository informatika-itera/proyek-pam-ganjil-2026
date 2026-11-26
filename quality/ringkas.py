"""Ringkas laporan gate (detekt, ktlint, Kover, Konsist, unit test) menjadi hasil.json.

Dijalankan di job gate setelah Gradle. Hanya membaca laporan XML; tidak menilai mahasiswa.
Laporan yang hilang dihitung gagal (mis. task dimatikan), agar gate tidak bisa dilewati diam-diam.
Pemakaian: python3 quality/ringkas.py <akar-proyek> <keluaran.json> [diff-dari-base.patch]
"""

import glob
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

AKAR, KELUAR = sys.argv[1], sys.argv[2]
DIFF = sys.argv[3] if len(sys.argv) > 3 else None
AMBANG = json.load(open(os.path.join(AKAR, "quality", "ambang.json")))
MAKS_TEMUAN = 60  # dibatasi agar komentar PR tetap terbaca


def relatif(p: str) -> str:
    p = p.replace("\\", "/")
    i = p.find("composeApp/")
    return p[i:] if i >= 0 else os.path.basename(p)


def detekt() -> dict | None:
    berkas = glob.glob(os.path.join(AKAR, "**/build/reports/detekt/*.xml"), recursive=True)
    if not berkas:
        return None
    temuan = []
    for f in berkas:
        for file_el in ET.parse(f).getroot().iter("file"):
            for e in file_el.iter("error"):
                aturan = (e.get("source") or "").removeprefix("detekt.")
                temuan.append(
                    {
                        "alat": "detekt",
                        "aturan": aturan.split(".")[-1],
                        "kelompok": aturan.split(".")[0] if "." in aturan else "",
                        "berkas": relatif(file_el.get("name", "")),
                        "baris": int(e.get("line") or 0),
                        "pesan": (e.get("message") or "")[:200],
                    }
                )
    return {"jumlah": len(temuan), "temuan": temuan}


def ktlint() -> dict | None:
    # Hanya laporan task *Check (laporan *Format berisi temuan yang sudah dirapikan otomatis).
    berkas = [
        f
        for f in glob.glob(os.path.join(AKAR, "**/build/reports/ktlint/**/*.xml"), recursive=True)
        if "Check" in os.path.basename(os.path.dirname(f))
    ]
    if not berkas:
        return None
    temuan = []
    for f in berkas:
        for file_el in ET.parse(f).getroot().iter("file"):
            for e in file_el.iter("error"):
                temuan.append(
                    {
                        "alat": "ktlint",
                        "aturan": (e.get("source") or "").split(":")[-1],
                        "kelompok": "format",
                        "berkas": relatif(file_el.get("name", "")),
                        "baris": int(e.get("line") or 0),
                        "pesan": (e.get("message") or "")[:200],
                    }
                )
    return {"jumlah": len(temuan), "temuan": temuan}


def junit(pola: str) -> dict | None:
    berkas = glob.glob(os.path.join(AKAR, pola), recursive=True)
    if not berkas:
        return None
    total = gagal = 0
    daftar = []
    for f in berkas:
        for kasus in ET.parse(f).getroot().iter("testcase"):
            total += 1
            g = kasus.find("failure")
            if g is None:
                g = kasus.find("error")
            if g is not None:
                gagal += 1
                daftar.append(
                    {"nama": kasus.get("name", ""), "kelas": kasus.get("classname", ""), "pesan": (g.get("message") or "")[:300]}
                )
    return {"total": total, "gagal": gagal, "daftar": daftar}


def kover() -> dict | None:
    berkas = glob.glob(os.path.join(AKAR, "composeApp/build/reports/kover/*.xml"))
    if not berkas:
        return None
    akar = ET.parse(berkas[0]).getroot()
    for c in akar.findall("counter"):
        if c.get("type") == "LINE":
            tutup, lewat = int(c.get("covered")), int(c.get("missed"))
            return {"baris_persen": round(100 * tutup / max(1, tutup + lewat), 1)}
    return {"baris_persen": 0.0}


def suppress_baru() -> list[str]:
    """@Suppress / baseline baru di diff PR: bukan pelanggaran, tetapi bahan refleksi proses."""
    if not DIFF or not os.path.exists(DIFF):
        return []
    hasil, berkas = [], ""
    for baris in open(DIFF, encoding="utf-8", errors="replace"):
        if baris.startswith("+++ "):
            berkas = baris[6:].strip()
        elif (
            berkas.startswith("composeApp/")
            and berkas.endswith((".kt", ".kts"))
            and baris.startswith("+")
            and re.search(r"@(file:)?Suppress\(|ktlint-disable", baris)
        ):
            hasil.append(f"{berkas}: {baris[1:].strip()[:120]}")
    return hasil[:20]


d, k = detekt(), ktlint()
konsist = junit("quality/konsist/build/test-results/test/*.xml")
tes = junit("composeApp/build/test-results/testDebugUnitTest/*.xml")
cov = kover()

def unik(daftar: list[dict]) -> list[dict]:
    """Satu berkas bisa masuk beberapa laporan (mis. per source set KMP): hitung sekali per lokasi & aturan."""
    lihat, hasil = set(), []
    for t in daftar:
        kunci = (t["alat"], t["aturan"], t["berkas"], t["baris"])
        if kunci not in lihat:
            lihat.add(kunci)
            hasil.append(t)
    return hasil


for laporan in (d, k):
    if laporan is not None:
        laporan["temuan"] = unik(laporan["temuan"])
        laporan["jumlah"] = len(laporan["temuan"])

masalah = []
if d is None:
    masalah.append("Laporan detekt tidak ditemukan")
elif d["jumlah"] > AMBANG["detekt_maks"]:
    masalah.append(f"detekt: {d['jumlah']} temuan")
if k is None:
    masalah.append("Laporan ktlint tidak ditemukan")
elif k["jumlah"] > AMBANG["ktlint_maks"]:
    masalah.append(f"ktlint: {k['jumlah']} temuan")
if konsist is None or konsist["total"] == 0:
    masalah.append("Laporan aturan arsitektur (Konsist) tidak ditemukan")
elif konsist["gagal"]:
    masalah.append(f"arsitektur: {konsist['gagal']} aturan dilanggar")
if tes is None:
    masalah.append("Laporan unit test tidak ditemukan")
elif tes["gagal"]:
    masalah.append(f"unit test: {tes['gagal']} gagal")
if cov is None:
    masalah.append("Laporan coverage (Kover) tidak ditemukan")
elif cov["baris_persen"] < AMBANG["coverage_baris_min"]:
    masalah.append(f"coverage baris {cov['baris_persen']}% < {AMBANG['coverage_baris_min']}%")

semua_temuan = (d or {"temuan": []})["temuan"] + (k or {"temuan": []})["temuan"]
hasil = {
    "versi": 1,
    "lolos": not masalah,
    "masalah": masalah,
    "jumlah_temuan": len(semua_temuan),
    "temuan": semua_temuan[:MAKS_TEMUAN],
    "temuan_terpotong": max(0, len(semua_temuan) - MAKS_TEMUAN),
    "arsitektur": konsist,
    "unit_test": tes,
    "coverage": cov,
    "ambang": {k2: v for k2, v in AMBANG.items() if not k2.startswith("_")},
    "suppress_baru": suppress_baru(),
}
json.dump(hasil, open(KELUAR, "w"), ensure_ascii=False, indent=1)
print(("LOLOS" if hasil["lolos"] else "BELUM LOLOS: " + "; ".join(masalah)))
