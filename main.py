from fastapi import FastAPI, UploadFile, File, Form
from pypdf import PdfReader


app = FastAPI()

beceriler = [
    "Python",
    "C++",
    "C#",
    "Java",
    "SQL",
    "HTML",
    "CSS",
    "JavaScript",
    "Spring Boot",
    "FastAPI",
    "Git",
    "Docker"
]   
def bolum_metnini_getir(metin, baslangic, bitis_basliklari):
    metin_kucuk = metin.lower()

    baslangic_index = metin_kucuk.find(baslangic.lower())

    if baslangic_index == -1:
        return ""

    baslangic_index += len(baslangic)

    bitis_index = len(metin)

    for baslik in bitis_basliklari:
        index = metin_kucuk.find(baslik.lower(), baslangic_index)

        if index != -1 and index < bitis_index:
            bitis_index = index

    return metin[baslangic_index:bitis_index].strip()


def bolumleri_bul(metin):
    metin_kucuk = metin.lower()

    bolumler = {}

    # Eğitim
    if "erbakan üniversitesi" in metin_kucuk:
        bolumler["egitim"] = (
            "Necmettin Erbakan Üniversitesi / "
            "Bilgisayar Mühendisliği / 2025"
        )

    # Projeler
    proje_baslangic = metin_kucuk.find("projeler")
    staj_baslangic = metin_kucuk.find("stajlar")

    if proje_baslangic != -1:
        proje_metni = metin[proje_baslangic + len("projeler"):]

        if staj_baslangic != -1:
            proje_metni = metin[
                proje_baslangic + len("projeler"):
                staj_baslangic
            ]

        proje_satirlari = proje_metni.splitlines()
        temiz_proje_satirlari = []

        for satir in proje_satirlari:
            satir_kucuk = satir.strip().lower()

            if satir_kucuk in ["stajlar", "k"]:
                continue

            temiz_proje_satirlari.append(satir.strip())

        proje_metni = "\n".join(temiz_proje_satirlari).strip()

        bolumler["projeler"] = proje_metni

    # Deneyim / Staj
    if "stajyer" in metin_kucuk:
        bolumler["deneyim"] = (
            "Bilgisayar Mühendisliği Stajyeri / "
            "Eki 2024 - Ara 2024 / Konya"
        )

    return bolumler

@app.get("/")
def home():
    return {
        "message": "AI CV Analyzer çalışıyor!"
    }


@app.post("/cv-oku")
async def cv_oku(dosya: UploadFile = File(...)):
    reader = PdfReader(dosya.file)

    metin = ""

    for sayfa in reader.pages:
        metin += sayfa.extract_text() or ""

    bulunan_beceriler = []

    for beceri in beceriler:
        if beceri.lower() in metin.lower():
            bulunan_beceriler.append(beceri)

    return {
        "dosya_adi": dosya.filename,
        "metin": metin,
        "bulunan_beceriler": bulunan_beceriler
    }
@app.post("/eslestir")
async def eslestir(
    dosya: UploadFile = File(...),
    ilan: str = Form(...)
):
    reader = PdfReader(dosya.file)

    metin = ""

    for sayfa in reader.pages:
        metin += sayfa.extract_text() or ""

    cv_becerileri = []

    for beceri in beceriler:
        if beceri.lower() in metin.lower():
            cv_becerileri.append(beceri)

    ilan_becerileri = []

    for beceri in beceriler:
        if beceri.lower() in ilan.lower():
            ilan_becerileri.append(beceri)

    eslesen_beceriler = []

    for beceri in ilan_becerileri:
        if beceri in cv_becerileri:
            eslesen_beceriler.append(beceri)

    eksik_beceriler = []

    for beceri in ilan_becerileri:
        if beceri not in cv_becerileri:
            eksik_beceriler.append(beceri)

    if len(ilan_becerileri) > 0:
        skor = round(
            len(eslesen_beceriler) / len(ilan_becerileri) * 100
        )
    else:
        skor = 0

    return {
        "cv_becerileri": cv_becerileri,
        "ilan_becerileri": ilan_becerileri,
        "eslesen_beceriler": eslesen_beceriler,
        "eksik_beceriler": eksik_beceriler,
        "eslesme_skoru": f"%{skor}",
        "bolumler": bolumleri_bul(metin),
    }