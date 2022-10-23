import json
from utils_async import *
import time

if __name__ == '__main__':
    start = time.time()
    matchIDs, session = scrape_inplay_matchIDs(max_workers=5)
    odds_list = scrape_matches(matchIDs, session)
    with open('odds.json', 'w', encoding='utf-8') as f:
        json.dump(odds_list, f)
    end = time.time()
    print("Total execution time: {} seconds".format(end-start))