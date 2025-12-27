from celery import shared_task
from .models import Document
import time
from PIL import Image
import pytesseract
from .parser import extract_info

pytesseract.pytesseract.tesseract_cmd = r'C:\Users\Dell\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'

@shared_task
def process_document(document_id):
    try:
        doc = Document.objects.get(id=document_id)

        doc.status = 'processing'
        doc.save()

        print(f"🤖 Starting OCR for {doc.id}...")
        image = Image.open(doc.file.path)
        extracted_text = pytesseract.image_to_string(image)
        structured_data = extract_info(extracted_text)

        time.sleep(5)

        doc.status = 'completed'
        doc.raw_text = extracted_text
        doc.structured_data = structured_data
        doc.save()

        print(f"✅ OCR Completed. Extracted {len(extracted_text)} characters.")

    except Document.DoesNotExist:
        print("❌ Document not found!")
    
    except FileNotFoundError:
        doc.status = 'failed'
        doc.save()
        print(f"❌ File not found at: {doc.file.path}")    
    
    except Exception as e:
        doc.status = 'failed'
        doc.save()
        print(f"❌ Error: {str(e)}")       