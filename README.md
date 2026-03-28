<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0a0f1e,35:0f2a1a,70:064e3b,100:10b981&height=230&section=header&text=Smart%20DSA%20Tracker&fontSize=52&fontColor=ffffff&fontAlignY=38&desc=AI-Powered%20DSA%20Practice%20Platform%20%E2%80%A2%20Analytics%20%E2%80%A2%20Progress%20Tracking%20%E2%80%A2%20Smart%20Suggestions&descAlignY=58&descSize=15&animation=fadeIn" />

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=18&duration=2500&pause=800&color=10B981&center=true&vCenter=true&width=760&lines=Log+Problems+%E2%80%94+Topic+%7C+Difficulty+%7C+Time+%7C+Platform+%F0%9F%93%9D;5+Interactive+Chart.js+Analytics+Dashboards+%F0%9F%93%8A;Built-in+Timer+%E2%80%94+Auto-Fill+Time+Taken+%E2%8F%B1%EF%B8%8F;AI+Suggestion+Engine+%E2%80%94+3+Smart+Strategies+%F0%9F%A4%96;Offline-First+SQLite+%E2%80%94+Zero+Cloud+Setup+%F0%9F%97%84%EF%B8%8F" />

<br/><br/>

[![GitHub](https://img.shields.io/badge/GitHub-Smart--DSA--Tracker-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Bhogi123-T/Smart-DSA-Practice-Tracker)
[![Author](https://img.shields.io/badge/Author-Bhogeswara%20Rao%20T-10b981?style=for-the-badge)](https://github.com/Bhogi123-T)
[![License](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](LICENSE)

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Chart.js](https://img.shields.io/badge/Chart.js-4-FF6384?style=flat-square&logo=chartdotjs&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![Font Awesome](https://img.shields.io/badge/Font%20Awesome-6-528DD7?style=flat-square&logo=fontawesome&logoColor=white)
![JetBrains Mono](https://img.shields.io/badge/JetBrains%20Mono-Font-000000?style=flat-square&logo=jetbrains&logoColor=white)

</div>

---

## 📌 Overview

**Smart DSA Practice Tracker** is a full-featured, locally-running DSA preparation platform built for serious interview prep. Log every problem you solve, time yourself with a built-in countdown, explore your practice patterns through **5 interactive Chart.js dashboards**, and let the **rule-based AI engine** tell you exactly what to practice next — based on your gaps, strengths, and speed.

No cloud. No subscriptions. Just a single `python app.py` and you're running.

---

## ✨ Platform Features

<table>
<tr>
<td width="50%" valign="top">

### 📝 Problem Logger
- Log any DSA problem in seconds
- Fields: **Title · Topic · Difficulty · Time Taken · Platform · Notes**
- Supports LeetCode, GFG, Codeforces, HackerRank & custom entries
- Full search & filter by topic or difficulty

</td>
<td width="50%" valign="top">

### ⏱️ Built-In Timer
- Start timing the moment you begin a problem
- Auto-fills the **Time Taken** field on log submission
- Tracks real solve time — no manual entry guesswork
- Resets cleanly between problems

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📊 Rich Analytics — 5 Charts
- 🍩 **Topic Distribution** — doughnut chart
- 🥧 **Difficulty Breakdown** — pie chart
- 📈 **Daily Progress** — line chart (last 14 days)
- 📊 **Avg Time per Topic** — bar chart
- 📅 **Practice by Day of Week** — bar chart

</td>
<td width="50%" valign="top">

### 🤖 AI Suggestion Engine
- **Gap Fill** — Easy starters for untouched topics
- **Level Up** — Medium/Hard challenges in your strongest areas
- **Speed Drill** — Easy re-practice when avg time > 40 min
- **Quick Log** — log a suggestion directly from the suggestions page

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📋 Problem History
- Full searchable table of all logged problems
- Filter by **topic** and **difficulty** simultaneously
- Delete individual entries
- Timestamps and platform tracked per entry

</td>
<td width="50%" valign="top">

### 🎨 Dark Glassmorphic UI
- Full custom design system (`static/css/style.css`)
- Dark glassmorphism aesthetic — clean & distraction-free
- Inter font for UI · JetBrains Mono for code elements
- Font Awesome 6 icons throughout

</td>
</tr>
</table>

---

## 🤖 AI Suggestion Logic

The engine runs **3 strategies** against your full solve history to pick the perfect next problem:

<br/>

```
Your Solved History (SQLite)
           ↓
Strategy 1 — GAP FILL
  → Topics with zero attempts detected
  → Suggests Easy problems to get started

Strategy 2 — LEVEL UP
  → Topics where you've solved 3+ problems with high accuracy
  → Pushes you to Medium or Hard challenges

Strategy 3 — SPEED DRILL
  → Topics where avg solve time > 40 minutes
  → Re-recommends Easy problems to build speed & pattern recognition

           ↓
Ranked Suggestion List
           ↓
One-Click Quick Log from Suggestion Page
```

---

## 📊 Analytics Dashboard

| Chart | Type | Insight |
|-------|------|---------|
| Topic Distribution | 🍩 Doughnut | Which topics you practice most vs. ignore |
| Difficulty Breakdown | 🥧 Pie | Your Easy / Medium / Hard ratio |
| Daily Progress (14 days) | 📈 Line | Consistency and streak visibility |
| Avg Time per Topic | 📊 Bar | Where you're slow — Speed Drill candidates |
| Practice by Day of Week | 📅 Bar | Your most and least productive days |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python 3 · Flask |
| **Database** | SQLite3 — auto-created on first run, zero setup |
| **Frontend** | Vanilla HTML5 · CSS3 · JavaScript |
| **Charts** | Chart.js 4 — 5 interactive visualizations |
| **Icons** | Font Awesome 6 |
| **Typography** | Inter (UI) · JetBrains Mono (code) |

---

## 🏗️ Project Structure

```
Smart-DSA-Practice-Tracker/
│
├── app.py                   # Flask app — routes, SQLite logic & AI suggestion engine
├── dsa_tracker.db           # SQLite database (auto-created on first run)
├── requirements.txt         # Python dependencies
│
├── templates/
│   ├── base.html            # Shared layout, navbar & global styles
│   ├── index.html           # Home dashboard — stats summary
│   ├── log.html             # Log problem form + built-in timer
│   ├── problems.html        # Problem history — search, filter, delete
│   ├── analytics.html       # 5-chart analytics dashboard
│   └── suggest.html         # AI suggestions + Quick Log
│
└── static/
    ├── css/
    │   └── style.css        # Full design system — dark glassmorphism
    └── js/
        └── main.js          # Global JS utilities — timer, filters, UI logic
```

---

## 🚀 Quick Start

### Prerequisites

- Python **3.x** installed
- That's it — SQLite is built into Python, no extra database setup needed

---

### 1. Clone the Repository

```bash
git clone https://github.com/Bhogi123-T/Smart-DSA-Practice-Tracker.git
cd Smart-DSA-Practice-Tracker
```

### 2. Install Dependencies

```bash
pip install flask
```

### 3. Run the App

```bash
python app.py
```

### 4. Open in Browser

```
http://localhost:5050
```

> The SQLite database (`dsa_tracker.db`) is created automatically on first run — no manual setup required.

---

## 🗺️ User Flow

```
Open Platform (localhost:5050)
         ↓
Start Timer → Solve Problem → Stop Timer
         ↓
Log Problem (title, topic, difficulty, time, platform, notes)
         ↓
View Problem History (search & filter)
         ↓
Explore Analytics Dashboard (5 charts)
         ↓
Check AI Suggestions → Quick Log Recommended Problem
         ↓
Repeat — track your growth over time 🚀
```

---

## 🎯 Who Is This For?

| Profile | How the Tracker Helps |
|---------|----------------------|
| 🎓 CS Students | Structured daily practice with visibility into weak areas |
| 💼 Placement Seekers | Track consistency and topic coverage before campus placements |
| 🏆 FAANG Aspirants | Identify and close gaps across all DSA topics systematically |
| 🔁 Career Switchers | Build & verify DSA fundamentals with measurable progress |

---

## 🤝 Contributing

```bash
# 1. Fork the repository
# 2. Create your feature branch
git checkout -b feature/your-feature-name

# 3. Commit your changes
git commit -m "feat: describe your change"

# 4. Push and open a Pull Request
git push origin feature/your-feature-name
```

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:10b981,50:064e3b,100:0a0f1e&height=130&section=footer&animation=fadeIn" />

**Developed & Designed by [Bhogeswara Rao T](https://github.com/Bhogi123-T) · Chennai, India**

*"Every problem logged is a step closer to the offer."* 🚀

</div>
