"""Fetch metadata and artwork for all movies using TMDB."""

import asyncio
import os
import sys

os.environ["CINEVAULT_TMDB_API_KEY"] = "bba118f2f1f3e321e13340135042cfe4"

import httpx


async def main():
    base = "http://127.0.0.1:8686"
    api_key = "bba118f2f1f3e321e13340135042cfe4"
    tmdb_base = "https://api.themoviedb.org/3"
    img_base = "https://image.tmdb.org/t/p"

    # Get all movie IDs
    all_movies = []
    offset = 0
    while True:
        r = httpx.get(f"{base}/api/movies", params={"offset": offset, "limit": 100})
        data = r.json()
        movies = data["movies"]
        all_movies.extend(movies)
        if len(movies) < 100:
            break
        offset += 100

    print(f"Found {len(all_movies)} movies in database")

    # For each movie, search TMDB, get details, download artwork
    succeeded = 0
    failed = 0
    skipped = 0

    async with httpx.AsyncClient(timeout=30.0) as client:
        # v3 API key used as query param
        params_base = {"api_key": api_key}

        for i, movie in enumerate(all_movies):
            title = movie["title"]
            year = movie.get("year")
            movie_id = movie["id"]

            # Skip if already has tmdb_id
            if movie.get("tmdb_id"):
                skipped += 1
                if skipped % 50 == 0:
                    print(f"  [{i+1}/{len(all_movies)}] Skipped {skipped} (already have metadata)")
                continue

            try:
                # Search TMDB
                search_params = {**params_base, "query": title, "language": "en", "include_adult": False}
                if year:
                    search_params["year"] = year

                search_resp = await client.get(f"{tmdb_base}/search/movie", params=search_params)
                search_resp.raise_for_status()
                results = search_resp.json().get("results", [])

                if not results:
                    failed += 1
                    continue

                # Pick best match
                best = results[0]
                for r in results:
                    r_year = (r.get("release_date") or "")[:4]
                    if r_year and year and abs(int(r_year) - year) <= 1:
                        best = r
                        break

                tmdb_id = best["id"]

                # Get full details
                detail_resp = await client.get(
                    f"{tmdb_base}/movie/{tmdb_id}",
                    params={**params_base, "language": "en", "append_to_response": "credits,external_ids"},
                )
                detail_resp.raise_for_status()
                details = detail_resp.json()

                # Build update payload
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

                # Update movie in DB
                httpx.put(f"{base}/api/movies/{movie_id}", json=update)

                # Download poster
                poster_path = best.get("poster_path")
                if poster_path:
                    poster_url = f"{img_base}/w500{poster_path}"
                    img_resp = await client.get(poster_url)
                    if img_resp.status_code == 200:
                        import hashlib
                        from pathlib import Path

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
                        from pathlib import Path

                        assets = Path.home() / ".cinevault" / "assets" / "backdrops"
                        assets.mkdir(parents=True, exist_ok=True)
                        fname = f"{movie_id}_{hashlib.md5(backdrop_url.encode()).hexdigest()}.jpg"
                        (assets / fname).write_bytes(img_resp.content)

                succeeded += 1
                if succeeded % 10 == 0:
                    print(f"  [{i+1}/{len(all_movies)}] {succeeded} succeeded, {failed} failed")

                # Rate limit: 40 requests per 10 seconds
                await asyncio.sleep(0.3)

            except Exception as e:
                failed += 1
                if failed <= 5:
                    print(f"  Error on movie id={movie_id}: {e}")

    print(f"\nDone! {succeeded} metadata fetched, {failed} failed, {skipped} skipped")


if __name__ == "__main__":
    asyncio.run(main())
