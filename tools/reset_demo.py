"""
Reset the messy demo repo so the Loom can show the cleanup live.
"""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
MESSY = ROOT / "demo_messy_repo"
ORGANIZED = ROOT / "organized"
SECOND_BRAIN = ROOT / "second_brain"

MESSY_CONTENT = {
    "draft_founder_email.txt": "Draft: Hey Alex, week two is where the ritual starts to feel less like a product and more like a practice.",
    "customer_churn_notes.md": "# Churn notes\nCustomers who do not reorder by day 45 may need education, support, or formula guidance.",
    "random_prompt_v2.txt": "Prompt: Write in the founder voice. Be direct, reflective, and avoid medical claims.",
    "mini_app.py": "def hello():\n    print('agent workflow placeholder')\n\nhello()\n",
    "orders_export.csv": "customer_id,product,order_total,is_subscription\nC001,MCRDSE Gummies,35,false\nC002,Focus Blend,72,true\n",
    "agent_memory.json": '{"memory_goal": "Track customer lifecycle state and retrieve prior context."}',
    "old_debug.log": "INFO: created nurture draft\nWARNING: missing lifecycle tag\n",
    "content_ideas.md": "# Content ideas\n- 90-day reset story\n- Why rest days matter\n- Beginner ritual guide\n",
}


def main() -> None:
    for folder in [MESSY, ORGANIZED, SECOND_BRAIN]:
        if folder.exists():
            shutil.rmtree(folder)
        folder.mkdir(parents=True, exist_ok=True)

    for filename, content in MESSY_CONTENT.items():
        (MESSY / filename).write_text(content, encoding="utf-8")

    print(f"Reset complete. Created {len(MESSY_CONTENT)} messy files in {MESSY}")


if __name__ == "__main__":
    main()
