# MCRDSE Chaos-to-Second-Brain Demo

Created by Narendra Khatpe

## What this demonstrates

This is a small working prototype for the MCRDSE task:

> Take a messy repo and bring order to it with AI.

The demo shows four things:

1. **Clean it up** — organize messy files into a clear repo structure.
2. **Automate it** — run the cleanup script on a schedule using cron.
3. **Track it** — capture a manifest of every file being organized.
4. **Second brain** — create a searchable memory index so content can be retrieved later.

## Why I built it this way

A founder-agent workflow creates a lot of content quickly: prompts, scripts, notes, outreach ideas, customer docs, logs, and drafts. If that content is not organized, the team loses context.

This prototype turns chaos into a repeatable system:

```text
messy repo
   ↓
organizer script
   ↓
clean folders + content tracker
   ↓
second brain index
   ↓
search/retrieval
```

## Repo structure

```text
demo_messy_repo/          # intentionally messy files
tools/
  organize_repo.py        # cleanup + tracking + second-brain indexing
  reset_demo.py           # recreates the messy demo files
  search_brain.py         # searches the second-brain index
  tidy_cron.sh            # cron-friendly wrapper
organized/                # organized output after script runs
second_brain/             # manifest + index + sqlite database
cron_sample.txt           # example cron schedule
```

## How to run

From the project root:

```bash
python tools/reset_demo.py
python tools/organize_repo.py --target demo_messy_repo
python tools/search_brain.py "customer"
```

## Cron automation

Example cron job:

```bash
0 9 * * * /usr/bin/python3 /path/to/mcrdse-chaos-to-second-brain-demo/tools/organize_repo.py --target /path/to/mcrdse-chaos-to-second-brain-demo/demo_messy_repo >> /path/to/mcrdse-chaos-to-second-brain-demo/tidy.log 2>&1
```

This runs every day at 9:00 AM.

## How AI was used

I would use AI in two places:

1. **Designing the taxonomy**  
   Asking AI to propose a clean repo structure based on messy files.

2. **Second-brain retrieval layer**  
   Turning file names, content previews, and tags into searchable memory.

For this demo, I kept the implementation local and reproducible without API keys. The categorization is rule-based but structured like an agent workflow: scan, classify, organize, track, index, retrieve.

## How I would extend it

- Add Claude/OpenAI classification for ambiguous files.
- Add embeddings/vector search for semantic memory.
- Add GitHub Actions or server cron for scheduled cleanup.
- Push new/changed content into Notion, Airtable, or a CRM.
- Add Slack/email alerts when important files are created.
- Add human review for sensitive or customer-facing content.
