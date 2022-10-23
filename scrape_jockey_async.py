import json
from requests_async import *
from utils import *
import time

MAX_WORKERS = 5    # Adjust this variable to control the frequency of sending requests

if __name__ == '__main__':
    start = time.time()
    matchIDs, matchStates, session = scrape_inplay_matchIDs(max_workers=MAX_WORKERS)
    odds_list = scrape_matches(matchIDs, matchStates, session)
    with open('odds.json', 'w', encoding='utf-8') as f:
        json.dump(odds_list, f)
    end = time.time()
    print("Total execution time: {} seconds".format(end-start))