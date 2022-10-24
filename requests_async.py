import json
from requests_futures.sessions import FuturesSession
from concurrent.futures import as_completed
from utils import *

url = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_had.aspx"
url_inplay = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_inplay.aspx"
url_match = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_allodds.aspx&matchid={}"
url_match_inplay = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_inplay_all.aspx&matchid={}"
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/106.0.0.0 Safari/537.36"
headers = {'User-Agent': user_agent}

def scrape_inplay_matchIDs(max_workers=5):
    session = FuturesSession(max_workers=max_workers)
    res = session.get(url, headers=headers)
    jockey_dict_main = json.loads(res.result().content)
    res_inplay = session.get(url_inplay, headers=headers)
    jockey_dict_main_inplay = json.loads(res_inplay.result().content)
    matchIDs = []
    matchStates = []
    for match in jockey_dict_main['matches']:
        matchID = match['matchID']
        matchState = match['matchState']
        matchIDs.append(matchID)
        matchStates.append(matchState)
    for match in jockey_dict_main_inplay['matches']:
        matchID = match['matchID']
        matchState = match['matchState']
        if not matchID in matchIDs:
            matchIDs.append(matchID)
            matchStates.append(matchState)
    return matchIDs, matchStates, session

def scrape_matches(matchIDs, matchStates, session):
    odds_list = []
    futures = []
    for i, matchID in enumerate(matchIDs):
        if matchStates[i].strip() == 'PreEvent':
            future = session.post(url_match.format(matchID))
        else:
            future = session.post(url_match_inplay.format(matchID))
        future.matchID = matchID
        future.matchState = matchStates[i]
        futures.append(future)
    for future in as_completed(futures):
        matchID = future.matchID
        matchState = future.matchState
        match_json = json.loads(future.result().content)
        for idx, match in enumerate(match_json['matches']):
            if match['matchID'] == matchID:
                break
            if idx == len(match_json['matches'])-1:
                return None
        match_dict = match_json['matches'][idx]
        odds_dict = generate_odds_dict(match_dict, matchID, matchState)
        odds_list.append(odds_dict)
        print("{}: {} vs {}".format(odds_dict['league'], odds_dict['homeTeam'], odds_dict['awayTeam']))
    return sorted(odds_list, key=lambda d: (d['matchTime'], d['league'])) 