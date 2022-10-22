import requests, json
from utils import *
import time

if __name__ == '__main__':
    odds_dict_list = []
    start = time.time()
    matchIDs, session, cookies = scrape_inplay_matchIDs()
    for matchID in matchIDs:
        match_dict = scrape_single_match(matchID, session, cookies)
        odds_dict = generate_odds_dict(match_dict, matchID)
        odds_dict_list.append(odds_dict)
        print("{}: {} vs {}".format(odds_dict['league'], odds_dict['homeTeam'], odds_dict['awayTeam']))
    with open('odds.json', 'w', encoding='utf-8') as f:
        json.dump(odds_dict_list, f)
    end = time.time()
    print(end-start)