from requests_futures.sessions import FuturesSession
import requests, json
from concurrent.futures import as_completed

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

# The following functions scrape different pools from the downloaded JSON match_dict
def scrape_had(match_dict):
    # Match odds
    had_dict = dict()
    had_dict['home'] = match_dict['hadodds']['H'].split('@')[1]
    had_dict['draw'] = match_dict['hadodds']['D'].split('@')[1]
    had_dict['away'] = match_dict['hadodds']['A'].split('@')[1]
    return had_dict

def scrape_fha(match_dict):
    # Half time odds
    fha_dict = dict()
    fha_dict['home'] = match_dict['fhaodds']['H'].split('@')[1]
    fha_dict['draw'] = match_dict['fhaodds']['D'].split('@')[1]
    fha_dict['away'] = match_dict['fhaodds']['A'].split('@')[1]
    return fha_dict

def scrape_crs(match_dict, score_keys_dict):
    # Correct score
    crs_dict = dict()
    for key,value in score_keys_dict.items():
        try:
            crs_dict[value] = match_dict['crsodds'][key].split('@')[1]
        except:
            pass
    return crs_dict

def scrape_fcs(match_dict, score_keys_dict):
    # Half time correct score
    fcs_dict = dict()
    for key,value in score_keys_dict.items():
        try:
            fcs_dict[value] = match_dict['fcsodds'][key].split('@')[1]
        except:
            pass
    return fcs_dict

def scrape_hil(match_dict):
    # Higher/lower
    hil_dict = dict()
    hilo_lines = []
    hilo_odds_high = []
    hilo_odds_low = []
    for line in match_dict['hilodds']['LINELIST']:
        hilo_lines.append(line['LINE'])
        hilo_odds_high.append(line['H'].split('@')[1])
        hilo_odds_low.append(line['L'].split('@')[1])
    for i,key in enumerate(hilo_lines):
        hil_dict[key] = dict()
        hil_dict[key]['high'] = hilo_odds_high[i]
        hil_dict[key]['low'] = hilo_odds_low[i]
    return hil_dict

def scrape_fhl(match_dict):
    # Higher/lower (half time)
    fhl_dict = dict()
    hilo_lines = []
    hilo_odds_high = []
    hilo_odds_low = []
    for line in match_dict['fhlodds']['LINELIST']:
        hilo_lines.append(line['LINE'])
        hilo_odds_high.append(line['H'].split('@')[1])
        hilo_odds_low.append(line['L'].split('@')[1])
    for i,key in enumerate(hilo_lines):
        fhl_dict[key] = dict()
        fhl_dict[key]['high'] = hilo_odds_high[i]
        fhl_dict[key]['low'] = hilo_odds_low[i]
    return fhl_dict

def scrape_chl(match_dict):
    # Higher/lower corner
    chl_dict = dict()
    hilo_lines = []
    hilo_odds_high = []
    hilo_odds_low = []
    for line in match_dict['chlodds']['LINELIST']:
        hilo_lines.append(line['LINE'])
        hilo_odds_high.append(line['H'].split('@')[1])
        hilo_odds_low.append(line['L'].split('@')[1])
    for i,key in enumerate(hilo_lines):
        chl_dict[key] = dict()
        chl_dict[key]['high'] = hilo_odds_high[i]
        chl_dict[key]['low'] = hilo_odds_low[i]
    return chl_dict

def scrape_nts(match_dict):
    # Next team score
    nts_dict = dict()
    nts_dict['home'] = match_dict['ntsodds'][0]['H'].split('@')[1]
    nts_dict['noGoal'] = match_dict['ntsodds'][0]['N'].split('@')[1]
    nts_dict['away'] = match_dict['ntsodds'][0]['N'].split('@')[1]
    return nts_dict

def scrape_tql(match_dict):
    # To qualify
    tql_dict = dict()
    tql_dict['home'] = match_dict['tqlodds']['SELLIST'][0]['ODDS'].split('@')[1]
    tql_dict['away'] = match_dict['tqlodds']['SELLIST'][1]['ODDS'].split('@')[1]
    return tql_dict

def scrape_chp(match_dict):
    # Champion
    chp_dict = dict()
    chp_dict['home'] = match_dict['chpodds']['SELLIST'][0]['ODDS'].split('@')[1]
    chp_dict['away'] = match_dict['chpodds']['SELLIST'][1]['ODDS'].split('@')[1]
    return chp_dict

def scrape_fgs(match_dict):
    # First goal scorer
    fgs_dict = dict()
    for player_list in match_dict['fgsodds']['SELLIST']:
        player = player_list['CONTENTEN']
        odds = player_list['ODDS'].split('@')[1]
        fgs_dict[player] = odds
    return fgs_dict

def scrape_fts(match_dict):
    # First team score
    fts_dict = dict()
    fts_dict['home'] = match_dict['ftsodds']['H'].split('@')[1]
    fts_dict['noGoal'] = match_dict['ftsodds']['N'].split('@')[1]
    fts_dict['away'] = match_dict['ftsodds']['A'].split('@')[1]
    return fts_dict

def scrape_hdc_hha(match_dict, hdc=True, hha=True):
    # Handicap
    # Here hdcodds and hhaodds are combined
    hdc_hha_dict = dict()
    if hdc:
        HG = match_dict['hdcodds']['HG']
        AG = match_dict['hdcodds']['AG']
        HO = match_dict['hdcodds']['H'].split('@')[1]
        AO = match_dict['hdcodds']['A'].split('@')[1]
        hdc_hha_dict['home'+HG] = HO
        hdc_hha_dict['away'+AG] = AO
    if hha:
        HG = match_dict['hhaodds']['HG']
        AG = match_dict['hhaodds']['AG']
        HO = match_dict['hhaodds']['H'].split('@')[1]
        AO = match_dict['hhaodds']['A'].split('@')[1]
        DO = match_dict['hhaodds']['D'].split('@')[1]
        hdc_hha_dict['home'+HG] = HO
        hdc_hha_dict['draw'+HG+AG] = DO
        hdc_hha_dict['away'+AG] = AO   

    return hdc_hha_dict

def scrape_hft(match_dict):
    # Half/Full time
    hft_dict = dict()
    keys_dict = {'HH':'homeHome', 'HD':'homeDraw', 'HA':'homeAway', 'DH':'drawHome', 'DD':'drawDraw',
                'DA':'drawAway', 'AH':'awayHome', 'AD':'awayDraw','AA':'awayAway'}
    for key, value in keys_dict.items():
        hft_dict[value] = match_dict['hftodds'][key].split('@')[1]
    return hft_dict

def scrape_ooe(match_dict):
    # Odd or even
    ooe_dict = dict()
    ooe_dict['odd'] = match_dict['ooeodds']['O'].split('@')[1]
    ooe_dict['even'] = match_dict['ooeodds']['E'].split('@')[1]
    return ooe_dict

def scrape_ttg(match_dict):
    # Total goal
    ttg_dict = dict()
    keys = ['P0','P1','P2','P3','P4','P5','P6']
    for key in keys:
        ttg_dict[key[1]] = match_dict['ttgodds'][key].split('@')[1]
    ttg_dict['>7'] = match_dict['ttgodds']['M7'].split('@')[1]
    return ttg_dict

def generate_odds_dict(match_dict, matchID):
    # Check inplayPools
    definedPools = match_dict['definedPools']
    odds_dict = dict()
    odds_dict['league'] = match_dict['tournament']['tournamentNameEN']
    odds_dict['homeTeam'] = match_dict['homeTeam']['teamNameEN']
    odds_dict['awayTeam'] = match_dict['awayTeam']['teamNameEN']
    odds_dict['matchState'] = match_dict['matchState']
    odds_dict['matchTime'] = match_dict['matchTime']
    odds_dict['statuslastupdated'] = match_dict['statuslastupdated']
    odds_dict['matchID'] = match_dict['matchID']
    link_root = 'https://bet.hkjc.com/football/odds/odds_allodds.aspx?lang=CH&tmatchid={}'
    odds_dict['link'] = link_root.format(match_dict['matchID'])

    score_keys_dict = {
        'S0100':'1-0', 'S0200':'2-0', 'S0201':'2-1', 'S0300':'3-0', 'S0301':'3-1',
        'S0302':'3-2', 'S0400':'4-0', 'S0401':'4-1', 'S0402':'4-2', 'S0403':'4-3',
        'S0500':'5-0', 'S0501':'5-1', 'S0502':'5-2', 'S0503':'5-3', 'S0504':'5-4',
        'S0000':'0-0', 'S0101':'1-1', 'S0202':'2-2', 'S0303':'3-3', 'S0404':'4-4', 'S0505':'5-5',
        'S0001':'0-1', 'S0002':'0-2', 'S0102':'1-2', 'S0003':'0-3', 'S0103':'1-3',
        'S0203':'2-3', 'S0004':'0-4', 'S0104':'1-4', 'S0204':'2-4', 'S0304':'3-4',
        'S0005':'0-5', 'S0105':'1-5', 'S0205':'2-5', 'S0305':'3-5', 'S0405':'5-4',
        'SM1MH':'anyOtherHomeWin', 'SM1MD':'anyOtherDraw', 'SM1MA':'anyOtherAwayWin'
    }

    # Match odds
    if "HAD" in definedPools:
        try:
            odds_dict['matchOdds'] = scrape_had(match_dict)
        except:
            pass
    # Half time odds
    if "FHA" in definedPools:
        try:
            odds_dict['halfTime'] = scrape_fha(match_dict)
        except:
            pass
    # Half time/full time
    if "HFT" in definedPools:
        try:
            odds_dict['halfFullTime'] = scrape_hft(match_dict)
        except:
            pass
    # Correct score
    if "CRS" in definedPools:
        try:
            odds_dict['correctScore'] = scrape_crs(match_dict, score_keys_dict)
        except:
            pass
    # Half time correct score
    if "FCS" in definedPools:
        try:
            odds_dict['halfTimeScore'] = scrape_fcs(match_dict, score_keys_dict)
        except:
            pass
    # Handicap
    if "HDC" in definedPools or "HHA" in definedPools:
        hdc = "HDC" in definedPools
        hha = "HHA" in definedPools
        try:
            odds_dict['handicap'] = scrape_hdc_hha(match_dict, hdc=hdc, hha=hha)
        except:
            pass
    # Higher/lower
    if "HIL" in definedPools:
        try:
            odds_dict['higherLower'] = scrape_hil(match_dict)
        except:
            pass
    # Higher/lower (half time)
    if "FHL" in definedPools:
        try:
            odds_dict['higherLowerHalfTime'] = scrape_fhl(match_dict)
        except:
            pass
    # Higher/lower corner
    if "CHL" in definedPools:
        try:
            odds_dict['higherLowerCorners'] = scrape_chl(match_dict)
        except:
            pass
    # Odd/even
    if "OOE" in definedPools:
        try:
            odds_dict['oddOrEven'] = scrape_ooe(match_dict)
        except:
            pass
    # Total goals
    if "TTG" in definedPools:
        try:
            odds_dict['totalGoals'] = scrape_ttg(match_dict)
        except:
            pass
    # First team to score
    if "FTS" in definedPools:
        try:
            odds_dict['firstTeamToScore'] = scrape_fts(match_dict)
        except:
            pass
    # Next team to score
    if "NTS" in definedPools:
        try:
            odds_dict['nextTeamToScore'] = scrape_nts(match_dict)
        except:
            pass
    # First goalscorere
    if "FGS" in definedPools:
        try:
            odds_dict['firstGoalScorer'] = scrape_fgs(match_dict)
        except:
            pass
    # Champion
    if "CHP" in definedPools:
        try:
            odds_dict['champion'] = scrape_chp(match_dict)
        except:
            pass
    # To qualify
    if "TQL" in definedPools:
        try:
            odds_dict['toQualify'] = scrape_tql(match_dict)
        except:
            pass

    return odds_dict