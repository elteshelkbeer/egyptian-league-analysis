# Egyptian Premier League vs the World: 10 seasons of data

**What this is:** 10 seasons of Egyptian Premier League results, rebuilt in pandas to ask
whether the league really is as flat and low-scoring as it feels, then compared with the
English Premier League and the Saudi Pro League over the same decade.

**The data:** 2,907 Egyptian matches (2015-16 to 2024-25, the last season partial), 3,800
English matches and 2,358 Saudi matches. Goal-level data (scorers, penalties) covers Egypt
and England.

## Three questions, three answers

### 1. Does Egypt score less than England? Every single season

2.29 goals per match in Egypt against 2.83 in England. The gap stays flat across the decade
while England climbs to a record 3.28 in 2023-24. Egypt also draws more often (32.7% vs
23.3%) and produces twice as many 0-0s (12.3% vs 6.2%).

![Goals per match, season by season](docs/img/goals-per-match.png)

### 2. Does playing at home help in Egypt? Only where a club has a real home

League-wide the home advantage is thin: 36.5% home wins against 30.8% away (England: 44.5%
against 32.2%). Club by club it splits cleanly. El Masry played "home" matches in 8
different stadiums, none of them in Port Said, and won less often at home than away. Clubs
with one real ground show the normal pattern: Aswan +14.8, El Gouna +13.1, Pharco +13.0
(home win% minus away win%).

![Home advantage by club](docs/img/home-advantage-by-club.png)

### 3. Why is the league flat? Too many clubs without fans (a hypothesis, not a proven cause)

65% of the 37 Egyptian clubs in the data are company or institutional clubs with no fanbase
and no home stadium, and 80% of all matches involve at least one of them. Saudi Arabia, same
region and same football culture but with fans in the clubs' own stadiums, lands next to
England on all four headline metrics (2.90 goals, 43.5% home wins, 23.5% draws, 6.0% 0-0s).
Egypt is the outlier.

![Egypt, Saudi Arabia and England on four metrics](docs/img/three-leagues.png)

The two giants sit above the league: Al Ahly won 7 of the 9 completed titles and 72.4% of
their matches. The cause is not in this data. Money, management and broadcasting are untested
here, and the notebook says what it can and cannot prove.

## How to run

```bash
pip install pandas matplotlib seaborn jupyter
python scripts/fetch_data.py
jupyter notebook egyptian_premier_league_analysis.ipynb
```

The raw data is not stored in this repo (see [Data](#data)). The fetch script downloads the
English results and prints the two Kaggle pages you need for the Egyptian league and the
English goal-level file. Then run the notebook top to bottom.

## What I would do next

- **Test the fan hypothesis directly.** Egypt publishes no attendance, only crowd caps, so
  the fan variable is measured structurally (fan-less clubs) rather than as numbers in the
  stands. Match-level attendance, even partial, would turn the hypothesis into a test.
- **Add event data if it appears.** Shots, xG and possession would measure tempo and
  intensity directly. I dropped that question because the data is not public for Egypt.
- **Turn the 23 charts into a dashboard.** The notebook is the deep dive; a Power BI or
  Streamlit page would be the version someone opens for two minutes.

## Data

Not redistributed: the Egyptian league dataset and the English match data are downloaded by
`scripts/fetch_data.py` from their own sources. Included: the Saudi files, parsed from
Wikipedia season pages (CC BY-SA 4.0).

| Data | Source | In this repo? |
|---|---|---|
| Egyptian league, 10 seasons (2,907 matches, 6,635 goals) | [Kaggle: 10 Seasons Egyptian League](https://www.kaggle.com/datasets/ahmedaelgohary/10-seasons-egyptian-league) | no, download it |
| English results (3,800 matches) | [football-data.co.uk](https://www.football-data.co.uk/data.php) | no, the script downloads it |
| English goal-level data (penalties comparison) | [Kaggle: 10 years of EPL with goal timing](https://www.kaggle.com/datasets/nico2890/football-10-years-of-epl-with-goal-timing) | no, download it |
| Saudi results and attendance (2,358 matches) | Wikipedia season pages, CC BY-SA 4.0 | yes |

Every finding, the cleaning caveats and the source checks are in **[ANALYSIS.md](ANALYSIS.md)**.
