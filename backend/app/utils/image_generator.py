import urllib.parse
import hashlib


def seeded_poster_url(title: str) -> str:
    """
    Deterministic poster image per movie
    """
    seed = int(hashlib.md5(title.encode()).hexdigest(), 16) % 1000
    return f"https://picsum.photos/seed/{seed}/300/450"


def backdrop_url(title: str) -> str:
    """
    Cinematic backdrop (non-deterministic but realistic)
    """
    query = urllib.parse.quote_plus(f"{title} movie cinema")
    return f"https://source.unsplash.com/featured/?{query}"
