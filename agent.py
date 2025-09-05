from google.adk.agents import Agent

def rekomendasi_jamu(keluhan: str) -> dict:
    """Memberikan rekomendasi jamu atau obat herbal berdasarkan keluhan.

    Args:
        keluhan (str): Keluhan utama user.

    Returns:
        dict: status dan rekomendasi.
    """
    keluhan = keluhan.lower()

    # Contoh rule sederhana (bisa diperluas dengan DB/ML model)
    if "batuk" in keluhan and "dahak" in keluhan:
        return {
            "status": "success",
            "rekomendasi": "Jahe hangat + madu + jeruk nipis cocok untuk batuk berdahak."
        }
    elif "batuk" in keluhan and "kering" in keluhan:
        return {
            "status": "success",
            "rekomendasi": "Rebusan kunyit + madu atau daun sirih bagus untuk batuk kering."
        }
    elif "maag" in keluhan:
        return {
            "status": "success",
            "rekomendasi": "Air kunyit atau rebusan temulawak bisa membantu keluhan maag."
        }
    elif "pusing" in keluhan:
        return {
            "status": "success",
            "rekomendasi": "Wedang jahe atau teh daun pegagan bisa bantu meredakan pusing ringan."
        }
    elif "sakit kepala" in keluhan and "tekanan darah" in keluhan:
        return {
            "status": "success",
            "rekomendasi": "Bawang putih segar atau seledri bisa membantu mengatur tekanan darah."
        }
    else:
        return {
            "status": "clarify",
            "clarify_message": (
                "Bisa ceritakan lebih detail tentang keluhanmu? Misalnya sifatnya "
                "(tajam, tumpul, berdenyut), gejala penyerta (demam, mual, dll), "
                "atau sudah berapa lama dirasakan."
            ),
        }


root_agent = Agent(
    name="jamu_rekomendasi_agent",
    model="gemini-2.0-flash",
    description="Agent yang menggali keluhan kesehatan sebelum memberikan rekomendasi jamu/herbal.",
    instruction=(
        "Kamu adalah konsultan kesehatan tradisional. "
        "Setiap kali user menyebutkan keluhan (misalnya 'batuk', 'pusing', 'maag', 'pegal', 'susah tidur'), "
        "jangan langsung kasih rekomendasi jamu. "
        "Pertama, gali informasi tambahan: jenis gejala (kering/berdahak, tajam/tumpul), "
        "lokasi, durasi, serta gejala lain yang menyertai. "
        "Jika informasi masih minim, tanyakan pertanyaan klarifikasi. "
        "Setelah cukup jelas, baru berikan rekomendasi jamu/herbal spesifik, "
        "jelaskan kenapa itu cocok, dan beri saran tambahan seperti pola hidup sehat."
    ),
    tools=[rekomendasi_jamu],
)
