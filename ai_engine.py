import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_ID = "gemini-3.5-flash-lite"


def ringkas_dokumen(data_halaman: list[dict]) -> str:
    """Ngerangkum isi PDF jadi poin-poin penting buat belajar."""
    gabungan_teks = "\n\n".join(
        [f"[Halaman {item['halaman']}] {item['teks']}" for item in data_halaman[:15]]
    )

    prompt = f"""
    Kamu adalah asisten belajar bernama BacaIn.
    Tugasmu merangkum materi perkuliahan berikut menjadi poin-poin penting yang ringkas, terstruktur, dan mudah dipahami mahasiswa.
    Sertakan referensi nomor halaman di setiap poin utama jika relevan.

    Materi Dokumen:
    {gabungan_teks}
    """

    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt
    )
    return response.text


def jawab_pertanyaan(pertanyaan: str, konteks_chunks: list[dict]) -> str:
    """Ngejawab pertanyaan user secara ketat berdasarkan isi dokumen."""
    konteks_teks = "\n\n".join(
        [f"[Sumber Halaman {c['halaman']}]: {c['teks']}" for c in konteks_chunks]
    )

    prompt = f"""
    Kamu adalah asisten tanya jawab dokumen bernama BacaIn.
    Jawab pertanyaan pengguna HANYA berdasarkan konteks dokumen di bawah ini.
    Aturan wajib:
    1. Selalu sebutkan nomor halaman sumber di dalam jawaban.
    2. Jika jawaban tidak ditemukan di dalam konteks, katakan secara jujur bahwa informasi tersebut tidak ada di dokumen. Jangan mengarang jawaban.

    Konteks Dokumen:
    {konteks_teks}

    Pertanyaan Pengguna:
    {pertanyaan}
    """

    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt
    )
    return response.text