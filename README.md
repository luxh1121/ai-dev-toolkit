# AI Dev Toolkit 🛠️

A collection of practical scripts and tools for AI-assisted software development.

## Tools

### 📈 Stock Analyzer
Analyze stocks using Yahoo Finance data with 8-dimension scoring.

```bash
python scripts/stock_analyzer.py AAPL --fast
```

### 🔍 GitHub Bounty Scanner
Find open bounty issues on GitHub, filter by language, stars, and competition level.

```bash
python scripts/bounty_scanner.py --min-stars 100 --min-bounty 20
```

### 🧠 Context Manager
File-based memory system for AI agents to persist context across sessions.

```bash
python scripts/context_manager.py --action save --key "project-status" --value "in progress"
```

## Tech Stack

- Python 3.11+
- TypeScript / Node.js
- Yahoo Finance API
- GitHub API

## Getting Started

```bash
git clone https://github.com/luxh1121/ai-dev-toolkit.git
cd ai-dev-toolkit
pip install -r requirements.txt
```

## Contributing

Contributions welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting PRs.

## License

MIT License - see [LICENSE](LICENSE) for details.
