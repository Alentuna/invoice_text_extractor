from sarvamai import SarvamAI
from dotenv import dotenv_values
import zipfile
import os
from bs4 import BeautifulSoup

config = dotenv_values(".env")

client = SarvamAI(
    api_subscription_key=config.get("SARVAMAI_API_KEY")
)


def run_sarvam_ocr(file_path):
    print("Starting OCR...")

    job = client.document_intelligence.create_job(
        language="en-IN",
        output_format="html"
    )

    job.upload_file(file_path)
    job.start()
    job.wait_until_complete()

    output_zip = file_path + ".zip"
    job.download_output(output_zip)

    print("OCR Completed")

    return extract_text_from_zip(output_zip)


def extract_text_from_zip(zip_path):
    extract_folder = "extracted"

    os.makedirs(extract_folder, exist_ok=True)

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_folder)

    full_text = ""

    for root, dirs, files in os.walk(extract_folder):
        for file in files:
            if file.endswith(".html"):
                with open(os.path.join(root, file), "r", encoding="utf-8") as f:
                    soup = BeautifulSoup(f, "html.parser")
                    text = soup.get_text(separator="\n")
                    full_text += text + "\n"

    return full_text