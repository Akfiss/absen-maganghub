import google.generativeai as genai
from src.utils.logger import log_info, log_error, log_success
import config.settings as settings

class GeminiGenerator:
    """Handle content generation using Google Gemini API"""
    
    def __init__(self, api_key=None):
        """
        Initialize Gemini API client
        
        Args:
            api_key (str): Gemini API key (optional, uses config if not provided)
        """
        self.api_key = api_key or settings.GEMINI_API_KEY
        
        if not self.api_key:
            raise ValueError("Gemini API key not provided")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Use Gemini 1.5 Flash (stable and good performance)
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        
        log_info("Gemini API initialized successfully")
    
    def generate_uraian_aktivitas(self, context=None):
        """
        Generate uraian aktivitas (activity description)
        
        Args:
            context (str): Context for the activity (optional)
            
        Returns:
            str: Generated text (minimum 100 characters)
        """
        try:
            context = context or settings.CONTEXT_URAIAN
            
            prompt = f"""Kamu adalah asisten magang yang membantu menulis laporan harian.
            
Berdasarkan konteks berikut: "{context}"

Buatlah uraian aktivitas magang yang:
1. Profesional dan detail
2. Minimal 150 karakter (untuk memastikan lebih dari 100)
3. Menjelaskan apa yang dikerjakan hari ini
4. Menggunakan bahasa Indonesia yang baik dan benar
5. Tidak menggunakan bullet points, tulis dalam paragraf

Contoh format: "Pada hari ini saya melakukan..."

Tuliskan hanya uraian aktivitasnya saja, tanpa tambahan penjelasan lain."""

            log_info("Generating uraian aktivitas with Gemini...")
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            
            log_success(f"Generated uraian aktivitas ({len(text)} characters)")
            return text
            
        except Exception as e:
            log_error(f"Failed to generate uraian aktivitas: {str(e)}")
            # Fallback text
            return f"{context}. Aktivitas dilakukan dengan baik dan sesuai dengan rencana yang telah ditetapkan. Proses berjalan lancar tanpa hambatan berarti."
    
    def generate_pembelajaran(self, context=None):
        """
        Generate pembelajaran yang diperoleh (learning outcomes)
        
        Args:
            context (str): Context for the learning (optional)
            
        Returns:
            str: Generated text (minimum 100 characters)
        """
        try:
            context = context or settings.CONTEXT_PEMBELAJARAN
            
            prompt = f"""Kamu adalah asisten magang yang membantu menulis laporan harian.
            
Berdasarkan konteks berikut: "{context}"

Buatlah deskripsi pembelajaran yang diperoleh yang:
1. Profesional dan reflektif
2. Minimal 150 karakter (untuk memastikan lebih dari 100)
3. Menjelaskan ilmu atau pengalaman baru yang didapat
4. Menggunakan bahasa Indonesia yang baik dan benar
5. Tidak menggunakan bullet points, tulis dalam paragraf

Contoh format: "Pembelajaran yang saya peroleh hari ini adalah..."

Tuliskan hanya pembelajaran yang diperoleh saja, tanpa tambahan penjelasan lain."""

            log_info("Generating pembelajaran with Gemini...")
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            
            log_success(f"Generated pembelajaran ({len(text)} characters)")
            return text
            
        except Exception as e:
            log_error(f"Failed to generate pembelajaran: {str(e)}")
            # Fallback text
            return f"{context}. Hal ini memberikan wawasan baru dan menambah pemahaman saya terhadap bidang yang sedang dipelajari. Pengalaman ini sangat berharga untuk pengembangan kemampuan."
    
    def generate_kendala(self, context=None):
        """
        Generate kendala yang dialami (obstacles faced)
        
        Args:
            context (str): Context for the obstacles (optional)
            
        Returns:
            str: Generated text (minimum 100 characters)
        """
        try:
            context = context or settings.CONTEXT_KENDALA
            
            prompt = f"""Kamu adalah asisten magang yang membantu menulis laporan harian.
            
Berdasarkan konteks berikut: "{context}"

Buatlah deskripsi kendala yang dialami yang:
1. Profesional dan jujur
2. Minimal 150 karakter (untuk memastikan lebih dari 100)
3. Menjelaskan kendala atau tantangan (jika ada)
4. Menggunakan bahasa Indonesia yang baik dan benar
5. Tidak menggunakan bullet points, tulis dalam paragraf

Contoh format jika tidak ada kendala: "Pada hari ini tidak ada kendala yang berarti..."
Contoh format jika ada kendala: "Kendala yang saya hadapi adalah..."

Tuliskan hanya kendala yang dialami saja, tanpa tambahan penjelasan lain."""

            log_info("Generating kendala with Gemini...")
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            
            log_success(f"Generated kendala ({len(text)} characters)")
            return text
            
        except Exception as e:
            log_error(f"Failed to generate kendala: {str(e)}")
            # Fallback text
            return f"{context}. Secara keseluruhan, pekerjaan dapat diselesaikan dengan baik meskipun ada beberapa tantangan kecil yang berhasil diatasi dengan pembelajaran yang ada."
    
    def generate_all_content(self, context_uraian=None, context_pembelajaran=None, context_kendala=None):
        """
        Generate all three content types at once
        
        Args:
            context_uraian (str): Context for uraian aktivitas
            context_pembelajaran (str): Context for pembelajaran
            context_kendala (str): Context for kendala
            
        Returns:
            dict: Dictionary with keys 'uraian', 'pembelajaran', 'kendala'
        """
        try:
            log_info("Generating all content with Gemini...")
            
            result = {
                'uraian': self.generate_uraian_aktivitas(context_uraian),
                'pembelajaran': self.generate_pembelajaran(context_pembelajaran),
                'kendala': self.generate_kendala(context_kendala)
            }
            
            log_success("All content generated successfully")
            return result
            
        except Exception as e:
            log_error(f"Failed to generate all content: {str(e)}")
            raise
