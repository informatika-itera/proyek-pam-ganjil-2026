"""Ubah hasil.json gate menjadi komentar PR (Markdown). Dijalankan oleh workflow tepercaya (workflow_run),
TIDAK menjalankan kode dari fork. Isi hasil.json berasal dari job PR, jadi diperlakukan sebagai data tidak tepercaya.

Pemakaian: python3 quality/komentar.py <hasil.json> <url-dasar-docs> > komentar.md
"""

import json
import re
import sys
from collections import Counter, defaultdict

PENANDA = "<!-- gate-kuliah -->"
hasil = json.load(open(sys.argv[1]))
DOCS = sys.argv[2].rstrip("/")
peta = json.load(open(__file__.replace("komentar.py", "pemicu.json")))


def aman(s, n: int = 120) -> str:
    """Teks dari fork: buang karakter Markdown/HTML berbahaya dan netralkan mention."""
    s = re.sub(r"[\r\n\t]+", " ", str(s))[:n]
    s = re.sub(r"[<>`|*_\[\]\\]", "", s)
    return s.replace("@", "@​")


def lokasi(berkas, baris) -> str:
    """Path pendek: buang awalan composeApp/src/, potong dari DEPAN agar nama berkas tetap terlihat."""
    b = aman(berkas, 400).replace("composeApp/src/", "")
    if len(b) > 70:
        b = "…" + b[-69:]
    return f"{b}:{angka(baris)}"


def angka(x, bawaan: int = 0) -> int:
    return x if isinstance(x, int) and x >= 0 else bawaan


def halaman_untuk(t: dict) -> str:
    return peta["aturan"].get(t.get("aturan")) or peta["kelompok"].get(t.get("kelompok"), "gaya")


temuan = [t for t in hasil.get("temuan", []) if isinstance(t, dict)]
per_aturan = Counter(aman(t.get("aturan"), 60) for t in temuan)
contoh = {}
for t in temuan:
    a = aman(t.get("aturan"), 60)
    contoh.setdefault(a, lokasi(t.get("berkas"), t.get("baris")))
halaman = defaultdict(set)
for t in temuan:
    halaman[halaman_untuk(t)].add(aman(t.get("aturan"), 60))

ark = hasil.get("arsitektur") or {}
for g in ark.get("daftar", []) if isinstance(ark.get("daftar"), list) else []:
    nama = aman(g.get("nama"), 80)
    kunci = next((k for k in peta["aturan"] if k in str(g.get("pesan", "")) or k in str(g.get("nama", ""))), None)
    halaman[peta["aturan"].get(kunci, "presentation-tanpa-data")].add(nama)

lolos = hasil.get("lolos") is True
baris = [PENANDA, "## " + ("✅ Quality gate lolos" if lolos else "🔍 Quality gate menemukan hal untuk direnungkan"), ""]
baris.append(
    "_Gate ini formatif: **tidak memengaruhi nilai**. Temuan adalah bahan refleksi, bukan daftar perintah. "
    "Pertanyaannya sengaja tidak disertai jawaban._"
)
baris.append("")
if not lolos:
    for m in hasil.get("masalah", [])[:10]:
        baris.append(f"- {aman(m)}")
    baris.append("")

if per_aturan:
    baris += ["| Aturan | Jumlah | Contoh lokasi |", "|---|---:|---|"]
    for a, n in per_aturan.most_common(15):
        baris.append(f"| {a} | {n} | {contoh[a]} |")
    lebih = angka(hasil.get("temuan_terpotong"))
    if lebih:
        baris.append(f"| … | +{lebih} | lihat ringkasan job gate |")
    baris.append("")

tes = hasil.get("unit_test") or {}
cov = hasil.get("coverage") or {}
amb = hasil.get("ambang") or {}
if tes.get("gagal"):
    halaman["unit-test"].add("unit test")
pc = cov.get("baris_persen")
if isinstance(pc, (int, float)) and pc < (amb.get("coverage_baris_min") or 0):
    halaman["coverage"].add("coverage")
ringkas = []
if isinstance(tes.get("total"), int):
    ringkas.append(f"unit test {angka(tes['total']) - angka(tes.get('gagal'))}/{angka(tes['total'])} lolos")
if isinstance(pc, (int, float)):
    ringkas.append(f"coverage baris {pc}%")
if isinstance(ark.get("total"), int):
    ringkas.append(f"aturan arsitektur {angka(ark['total']) - angka(ark.get('gagal'))}/{angka(ark['total'])} dipatuhi")
if ringkas:
    baris += ["**Ringkasan:** " + " · ".join(ringkas), ""]

if halaman:
    baris += ["### Pertanyaan untuk direnungkan", ""]
    for slug in sorted(halaman):
        judul, tanya = peta["halaman"].get(slug, peta["halaman"]["gaya"])
        baris.append(f"- **[{judul}]({DOCS}/{slug}.md)**: {tanya}")
    baris.append("")
    baris.append("Tuliskan apa yang kamu temukan di bagian **refleksi isi** jurnal PR ini.")
    baris.append("")

sup = [aman(s, 160) for s in hasil.get("suppress_baru", [])[:10]]
if sup:
    baris += ["### Penekanan aturan baru di PR ini", ""]
    baris += [f"- {s}" for s in sup]
    baris += ["", "_Bukan pelanggaran. Bahan refleksi proses: mengapa aturan ini dirasa tidak cocok di sini?_", ""]

print("\n".join(baris))
