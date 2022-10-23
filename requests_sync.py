import requests, json

url = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_had.aspx"
url_inplay = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_inplay.aspx"
url_match = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_allodds.aspx&matchid={}"
url_match_inplay = "https://bet.hkjc.com/football/getJSON.aspx?jsontype=odds_inplay_all.aspx&matchid={}"
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/106.0.0.0 Safari/537.36"
headers = {'User-Agent': user_agent}

def scrape_inplay_matchIDs():
    session = requests.Session()
    res = session.get(url, headers=headers)
    cookies = dict(res.cookies)
    jockey_dict_main = json.loads(res.text)
    res_inplay = session.get(url_inplay, headers=headers)
    jockey_dict_main_inplay = json.loads(res_inplay.text)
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
    return matchIDs, matchStates, session, cookies

def scrape_single_match(matchID, matchState, session, cookies):
    if matchState == 'PreEvent':
        res = session.post(url_match.format(matchID), cookies=cookies)
    else:
        res = session.post(url_match_inplay.format(matchID), cookies=cookies)       
    match_json = json.loads(res.text)
    # Loop through the json to find the match dictionary that corresponds to the match we are scraping
    for idx, match in enumerate(match_json['matches']):
        if match['matchID'] == matchID:
            break
        if idx == len(match_json['matches'])-1:
            return None
    match_dict = match_json['matches'][idx]
    return match_dict