import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from app.core.config import OLLAMA_BASE_URL, OLLAMA_TIMEOUT_SECONDS


def generate_with_ollama(query: str, chunks, model_name: str) -> str:
    context = "\n\n".join(
        f"[Page {chunk.get('metadata', {}).get('page', 'unknown')}]\n{chunk['text']}"
        for chunk in chunks
    )
    prompt = f"""Answer the question using only the supplied context.
If the context does not contain the answer, say that clearly.
Cite supporting pages inline as [Page N].

Context:
{context}

Question: {query}
Answer:"""
    payload = json.dumps(
        {"model": model_name, "prompt": prompt, "stream": False}
    ).encode("utf-8")
    request = Request(
        f"{OLLAMA_BASE_URL.rstrip('/')}/api/generate",
        data=payload,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=OLLAMA_TIMEOUT_SECONDS) as response:
            result = json.load(response)
    except (HTTPError, URLError, TimeoutError, ValueError) as error:
        raise RuntimeError(f"Ollama generation failed: {error}") from error

    answer = result.get("response", "").strip()
    if not answer:
        raise RuntimeError("Ollama returned an empty response.")
    return answer
