import os
from typing import List, Dict

USE_OPENAI = bool(os.getenv("OPENAI_API_KEY"))

def summarize_with_llm(question: str, contexts: List[Dict]) -> str:
    """
    If OPENAI_API_KEY is set, use OpenAI.
    Else if Ollama is reachable, use Ollama.
    Else return None to signal fallback.
    """
    content_blocks = []
    for c in contexts:
        m = c.get("metadata", {})
        src = m.get("source", "unknown")
        excerpt = c["text"][:800]
        content_blocks.append(f"[{src}]\n{excerpt}")

    prompt = (
        "You are a clinical assistant. Answer the user's question using ONLY the provided excerpts. "
        "Cite sources as [short-filename] at the end of sentences.\n\n"
        f"Question: {question}\n\nExcerpts:\n" + "\n\n".join(content_blocks) +
        "\n\nAnswer succinctly with bullet points and source tags."
    )

    if USE_OPENAI:
        try:
            from openai import OpenAI
            client = OpenAI()
            resp = client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                messages=[{"role":"user","content":prompt}],
                temperature=0.2,
            )
            return resp.choices[0].message.content
        except Exception:
            return None

    