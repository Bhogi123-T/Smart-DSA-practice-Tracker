# 🧠 Smart DSA Practice Tracker

A full-featured DSA practice tracker built with Python + Flask + SQLite + Chart.js.

## ✨ Features
- **Log Problems** — record title, topic, difficulty, time taken, platform & notes
- **Built-in Timer** — time yourself while solving, auto-fill the time field
- **Problem History** — search, filter by topic/difficulty, delete entries
- **Rich Analytics** — 5 interactive Chart.js charts:
  - Topic distribution (doughnut)
  - Difficulty breakdown (pie)
  - Daily progress for last 14 days (line)
  - Average time per topic (bar)
  - Practice by day of week (bar)
- **AI Suggestions** — rule-based engine picks next problems based on:
  - Unexplored topics → suggests Easy starters
  - Strong topics → recommends harder challenges
  - Slow topics → recommends easier problems to build speed
- **Quick Log** — log a suggested problem directly from the suggestion page

## 🛠 Tech Stack
| Layer    | Tech |
|----------|------|
| Backend  | Python 3 + Flask |
| Database | SQLite (built-in) |
| Frontend | Vanilla HTML/CSS/JS |
| Charts   | Chart.js 4 |
| Icons    | Font Awesome 6 |
| Fonts    | Inter + JetBrains Mono |

## 🚀 Setup

```bash
pip install flask
python app.py
```

Then open → http://localhost:5050

## 📁 Project Structure
```
├── app.py               ← Flask app + AI engine
├── dsa_tracker.db       ← SQLite database (auto-created)
├── requirements.txt
├── templates/
│   ├── base.html        ← Shared layout & navbar
│   ├── index.html       ← Home dashboard
│   ├── log.html         ← Log problem form + timer
│   ├── problems.html    ← History table with filters
│   ├── analytics.html   ← Charts dashboard
│   └── suggest.html     ← AI suggestions page
└── static/
    ├── css/style.css    ← Full design system (dark glassmorphism)
    └── js/main.js       ← Global JS utilities
```

## 🤖 AI Suggestion Logic
The engine applies 3 strategies on your solved history:
1. **Gap Fill** — suggest Easy problems for topics never attempted
2. **Level Up** — push to Medium/Hard in your strongest topics
3. **Speed Drill** — re-recommend Easy if avg. time > 40 min in a topic
