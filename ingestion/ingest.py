from app.servicies.ingest_services import ingest_pdf

if __name__ == "__main__":
    pdf_path = "hr_policy.pdf"
    chunks = ingest_pdf(pdf_path)
    print(f"Ingestion completed. Total chunks: {chunks}")
