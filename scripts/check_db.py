import asyncio
import app.models
from app.database.session import get_session_factory
from app.models.movie import Movie
from sqlalchemy import select, func


async def main():
    factory = get_session_factory()
    async with factory() as session:
        r1 = await session.execute(select(func.count(Movie.id)))
        total = r1.scalar()
        r2 = await session.execute(select(func.count(Movie.id)).where(Movie.tmdb_id.isnot(None)))
        tmdb = r2.scalar()
        r3 = await session.execute(select(func.count(Movie.id)).where(Movie.poster_path.isnot(None)))
        poster = r3.scalar()
        r4 = await session.execute(select(func.count(Movie.id)).where(Movie.backdrop_path.isnot(None)))
        backdrop = r4.scalar()
        print(f"Total: {total}, TMDB: {tmdb}, Poster: {poster}, Backdrop: {backdrop}")

        r5 = await session.execute(select(Movie.id, Movie.title, Movie.poster_path, Movie.backdrop_path).where(Movie.poster_path.isnot(None)).limit(5))
        for row in r5:
            print(f"  id={row[0]}, title={repr(str(row[1])[:40])}, poster={repr(row[2])}, backdrop={repr(row[3])}")

        r6 = await session.execute(select(Movie.id, Movie.title, Movie.poster_path).where(Movie.poster_path.is_(None)).limit(5))
        for row in r6:
            print(f"  NO POSTER: id={row[0]}, title={repr(str(row[1])[:40])}")


asyncio.run(main())
