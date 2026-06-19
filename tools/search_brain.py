"""
Search the second-brain SQLite index.

Run:
    python tools/search_brain.py "customer"
"""

from pathlib import Path
import argparse
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "second_brain" / "brain.db"


def search(query: str):
    if not DB_PATH.exists():
        raise FileNotFoundError("brain.db not found. Run organize_repo.py first.")

    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        """
        SELECT organized_path, category, tags, preview
        FROM documents
        WHERE lower(original_path) LIKE ?
           OR lower(organized_path) LIKE ?
           OR lower(tags) LIKE ?
           OR lower(preview) LIKE ?
        ORDER BY created_at DESC
        """,
        tuple([f"%{query.lower()}%"] * 4),
    ).fetchall()
    conn.close()
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Search the second-brain index.")
    parser.add_argument("query", help="Search term")
    args = parser.parse_args()

    rows = search(args.query)
    print(f"Results for: {args.query}\n")

    if not rows:
        print("No results found.")
        return

    for path, category, tags, preview in rows:
        print(f"- {path}")
        print(f"  category: {category}")
        print(f"  tags: {tags}")
        print(f"  preview: {preview}\n")


if __name__ == "__main__":
    main()
