import re
from pypdf import PdfReader


def ekstrak_pdf(file_pdf) -> list[dict]:
    """Narik teks dari tiap halaman PDF beserta nomor halamannya."""
    reader = PdfReader(file_pdf)
    hasil_halaman = []

    for nomor, halaman in enumerate(reader.pages, start=1):
        teks = halaman.extract_text() or ""
        teks_bersih = " ".join(teks.split())
        if teks_bersih:
            hasil_halaman.append({
                "halaman": nomor,
                "teks": teks_bersih
            })

    return hasil_halaman


def potong_teks(data_halaman: list[dict], ukuran_potongan: int = 1000) -> list[dict]:
    """Mecah teks halaman panjang jadi potongan lebih kecil."""
    chunks = []

    for item in data_halaman:
        teks = item["teks"]
        halaman = item["halaman"]

        for i in range(0, len(teks), ukuran_potongan):
            potongan = teks[i:i + ukuran_potongan]
            chunks.append({
                "halaman": halaman,
                "teks": potongan
            })

    return chunks


def cari_konteks_relevan(chunks: list[dict], pertanyaan: str, top_k: int = 4) -> list[dict]:
    """Nyari potongan teks yang paling banyak kecocokan kata kuncinya."""
    kata_tanya = set(re.findall(r"\w+", pertanyaan.lower()))
    skor_chunks = []

    for chunk in chunks:
        kata_chunk = set(re.findall(r"\w+", chunk["teks"].lower()))
        skor = len(kata_tanya.intersection(kata_chunk))
        skor_chunks.append((skor, chunk))

    skor_chunks.sort(key=lambda x: x[0], reverse=True)
    hasil = [item[1] for item in skor_chunks[:top_k] if item[0] > 0]

    return hasil if hasil else chunks[:top_k]