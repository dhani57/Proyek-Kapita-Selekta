from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_final_presentation():
    prs = Presentation()
    
    # Skema Warna Modern IT
    DARK_BLUE = RGBColor(0, 51, 102)
    WHITE = RGBColor(255, 255, 255)
    GRAY_LIGHT = RGBColor(245, 245, 245)

    def apply_header(slide, title_text):
        """Menambahkan Header Biru dan Judul Deskriptif di atasnya"""
        # 1. Gambar Bar Header Biru
        header_height = Inches(1.0)
        header_rect = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, header_height)
        header_rect.fill.solid()
        header_rect.fill.fore_color.rgb = DARK_BLUE
        header_rect.line.fill.background()
        
        # 2. Tambahkan Judul (TextBox Baru agar berada di lapisan teratas)
        left, top, width, height = Inches(0.5), Inches(0.2), prs.slide_width - Inches(1), Inches(0.6)
        tx_box = slide.shapes.add_textbox(left, top, width, height)
        tf = tx_box.text_frame
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(32)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.LEFT

    def add_content_box(slide, points):
        """Menambahkan poin-poin teks di bawah header"""
        left, top, width, height = Inches(0.5), Inches(1.5), prs.slide_width - Inches(1), Inches(5)
        body_box = slide.shapes.add_textbox(left, top, width, height)
        tf = body_box.text_frame
        tf.word_wrap = True
        
        for i, point in enumerate(points):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = point
            p.font.size = Pt(20)
            p.space_after = Pt(10)
            p.level = 0

    # --- SLIDE 1: COVER ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid()
    bg.fill.fore_color.rgb = DARK_BLUE
    
    # Judul Utama
    title_box = slide.shapes.add_textbox(0, Inches(2.5), prs.slide_width, Inches(1.5))
    p = title_box.text_frame.paragraphs[0]
    p.text = "PREGNANCY ASSISTANT CHATBOT"
    p.alignment = PP_ALIGN.CENTER
    p.font.size, p.font.bold, p.font.color.rgb = Pt(44), True, WHITE
    
    # Sub Judul
    sub_box = slide.shapes.add_textbox(0, Inches(3.8), prs.slide_width, Inches(1))
    p2 = sub_box.text_frame.paragraphs[0]
    p2.text = "Sistem RAG Berbasis Lokal LLM (Ollama Llama-3)\nOleh: [Nama Anda] - Teknik Informatika"
    p2.alignment, p2.font.size, p2.font.color.rgb = PP_ALIGN.CENTER, Pt(20), WHITE

    # --- SLIDE 2 s/d 10: ISI ---
    slides_data = [
        ("Latar Belakang & Masalah", [
            "• Tingginya kebutuhan edukasi kesehatan bagi ibu hamil di Indonesia.",
            "• Risiko halusinasi AI (LLM standar) pada informasi medis yang kritis.",
            "• Urgensi privasi data kesehatan (Pemrosesan Lokal vs Cloud API).",
            "• Pemanfaatan Buku KIA sebagai sumber rujukan utama yang valid."
        ]),
        ("Tujuan Penelitian", [
            "• Membangun asisten virtual berbasis Closed-Domain RAG.",
            "• Menjamin akurasi jawaban sesuai standar dokumen Buku KIA 2023.",
            "• Mengimplementasikan inferensi lokal menggunakan Ollama demi keamanan data.",
            "• Menyediakan fitur transparansi sumber referensi bagi pengguna."
        ]),
        ("Arsitektur RAG Workflow", [
            "1. User Query: Menerima pertanyaan alami dari pengguna.",
            "2. Retrieval: Mencari konteks relevan di Vector Database (ChromaDB).",
            "3. Augmentation: Menggabungkan Query dengan konteks Buku KIA.",
            "4. Generation: Llama-3 menyusun jawaban natural secara offline."
        ]),
        ("Teknologi (Tech Stack)", [
            "• LLM Engine: Ollama (Model Llama-3 8B).",
            "• Framework: LangChain (Orchestrator Sistem RAG).",
            "• Vector Store: ChromaDB (Penyimpanan data vektor lokal).",
            "• Embedding: HuggingFace Multilingual MiniLM.",
            "• Frontend: Streamlit Framework (Web-based Interface)."
        ]),
        ("Basis Pengetahuan (Knowledge Base)", [
            "• Dokumen Sumber: PDF Buku KIA Edisi 2023 (Kemenkes RI).",
            "• Pre-processing: Pembersihan teks dan segmentasi halaman.",
            "• Chunking: Recursive Character Splitting (700 chars, overlap 150).",
            "• Vektorisasi: Konversi teks menjadi representasi numerik (384 dimensi)."
        ]),
        ("Prompt Engineering & Safety", [
            "• Persona: Asisten Bidan Digital yang empati, ramah, dan formal.",
            "• Emergency Trigger: Deteksi otomatis tanda bahaya medis (pendarahan, kejang).",
            "• Constraint: Instruksi ketat untuk menolak pertanyaan di luar konteks medis.",
            "• Safety Warning: Penegasan bahwa AI bukan pengganti tenaga medis."
        ]),
        ("Implementasi Antarmuka (Demo)", [
            "• Chat Interface: Interaksi dinamis dua arah mirip aplikasi pesan.",
            "• Fitur 'Source Reference': Menampilkan potongan asli dokumen rujukan.",
            "• Sidebar Disclaimer: Informasi batasan sistem dan panduan penggunaan.",
            "• Visual Feedback: Animasi 'thinking state' saat proses RAG berjalan."
        ]),
        ("Hasil dan Analisis Pengujian", [
            "• Validitas: Jawaban sinkron dengan data asli dokumen referensi.",
            "• Keamanan Data: 100% lokal, tidak ada data yang dikirim ke internet.",
            "• Analisis Latensi: Waktu respon dipengaruhi oleh spesifikasi RAM dan GPU.",
            "• Efektivitas: Berhasil memitigasi jawaban 'halusinasi' AI."
        ]),
        ("Kesimpulan dan Saran", [
            "• Kesimpulan: RAG efektif menjaga akurasi chatbot medis pada domain tertutup.",
            "• Kesimpulan: Ollama Llama-3 sangat handal untuk menjaga privasi data maternal.",
            "• Saran: Pengembangan integrasi input suara (Voice-to-Text).",
            "• Saran: Implementasi metrik kuantitatif (RAGAS) untuk evaluasi akurasi."
        ])
    ]

    for title, points in slides_data:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        apply_header(slide, title)
        add_content_box(slide, points)

    file_name = "Presentasi_Pregnancy_Assistant_Lengkap.pptx"
    prs.save(file_name)
    print(f"✅ Berhasil! File '{file_name}' siap digunakan.")

if __name__ == "__main__":
    create_final_presentation()