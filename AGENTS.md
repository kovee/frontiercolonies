# Repository Guidelines for AI Agents

# Rules

- Do not read or modify the contents of the notes directory.

## Directory Structure

```text
frontiercolonies/
├── .claude/                    # Claude Code configuration
│   ├── agents                  # Sub-agents
│   ├── rules                   # Claude rules
│   └── skills                  # Claude skills
├── bible/                      # Bible of the world of Frontier Colonies
│   ├── characters/             # Characters of the Frontier Colonies universe
│   │   ├── character_name/     # Character directory for all character related documents and images
│   │   └── .../                # Additional character directories
│   ├── world/                  # Guide to the Frontier Colonies universe
│   │   ├── empires/            # Directory of empires in the Frontier Colonies universe
│   │   ├── races/              # Directory of races in the Frontier Colonies universe
│   │   ├── technology/         # Directory of technology related articles in the Frontier Colonies universe
│   └── CLAUDE.md               # Claude configuration
├── books/                      # Books set in the Frontier Colonies universe
│   ├── book_one/               # Manuscript of book one.
│   │   ├── chapters/           # Per chapter manuscript of book one.
│   │   │   ├── 01-<title>.md   # Manuscript of chapter one
│   │   │   └── ...   
│   │   ├── summaries/          # Per chapter summaries of book one.
│   │   │   ├── 01-<title>.md   # 150 world summary of chapter one.
│   │   │   └── ...   
│   │   └── outline.md          # Overall outline of book one.
│   ├── .../                    # Additional books
│   ├── continuity.md           # Continuity document to ensure consistency across chapters, and across books.
│   └── CLAUDE.md               # Claude configuration
├── notes/                      # Additional notes and research data
│   └── .../
├── AGENTS.md                   # AI agent configuration
├── CLAUDE.md                   # Claude configuration
└── README.md                   # Repository README
```

## Visual Style

- Detailed visual style guide for content ceation is in the [visual style guide](bible/visual_style.md).
