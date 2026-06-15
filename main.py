"""
main.py — Entry point for the ML Recommender System.

Starts an interactive CLI that lets the user choose between the movie
and video-game recommenders.

Usage::

    python main.py
"""

from __future__ import annotations

import sys

from src.recommender.game import GameRecommender
from src.recommender.generative import extract_movie_title, generate_explanation
from src.recommender.movie import MovieRecommender


# ── Domain loops ──────────────────────────────────────────────────────────────

def run_movies() -> None:
    """Interactive recommendation loop for movies."""
    print("\n📁 Cargando películas...")
    try:
        rec = MovieRecommender("movies.csv")
    except FileNotFoundError:
        print("❌ No se encontró movies.csv. Colócalo en el directorio raíz.")
        return

    print("✅ Listo. Escribe consultas como 'Recomiéndame algo parecido a Toy Story'")
    while True:
        try:
            q = input("\n🎬 Tu consulta (o 'salir'): ").strip()
        except (KeyboardInterrupt, EOFError):
            break
        if q.lower() == "salir":
            break

        ref_title = extract_movie_title(q)
        if not ref_title:
            print("❌ No identifiqué una película en tu consulta.")
            continue

        recs = rec.recommend(ref_title, top_n=5)
        if not recs:
            print(f"🤷 No encontré películas similares a '{ref_title}'.")
            continue

        explanation = generate_explanation("películas", q, recs, ref_title)
        print("\n🎥 Recomendaciones:")
        for i, r in enumerate(recs, 1):
            print(f"  {i}. {r}")
        print(f"\n💬 {explanation}")


def run_games() -> None:
    """Interactive recommendation loop for video games."""
    print("\n🎮 Cargando videojuegos...")
    try:
        rec = GameRecommender("vgsales.csv")
    except FileNotFoundError:
        print("❌ No se encontró vgsales.csv. Colócalo en el directorio raíz.")
        return

    print("✅ Listo. Prueba: 'Algo como Dark Souls pero relajante'")
    while True:
        try:
            q = input("\n🎮 Tu consulta (o 'salir'): ").strip()
        except (KeyboardInterrupt, EOFError):
            break
        if q.lower() == "salir":
            break

        recs, ref = rec.recommend_with_relaxation(q, top_n=5)
        if not recs:
            print("🤷 No encontré juegos que coincidan.")
            continue

        explanation = generate_explanation("videojuegos", q, recs, ref)
        print("\n🕹️ Recomendaciones:")
        for i, r in enumerate(recs, 1):
            print(f"  {i}. {r}")
        print(f"\n💬 {explanation}")


# ── Entry point ───────────────────────────────────────────────────────────────

def main() -> None:
    """Main CLI entry point."""
    print("🎮🎬 SISTEMA DE RECOMENDACIÓN + IA GENERATIVA 🎬🎮")
    print("1. Películas (movies.csv)")
    print("2. Videojuegos (vgsales.csv)")

    try:
        choice = input("Elige 1 o 2: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nSaliendo.")
        sys.exit(0)

    if choice == "1":
        run_movies()
    elif choice == "2":
        run_games()
    else:
        print("Opción no válida. Ejecuta de nuevo y elige 1 o 2.")


if __name__ == "__main__":
    main()
