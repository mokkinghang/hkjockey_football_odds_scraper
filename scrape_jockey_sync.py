import requests, json, time
from requests_sync import *
from utils import *

if __name__ == '__main__':
    start = time.time()
    odds_dict_list = []
    matchIDs, matchStates, session, cookies = scrape_inplay_matchIDs()
    for i, matchID in enumerate(matchIDs):
        matchState = matchStates[i]
        match_dict = scrape_single_match(matchID, matchState, session, cookies)
        odds_dict = generate_odds_dict(match_dict, matchID, matchState)
        odds_dict_list.append(odds_dict)
        print("{}: {} vs {}".format(odds_dict['league'], odds_dict['homeTeam'], odds_dict['awayTeam']))
    odds_dict_list = sorted(odds_dict_list, key=lambda d: (d['matchTime'], d['league']))
    with open('odds.json', 'w', encoding='utf-8') as f:
        json.dump(odds_dict_list, f)
    end = time.time()
    print("Total execution time: {} seconds".format(end-start))
