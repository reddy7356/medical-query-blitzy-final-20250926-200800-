import os, glob, re
from pathlib import Path
from tqdm import tqdm
import sys
sys.path.append('.')
from backend.app.rag.vectorstore import VectorStore

INDEX_PATH = os.getenv("INDEX_PATH", "./data/index/faiss_index")
CASES_DIR = os.getenv("CASES_DIR", "./data/cases")
MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

NOTE_ID_RE = re.compile(r'(?i)\bnote_id\s*=\s*([^\s|]+)')
HADM_ID_RE = re.compile(r'(?i)\bhadm_id\s*=\s*([^\s|]+)')
CATEGORY_RE = re.compile(r'(?i)^\s*={3,}\s*([A-Z ]+?)\s*={3,}', re.M)  # ===== DISCHARGE NOTE =====

def pii_scrub(text: str) -> str:
    # Minimal placeholder: expand later with spaCy/Presidio
    text = re.sub(r'(?i)(name|mrn|ssn|email|phone)\s*[:=].*', '', text)
    text = re.sub(r'\b\d{3}-\d{2}-\d{4}\b', '', text)  # SSN pattern
    return text

def find_meta(text: str, path: str) -> dict:
    note_id = None
    hadm_id = None
    category = None
    try:
        m = NOTE_ID_RE.search(text)
        if m: note_id = m.group(1)
        m = HADM_ID_RE.search(text)
        if m: hadm_id = m.group(1)
        m = CATEGORY_RE.search(text)
        if m: category = m.group(1).strip()
    except Exception:
        pass
    return {"source": path, "note_id": note_id, "hadm_id": hadm_id, "category": category}

def chunk_with_offsets(text: str, max_words: int = 500, overlap_words: int = 120):
    """
    Returns list of tuples: (chunk_text, char_start, char_end)
    so we can provide citations later.
    """
    words = text.split()
    chunks = []
    starts = []
    # Precompute char positions of word boundaries
    positions = []
    pos = 0
    for w in words:
        start = text.find(w, pos)
        end = start + len(w)
        positions.append((start, end))
        pos = end

    step = max_words - overlap_words
    i = 0
    n = len(words)
    while i < n:
        j = min(i + max_words, n)
        if i >= j:
            break
        chunk_text = " ".join(words[i:j])
        # map i..j word indices back to char offsets
        char_start = positions[i][0]
        char_end = positions[j-1][1]
        chunks.append((chunk_text, char_start, char_end))
        i += step
    return chunks

def load_reports(root_dir: str):
    files = sorted(glob.glob(os.path.join(root_dir, "**/*.txt"), recursive=True))
    for fp in files:
        with open(fp, "r", errors="ignore") as f:
            yield fp, f.read()

def main():
    vs = VectorStore(index_path=INDEX_PATH, model_name=MODEL)
    all_chunks, all_meta = [], []
    count = 0

    for fp, raw in tqdm(load_reports(CASES_DIR), desc="Reading reports"):
        meta = find_meta(raw, fp)
        cleaned = pii_scrub(raw)
        for chunk_text, cstart, cend in chunk_with_offsets(cleaned, max_words=500, overlap_words=120):
            all_chunks.append(chunk_text)
            all_meta.append({
                **meta,
                "char_start": cstart,
                "char_end": cend
            })
        count += 1

    if not all_chunks:
        print("No text files found in", CASES_DIR)
        return

    print(f"Building index from {count} reports with {len(all_chunks)} chunks")
    vs.build(all_chunks, all_meta)
    print("Saved index to", INDEX_PATH)

if __name__ == "__main__":
    main()
