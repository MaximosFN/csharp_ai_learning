"""Fetch metadata/artwork for remaining movies using English names from filenames."""

import asyncio
import os
import re
import sys
from pathlib import Path

os.environ["CINEVAULT_TMDB_API_KEY"] = "bba118f2f1f3e321e13340135042cfe4"

import httpx


def extract_english_title(filename: str) -> str:
    """Extract the English title from a mixed-language filename."""
    stem = Path(filename).stem

    # Extract English words (ASCII letters, digits, spaces, common punctuation)
    english_parts = re.findall(r'[A-Za-z0-9][A-Za-z0-9\s\-:\'&!.,]+', stem)
    if not english_parts:
        return ""

    # Take the longest English segment as the title
    best = max(english_parts, key=len).strip()

    # Remove known noise patterns
    noise = [
        r'\b(online|dubbed|greek|1080p|720p|4k|bluray|brrip|webrip|hdtv|hdrip|x264|x265|hevc|aac|mp4|mkv)\b',
        r'\b(S\d+E\d+|S\d+|E\d+)\b',
        r'\b\d{4}\b',  # years
        r'[\[\(\{].*?[\]\)\}]',  # brackets
    ]
    for pattern in noise:
        best = re.sub(pattern, ' ', best, flags=re.IGNORECASE)

    # Clean up
    best = re.sub(r'\s+', ' ', best).strip(' -_.,:')

    # If nothing meaningful left, return empty
    if len(best) < 2:
        return ""

    return best


async def main():
    base = "http://127.0.0.1:8686"
    api_key = "bba118f2f1f3e321e13340135042cfe4"
    tmdb_base = "https://api.themoviedb.org/3"
    img_base = "https://image.tmdb.org/t/p"

    # Get all movies without tmdb_id
    all_movies = []
    offset = 0
    while True:
        r = httpx.get(f"{base}/api/movies", params={"offset": offset, "limit": 100})
        data = r.json()
        movies = data["movies"]
        for m in movies:
            if not m.get("tmdb_id"):
                all_movies.append(m)
        if len(data["movies"]) < 100:
            break
        offset += 100

    print(f"Found {len(all_movies)} movies without metadata")

    succeeded = 0
    failed = 0
    failed_titles = []

    async with httpx.AsyncClient(timeout=30.0) as client:
        params_base = {"api_key": api_key}

        for i, movie in enumerate(all_movies):
            movie_id = movie["id"]
            filename = movie.get("file_name", "")
            title = extract_english_title(filename)

            if not title:
                failed += 1
                failed_titles.append(f"id={movie_id} (no English in: {filename[:40]})")
                continue

            try:
                search_params = {**params_base, "query": title, "language": "en", "include_adult": False}
                search_resp = await client.get(f"{tmdb_base}/search/movie", params=search_params)
                search_resp.raise_for_status()
                results = search_resp.json().get("results", [])

                if not results:
                    failed += 1
                    if failed <= 20:
                        failed_titles.append(f"id={movie_id} no results for: {title[:50]}")
                    continue

                best = results[0]

                tmdb_id = best["id"]

                detail_resp = await client.get(
                    f"{tmdb_base}/movie/{tmdb_id}",
                    params={**params_base, "language": "en", "append_to_response": "credits,external_ids"},
                )
                detail_resp.raise_for_status()
                details = detail_resp.json()

                update = {
                    "tmdb_id": tmdb_id,
                    "description": details.get("overview", ""),
                    "rating": details.get("vote_average", 0),
                    "vote_count": details.get("vote_count", 0),
                    "tagline": details.get("tagline", ""),
                    "runtime": (details.get("runtime") or 0) * 60,
                }

                if details.get("release_date"):
                    try:
                        update["year"] = int(details["release_date"][:4])
                    except (ValueError, IndexError):
                        pass

                ext = details.get("external_ids", {})
                if ext.get("imdb_id"):
                    update["imdb_id"] = ext["imdb_id"]

                httpx.put(f"{base}/api/movies/{movie_id}", json=update)

                # Download poster
                poster_path = best.get("poster_path")
                if poster_path:
                    poster_url = f"{img_base}/w500{poster_path}"
                    img_resp = await client.get(poster_url)
                    if img_resp.status_code == 200:
                        import hashlib
                        assets = Path.home() / ".cinevault" / "assets" / "posters"
                        assets.mkdir(parents=True, exist_ok=True)
                        fname = f"{movie_id}_{hashlib.md5(poster_url.encode()).hexdigest()}.jpg"
                        (assets / fname).write_bytes(img_resp.content)

                # Download backdrop
                backdrop_path = best.get("backdrop_path")
                if backdrop_path:
                    backdrop_url = f"{img_base}/w1280{backdrop_path}"
                    img_resp = await client.get(backdrop_url)
                    if img_resp.status_code == 200:
                        import hashlib
                        assets = Path.home() / ".cinevault" / "assets" / "backdrops"
                        assets.mkdir(parents=True, exist_ok=True)
                        fname = f"{movie_id}_{hashlib.md5(backdrop_url.encode()).hexdigest()}.jpg"
                        (assets / fname).write_bytes(img_resp.content)

                succeeded += 1
                if succeeded % 10 == 0:
                    print(f"  [{i+1}/{len(all_movies)}] {succeeded} succeeded, {failed} failed")

                await asyncio.sleep(0.3)

            except Exception as e:
                failed += 1
                if failed <= 5:
                    print(f"  Error on movie {movie_id}: {e}")

    print(f"\nDone! {succeeded} succeeded, {failed} failed")
    if failed_titles:
        print(f"\nFirst failed titles:")
        for t in failed_titles[:10]:
            print(f"  {t}")


if __name__ == "__main__":
    asyncio.run(main())
