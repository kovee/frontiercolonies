# Repository Guidelines for AI Agents

## Rules

- Do not read or modify the contents of the notes directory.
- Do not modify the bible when working on a book.

## Directory Structure

```text
frontiercolonies/
├── .claude/                    # Claude Code configuration
│   ├── agents                  # Sub-agents
│   ├── rules                   # Claude rules
│   └── skills                  # Claude skills
├── analysis/                   # Source book analysis
│   ├── src/                    # Source books (txt/md)
│   └── output/                 # Generated analyses
├── bible/                      # Bible of the world of Frontier Colonies
│   ├── characters/             # Characters of the Frontier Colonies universe
│   │   ├── character_name/     # Character directory for all character related documents and images
│   │   └── .../                # Additional character directories
│   ├── world/                  # Guide to the Frontier Colonies universe
│   │   ├── bestiarium          # Directory of monsters and other animals in the Frontier Colonies universe
│   │   ├── empires/            # Directory of empires in the Frontier Colonies universe
│   │   ├── locations/          # Directory of important locations in the Frontier Colonies universe
│   │   ├── races/              # Directory of races in the Frontier Colonies universe
│   │   ├── organizations/      # Directory of organizations in the Frontier Colonies universe
│   │   └── technology/         # Directory of technology related articles in the Frontier Colonies universe
│   │   └── vehicles/           # Directory of important vehicles in the Frontier Colonies universe
│   ├── narrative_structure.md  # Narrative structure patterns
│   ├── narrative_style.md      # Writing style rules for books
│   ├── visual_style.md         # Visual style rules for concept art
│   └── CLAUDE.md               # Claude configuration
├── books/                      # Books set in the Frontier Colonies universe
│   ├── book_one/               # Manuscript of book one.
│   │   ├── chapters/           # Per chapter manuscript of book one.
│   │   │   ├── 01-<title>.md   # Manuscript of chapter one
│   │   │   └── ...
│   │   ├── state/              # TRANSIENT - versioned per chapter
│   │   │   ├── current/        # Symlink to latest chapter state
│   │   │   ├── chapter-NN      # Archived states after each chapter
│   │   │   └── templates/      # Various templates to use for state files
│   │   ├── summaries/          # Per chapter summaries of book one
│   │   │   ├── 01-<title>.md   # 150-word summary of chapter one
│   │   │   └── ...   
│   │   ├── outline.md          # Overall outline of book one.
│   │   └── synopsis.md         # Story pitch and summary
│   ├── .../                    # Additional books
│   ├── continuity.md           # Continuity document to ensure consistency across chapters, and across books.
│   └── CLAUDE.md               # Claude configuration
├── notes/                      # Additional notes and research data
│   └── .../
├── scripts/                    # Utility scripts
│   └── .../
├── .work/                      # Temporary files
├── AGENTS.md                   # AI agent configuration
├── CLAUDE.md                   # Claude configuration
└── README.md                   # Repository README
```

## Visual Style

- Detailed visual style guide for content creation is in the [visual style guide](bible/visual_style.md).
