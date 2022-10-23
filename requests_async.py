import json
from requests_futures.sessions import FuturesSession
from concurrent.futures import as_completed
from utils import *

url = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_had.aspx"
url_match = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_allodds.aspx&matchid={}"
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/106.0.0.0 Safari/537.36"
headers = {'User-Agent': user_agent}

def scrape_inplay_matchIDs(max_workers=5):
    session = FuturesSession(max_workers=max_workers)
    res = session.get(url, headers=headers)
    jockey_dict_main = json.loads(res.result().content)
    matchIDs = []
    for match in jockey_dict_main['matches']:
        matchID = match['matchID']
        matchIDs.append(matchID)
    return matchIDs, session

def scrape_matches(matchIDs, session):
    odds_list = []
    futures = []
    for matchID in matchIDs:
        future = session.post(url_match.format(matchID))
        future.matchID = matchID
        futures.append(future)
    for future in as_completed(futures):
        matchID = future.matchID
        match_json = json.loads(future.result().content)
        for idx, match in enumerate(match_json['matches']):
            if match['matchID'] == matchID:
                break
            if idx == len(match_json['matches'])-1:
                return None
        match_dict = match_json['matches'][idx]
        odds_dict = generate_odds_dict(match_dict, matchID)
        odds_list.append(odds_dict)
        print("{}: {} vs {}".format(odds_dict['league'], odds_dict['homeTeam'], odds_dict['awayTeam']))
    return sorted(odds_list, key=lambda d: d['matchTime']) 