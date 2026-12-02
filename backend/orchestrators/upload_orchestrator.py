
import time
import traceback

from services.chunking import chunk_text
from services.embeddings import get_embeddings
from services.pdf_services import extract_text, store_pdf
from db.qdrant import add_to_qdrant
from db.mongo import pdfs_collection


async def handle_upload(file, user_id: str, conversation_id: str):
    total_start = time.perf_counter()

    try:
        # 1. Supabase upload
        stage_start = time.perf_counter()

        upload_result = await store_pdf(
            file=file,
            user_id=user_id,
            conversation_id=conversation_id
        )

        print(f"[TIMING] Supabase: {time.perf_counter() - stage_start:.2f}s")

        if not upload_result.get("success"):
            return upload_result

        # 2. MongoDB metadata insertion
        stage_start = time.perf_counter()

        store_result = pdfs_collection.insert_one({
            "user_id": user_id,
            "conversation_id": conversation_id,
            "file_name": file.filename,
            "storage_provider": "supabase",
            "storage_bucket": upload_result["bucket"],
            "storage_path": upload_result["storage_path"],
            "file_size": upload_result["file_size"],
        })

        doc_id = str(store_result.inserted_id)

        print(f"[TIMING] MongoDB: {time.perf_counter() - stage_start:.2f}s")

        # 3. PDF extraction
        stage_start = time.perf_counter()

        await file.seek(0)
        text = extract_text(file)

        print(f"[TIMING] PDF extraction: {time.perf_counter() - stage_start:.2f}s")
        print(f"[INFO] Extracted characters: {len(text)}")

        # 4. Chunking
        stage_start = time.perf_counter()

        chunks = chunk_text(text)

        chunk_texts = [
            chunk["text"] if isinstance(chunk, dict) else chunk
            for chunk in chunks
        ]

        print(f"[TIMING] Chunking: {time.perf_counter() - stage_start:.2f}s")
        print(f"[INFO] Total chunks: {len(chunk_texts)}")

        # 5. Embedding generation
        stage_start = time.perf_counter()

        embeddings = get_embeddings(chunk_texts)

        print(f"[TIMING] Embeddings: {time.perf_counter() - stage_start:.2f}s")

        # 6. Qdrant insertion
        stage_start = time.perf_counter()

        add_to_qdrant(
            chunks=chunk_texts,
            embeddings=embeddings,
            user_id=user_id,
            doc_id=doc_id,
            conversation_id=conversation_id
        )

        print(f"[TIMING] Qdrant: {time.perf_counter() - stage_start:.2f}s")

        print(f"[TIMING] TOTAL PIPELINE: {time.perf_counter() - total_start:.2f}s")

        return {
            "success": True,
            "message": "PDF processed successfully",
            "file_path": upload_result["storage_path"],
            "doc_id": doc_id,
            "conversation_id": conversation_id,
            "chunks_length": len(chunk_texts),
        }

    except Exception as error:
        print(f"[TIMING] Failed after: {time.perf_counter() - total_start:.2f}s")
        traceback.print_exc()

        return {
            "success": False,
            "error": str(error)
        }
