# 🏏 IPL Toss Predictor Dashboard — 2008 to 2025

> A Python-powered, data-driven interactive dashboard that predicts IPL toss outcomes using historical patterns from **1,169 matches across 18 seasons (2008–2025)**.

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)

---

## ✨ Features

### 🎯 Toss Prediction Engine
- Select two teams, a venue, and match type
- Weighted probability model based on historical toss win rates
- Team-specific venue behavior analysis (field-first vs bat-first tendency)
- Head-to-head toss record display
- Match win probability based on toss outcome

### 🏏 Team Analytics
- **Toss Win Rate** — All-time toss win percentage for each team
- **Field First %** — How often each team chooses to field after winning the toss
- **Match Win % When Toss Won** — The toss advantage metric per team
- **Team Comparison Radar** — Spider chart to overlay and compare team profiles

### 🏟️ Venue Intelligence
- Searchable venue table with field-first %, bat %, and trend indicators
- **Interactive Heatmap** — Color-coded grid showing field-first tendency across all venues
- Team-specific venue behavior data

### ⚔️ Head-to-Head Records
- Select any two teams to see detailed H2H toss and match win records
- Top 20 rivalry matchups table
- Visual comparison cards

### 📈 Trends & Accuracy
- **Field First % by Season** (2008–2025) — line chart showing the dramatic shift toward fielding first
- **Team Decision Distribution** — stacked bar chart of bat vs field choices per team
- **Toss → Match Win Accuracy** — season-by-season correlation tracker

### 📅 Season Explorer
- Drill into any individual season (IPL 1 through IPL 18)
- Per-season stats: matches, field %, toss-win correlation, top toss winner, super overs
- Donut chart showing bat vs field decision split
- Season highlights and biggest win details

### 🌟 Player of the Match (POTM)
- Top 30 POTM award winners across all IPL history
- Toss correlation analysis — does winning the toss help players win POTM?
- Horizontal bar chart showing POTM awards with/without toss advantage

### ⚡ Super Over Records
- All 15 super over matches in IPL history
- Toss impact analysis in super over situations
- Visual cards with match details and outcomes

### 🌙 Dark / Light Mode
- Toggle between dark (default) and light theme
- Preference persisted in localStorage

### 🏷️ Official Team Logos
- Real IPL team logos from the official BCCI CDN
- Used across all tabs, dropdowns, cards, and charts

### 📤 Share Predictions
- Copy prediction results to clipboard with one click

---

## 📊 Data Source

All data is sourced from the included `ipl.csv` file containing **1,169 IPL matches** with the following fields:

| Column | Description |
|--------|-------------|
| `team1`, `team2` | Competing teams |
| `match_date` | Date of the match |
| `toss_winner` | Team that won the toss |
| `toss_decision` | `bat` or `field` |
| `winner` | Match winner |
| `player_of_match` | POTM award recipient |
| `venue`, `city` | Match location |
| `team1_players`, `team2_players` | Playing XI rosters |
| `season` | IPL season number (1–18) |
| `match_number` | Match number within the season |
| `match_type` | League, Qualifier, Eliminator, Final |
| `result`, `result_margin` | Win by runs/wickets and margin |
| `target_runs`, `target_overs` | Chasing targets |
| `super_over` | `Y` if match went to super over |

---

## 🚀 Getting Started

### Prerequisites
- A modern web browser (Chrome, Firefox, Edge, Safari)
- Python 3.x (only needed if you want to re-extract data from the CSV)

### Quick Start
1. **Clone the repository**
   ```bash
   git clone https://github.com/dasouvik122005/IPL-Toss-Predictor-Dashboard-ML-Data-Analytics-2008-2025-.git
   cd IPL-Toss-Predictor-Dashboard-ML-Data-Analytics-2008-2025-
   ```

2. **Open the dashboard**
   - Simply open `prediction.html` in your web browser
   - Or use a local server for full functionality:
     ```bash
     python -m http.server 8000
     ```
     Then visit `http://localhost:8000/prediction.html`

### Re-extracting Data (Optional)
If you update `ipl.csv` with new match data, run:
```bash
python extract_data.py > extracted_compact.json
```
This regenerates the POTM stats, super over records, season details, and accuracy data used by the dashboard.

---

## 🗂️ Project Structure

```
├── prediction.html          # Main dashboard (single-page app)
├── ipl.csv                  # Raw IPL match data (2008–2025)
├── extract_data.py          # Python script to preprocess CSV → JSON
├── extracted_compact.json   # Pre-processed data for dashboard features
├── extracted_data.json      # Full extracted data (human-readable)
└── README.md                # This file
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Charts** | [Chart.js 4.4](https://www.chartjs.org/) (CDN) |
| **Fonts** | [Bebas Neue](https://fonts.google.com/specimen/Bebas+Neue), [Rajdhani](https://fonts.google.com/specimen/Rajdhani), [IBM Plex Mono](https://fonts.google.com/specimen/IBM+Plex+Mono) |
| **Data Processing** | Python 3 (Pandas-free — uses only `csv` + `json` stdlib) |
| **Design** | Dark-mode-first, glassmorphism, micro-animations |

---

## 📈 Key Statistics

| Metric | Value |
|--------|-------|
| Total Matches Analyzed | **1,169** |
| Seasons Covered | **18** (2008–2025) |
| Teams Tracked | **10** active franchises |
| Venues Covered | **27+** stadiums |
| Field First Rate (Overall) | **67.5%** |
| Toss Winner = Match Winner | **51.6%** |
| Super Overs | **15** |
| POTM Records | **30** top performers |

---

## 🎨 Design Philosophy

- **Dark-mode-first** with optional light mode toggle
- **Glassmorphism** cards with subtle border glows
- **Animated counters** on page load for the stats bar
- **Micro-interactions** — hover effects, animated bars, coin flip animation
- **Premium typography** — Bebas Neue for headlines, Rajdhani for body, IBM Plex Mono for data
- **Grid background** overlay for depth
- **Fully responsive** — works on mobile, tablet, and desktop

---

## ⚠️ Disclaimer

> Toss is a **random event**. All predictions are based on historical patterns and statistical tendencies — not guaranteed outcomes. This dashboard is built for **analytical and entertainment purposes only**.

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to:
1. Fork the repo
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

<p align="center">
  Built with ❤️ using real IPL data · 2008–2025
</p>
