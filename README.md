# Hong Kong Jockey Club Football Odds Scraper

This Python project aims at scraping the odds of all currently available football games by the Hong Kong Jockey Club (HKJC) by sending requests to the JSON API of the official site (Fortunately we do not need something like Selenium which is typically slower and occupies more memory, as for the case of some overseas bookmakers and betting exchanges). It takes approximately one minute to scrape all games (approximately 100-200 games are open for betting at one moment) and output a single, easily readable JSON file with unnecessary information removed. When combined with odds scrapers of other bookmakers, we may be able to find arbitrage opportunities if the HKJC gives a wrong odd, even for a very short time. Although I assume it is unlikely, since HKJC typically gives relatively poor odds. Still it would be interesting to know whether such opportunities exist.

Betting exchanges like Betfair provide some of the best odds in the sports betting market, therefore the next step will be to collect odds from Betfair and compare the odds to see whether there are any chances of profitability. Even if not, it would be an interesting project to improve web scraping skills.

**Please be aware of the local gambling regulations and the data providers' terms of service before using the code or collecting data from overseas bookmakers.**

## Code execution

For the first time running this code, install the required packages by
```
pip install -r requirements.txt
```

There are two choices for running this code, the synchronous version and the asynchronous version. To run the synchronous version:
```
python scrape_jockey_sync.py
```

And the asynchronous version:
```
python scrape_jockey_async.py
```

The synchronous version takes a longer time (approximately 40 to 60 seconds) and the asynchronous version takes shorter time (approximately 10 to 30 seconds). However, the downside of the asynchronous version is that the connection may fail due to high frequency of requests. The code does not handle this and will give error messages. You can adjust the number of workers by changing the variable `MAX_WORKERS` in `scrape_jockey_async.py`. The synchronous version sends requests at a lower frequency and it normally doesn't lead to failure of connection.

After the execution of the code, a JSON file will be automatically generated. One example of the generated JSON file on 23/10/2022 is in the repository. Those who are interested in visualizing the structure of the generated JSON object can copy and paste the content of the JSON file to the following site:

http://jsonviewer.stack.hu/

Still, there are possibilities to improve the code. For instance, proper error handling and request rate limiting can be implemented to make the asynchronous version more reliable. The access restrictions of the API should also be taken into account.

A bug needing to fix: The odds of some closed markets are still shown for live games. For instance, when the game is already at 3-0, the old odd of correct score bet of 1-0 is still shown in the JSON object.

The code works on 23/10/2022. It is not guaranteed that it will work in the future since HKJC may change its website layout and probably the JSON API as well.

This is an old personal project originally developed in October 2022 and is no longer actively maintained.

## Scraped markets

The list of football betting markets available in HKJC and their descriptions:

https://is.hkjc.com/football/info/en/betting/bettypes.asp

Not all markets are scraped for now. Only the following markets are scraped when they are available (in the brackets are the official names of the markets in the HKJC official website - some keys are named different because some are referenced from how the markets are called in overseas bookmakers/betting exchanges like Betfair):

- matchOdds (主客和/HAD)
- halfTime (半場主客和/First Half HAD)
- halfFullTime (半全場/Half Full)
- correctScore (波膽/Correct Score)
- halfTimeScore (半場波膽/First Half Correct Score)
- handicap (讓球/Handicap)
- overUnderGoals (入球大細/HiLo)
- overUnderGoalsHalfTime (半場入球大細/First Half HiLo)
- overUnderCorners (開出角球大細/Corner Taken HiLo)
- oddOrEven (入球單雙/Odd Even)
- totalGoals (總入球/Total Goals)
- firstTeamToScore (第一隊入球/First Team to Score)
- nextTeamToScore (下一隊入球/Next Team to Score)
- firstGoalScorer (首名入球/First Scorer)
- champion (冠軍/Champion)
- toQualify (晉級隊伍/To Qualify)

Note that both handicap and handicap HAD are included in the same key "handicap".

The odds of special events (such as "[player] scores at least two goals and both teams score in the game") are NOT scraped because they are less relevant to the intended cross-bookmaker comparison. Still it would be easy to add extra functions in utils for this, but I didn't add them because I personally don't need them and have no interests in them.
