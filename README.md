# Hong Kong Jockey Club Football Odds Scraper

This Python project aims at scraping the odds of all currently available football games by the Hong Kong Jockey Club (HKJC) by sending requests to the JSON API of the official site (Fortunately we do not need something like Selenium which is typically slower and occupies more memories, as for the case of most overseas bookmakers and betting exchanges). It takes approximate one minute to scrape all games (approximately 100-200 games are open for betting at one moment) and output a single, easily readible JSON file with unnecessary information removed. When combined with odds scrapers of other bookmakers, we may be able to find arbitrage opportunities if the HKJC gives a wrong odd, even at a very short time. Although I assume it is unlikely, since HKJC typically gives very bad odds due to its monopoly in Hong Kong. Still it would be interesting to know whether such opportunities exist. Even though the odds of HKJC are notoriously bad, an important advantage of gambling in HKJC is that you rarely get refused to payout when you win or for stupid reasons like not betting integer. 

Betting exchanges like Betfair provides some best odds in the sports betting market, therefore the next step will be to scrape Betfair and compare the odds to see whether there are any chances of profitability. Even if not, it would be an interesting project to improve web scraping skills. 

**Warning: DO NOT ATTEMPT arbitraging with overseas bookmakers if you are in Hong Kong since it is a violation against Hong Kong's Gambling Ordinance.**

To run this code, simply run
```
python scrape_jockey.py
```
and a JSON file will be automatically generated after about one minute. One example of the generated JSON file on 22/10/2022 is in the repository. Those who are interested in visualizing the structure of the generated JSON file can copy and paste the content of the JSON file to the following site:

http://jsonviewer.stack.hu/

Still, there are possibilities to improve the code:
* Scrape free proxies for sending requests to the API to reduce the risk to be noticed by the HKJC and have your IP address blocked. Before this is implemented, it is recommended to use a VPN when running the code.
* Use asynchronous instead of synchronous programming with the help of the `asyncio` library for sending a large amount of API requests. It typically significantly reduces the running time when the code involves sending a large amount of requests to an API. 

Note that the odds of special events (such as "[player] scores at least two goals and both teams score in the game") are NOT scraped because they usually do not provide any arbitrage opportunities. Still it would be easy to add extra functions in `util.py` for this, but I didn't add them because I personally don't need them and have no interests in them. 

The code works on 22/10/2022. It is not guaranteed that it will work in the future since HKJC hates scraping, just like most of the bookmakers in the world, and they are known for often changing their website layout and probably the JSON API for that. 

## Scraped markets
Not all markets are scraped for now. Only the following markets are scraped when they are available (in the brakets are the official names of the markets in the HKJC official website - some keys are named different because some are referenced from how the markets are called in overseas bookmakers/betting exchanges like Betfair):
* matchOdds (主客和/HAD)
* halfTime (半場主客和/First Half HAD)
* halfFullTime (半全場/Half Full)
* correctScore (波膽/Correct Score)
* halfTimeScore (半場波膽/First Half Correct Score)
* handicap (讓球/Handicap)
* higherLower (入球大細/HiLo)
* higherLowerHalfTime (半場入球大細/First Half HiLo)
* higherLowerCorners (開出角球大細/Corner Taken HiLo)
* oddOrEven (入球單雙/Odd Even)
* totalGoals (總入球/Total Goals)
* firstTeamToScore (第一隊入球/First Team to Score)
* nextTeamToScore (下一隊入球/Next Team to Score)
* firstGoalScorer (首名入球/First Scorer)
* champion (冠軍/Champion)
* toQualify (晉級隊伍/To Qualify)

Note that both handicap and handicap HAD are included in the same key "handicap". 

