import os
from sarvam_ocr import run_sarvam_ocr
from extractor import extract_with_llm
from utils import detect_doc_type, save_to_excel


def process_file(file_path):

    print("Processing:", file_path)

    # 1. Detect doc type
    doc_type = detect_doc_type(file_path)
    print("Doc Type:", doc_type)

    if doc_type == "UNKNOWN":
        print("Skipping unknown file")
        return

    # 2. OCR
    text = run_sarvam_ocr(file_path)

    # 3. Extract JSON
    data = extract_with_llm(text, doc_type)

    # 4. Save Excel
    save_to_excel(data, file_path)


if __name__ == "__main__":

    folder = "input_files"

    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)

        if os.path.isfile(file_path):
            process_file(file_path)


       