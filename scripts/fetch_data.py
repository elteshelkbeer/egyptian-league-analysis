#!/usr/bin/env python3
"""Download the raw data this project uses into data/.

The CSVs themselves are not stored in this repository, because two of the
sources do not allow redistribution (see README -> Data). Run this once:

    python scripts/fetch_data.py

What it does:

1. English Premier League results - downloaded straight from
   football-data.co.uk (10 season files, 2015-16 to 2024-25) and combined into
   data/epl_results.csv. This step needs only an internet connection.
2. Egyptian Premier League (3 tables) and the English goal-level file - these
   live on Kaggle, which needs a free Kaggle account, so they cannot be
   downloaded anonymously. If the Kaggle CLI is installed and logged in
   (`pip install kaggle`, then put kaggle.json in ~/.kaggle/), this script
   fetches them; otherwise it prints the two pages to download and exactly
   where to put the files.

The Saudi Pro League files (data/spl_results.csv, data/spl_attendance.csv) ARE
in the repo: they were parsed from Wikipedia season pages, which are CC BY-SA
4.0 and allow redistribution with attribution.
"""

import csv
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, os.pardir, 'data')

EPL_SEASONS = [
    ('2015-16', '1516'), ('2016-17', '1617'), ('2017-18', '1718'),
    ('2018-19', '1819'), ('2019-20', '1920'), ('2020-21', '2021'),
    ('2021-22', '2122'), ('2022-23', '2223'), ('2023-24', '2324'),
    ('2024-25', '2425'),
]
EPL_URL = 'https://www.football-data.co.uk/mmz4281/{code}/E0.csv'


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode('utf-8-sig', errors='replace')


def normalise_date(raw):
    """football-data uses dd/mm/yy for older seasons and dd/mm/yyyy for newer.
    Write everything as dd/mm/yyyy, the format the notebook expects."""
    raw = raw.strip()
    parts = raw.split('/')
    if len(parts) == 3 and len(parts[2]) == 2:
        y = int(parts[2])
        parts[2] = str(2000 + y if y < 70 else 1900 + y)
    return '/'.join(parts)


def fetch_epl():
    rows = []
    for season, code in EPL_SEASONS:
        url = EPL_URL.format(code=code)
        print('  downloading', season, url)
        text = get(url)
        reader = csv.DictReader(io.StringIO(text))
        n = 0
        for r in reader:
            if not r.get('HomeTeam') or not r.get('FTHG'):
                continue
            hg, ag = int(r['FTHG']), int(r['FTAG'])
            rows.append([season, normalise_date(r['Date']), r['HomeTeam'],
                         r['AwayTeam'], hg, ag, r['FTR'], hg + ag])
            n += 1
        print('    %d matches' % n)
    out = os.path.join(DATA, 'epl_results.csv')
    with open(out, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['Season', 'Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR', 'TG'])
        w.writerows(rows)
    print('  wrote %s (%d matches)' % (out, len(rows)))


KAGGLE_SOURCES = [
    ('ahmedaelgohary/10-seasons-egyptian-league',
     'Egyptian Premier League, 10 seasons (3 tables)',
     {'result_combined.csv': 'result_combined.csv',
      'goals_combined.csv': 'goals_combined.csv',
      'refandstadium_combined.csv': 'refandstadium_combined.csv'}),
    ('nico2890/football-10-years-of-epl-with-goal-timing',
     'English Premier League goal-level data (used for the penalty comparison)',
     {'epl_goals_2015_2023.csv': 'epl_goals_2015_2023.csv'}),
]


def try_kaggle():
    try:
        from kaggle.api.kaggle_api_extended import KaggleApi  # noqa
    except Exception:
        return False
    import zipfile
    import tempfile
    api = KaggleApi()
    try:
        api.authenticate()
    except Exception:
        return False
    for slug, label, wanted in KAGGLE_SOURCES:
        print('  downloading', slug)
        tmp = tempfile.mkdtemp()
        api.dataset_download_files(slug, path=tmp, unzip=True)
        for name in os.listdir(tmp):
            if name in wanted:
                os.replace(os.path.join(tmp, name), os.path.join(DATA, wanted[name]))
                print('    %s -> data/%s' % (name, wanted[name]))
    return True


def main():
    os.makedirs(DATA, exist_ok=True)

    print('1/2  English Premier League results (football-data.co.uk)')
    try:
        fetch_epl()
    except Exception as e:
        print('  FAILED: %s' % e)
        print('  You can also download the 10 E0.csv files by hand from '
              'https://www.football-data.co.uk/englandm.php and combine them.')

    print('2/2  Kaggle files (Egyptian league + EPL goals)')
    if not try_kaggle():
        print('  Kaggle needs a free account, so this part is manual:')
        for slug, label, wanted in KAGGLE_SOURCES:
            print('')
            print('  - %s' % label)
            print('    page: https://www.kaggle.com/datasets/%s' % slug)
            print('    put these files in data/: %s' % ', '.join(sorted(wanted)))

    missing = [f for f in ('result_combined.csv', 'goals_combined.csv',
                           'refandstadium_combined.csv', 'epl_results.csv',
                           'epl_goals_2015_2023.csv')
               if not os.path.exists(os.path.join(DATA, f))]
    if missing:
        print('\nStill missing: %s' % ', '.join(missing))
        return 1
    print('\nAll data files present. Open egyptian_premier_league_analysis.ipynb.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
