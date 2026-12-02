#!/usr/bin/python3
import datetime
import json
import os
import sys

import lxml.etree
import requests

try:
    import logman
except ModuleNotFoundError:
    sys.path.append('.')
    sys.path.append('..')
    import logman
try:
    from scripts import globs
    from scripts import utils
    from scripts import webdrivers
except ModuleNotFoundError:
    import globs
    import utils
    import webdrivers


def get_individual_atlantsolia_prices():
    relation = globs.ATLANTSOLIA_LOCATION_RELATION
    url = 'https://www.atlantsolia.is/stodvaverd/'
    res = requests.get(url, headers=utils.headers())
    res.raise_for_status()
    html_text = res.content
    html = lxml.etree.fromstring(html_text, lxml.etree.HTMLParser())
    price_table = html.find('.//table[@class="table"]')
    price_rows = price_table.findall('.//tbody/tr')
    prices = {}
    for price_row in price_rows:
        station_name = price_row[0][0].text.strip()
        key = relation[station_name]
        bensin95 = float(price_row[1][0].text.strip().replace(',', '.'))
        diesel = float(price_row[2][0].text.strip().replace(',', '.'))
        bensin95_discount = round((bensin95 - globs.ATLANTSOLIA_MINIMUM_DISCOUNT), 1)
        diesel_discount = round((diesel - globs.ATLANTSOLIA_MINIMUM_DISCOUNT), 1)
        if key in globs.ATLANTSOLIA_DISCOUNTLESS_STATIONS:
            bensin95_discount = None
            diesel_discount = None
        prices[key] = {
            'bensin95': bensin95,
            'diesel': diesel,
            'bensin95_discount': bensin95_discount,
            'diesel_discount': diesel_discount
        }
    return prices


def get_global_costco_prices():
    # Costco does not intend to show petrol price on their webpage according to
    # email reply I've received from them, so we have no choice but to hardcode
    # their prices if we wish to include their prices in Gasvaktin.
    # Instead of hardcoding prices in the repo itself like with Dælan last
    # summer I've created a personal Google Docs Spreadsheet to hold their
    # current petrol prices, Simplifies updating prices if away from
    # workstation.
    headers = {
        'Accept': (
            'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,'
            '*/*;q=0.8'
        ),
        'Accept-Encoding': 'gzip, deflate, sdch, br',
        'Accept-Language': 'en-US,en;q=0.8,is;q=0.6,da;q=0.4',
        'Cache-Control': 'no-cache',
        'Pragma': 'no-cache',
        'User-Agent': utils.random_ua()
    }
    google_doc_url = 'https://docs.google.com/spreadsheets/d/{id}/edit'
    doc_id = '18xuZbhfInW_6Loua3_4LE7KxbGPsh-_3IFfLpf3uwYE'
    res = requests.get(google_doc_url.format(id=doc_id), headers=headers)
    res.raise_for_status()
    # <somewhat-naive-html-parsing>
    root = lxml.etree.fromstring(res.content, lxml.etree.HTMLParser())
    bensin = float(root.xpath('.//td[text()="Bensin"]')[0].getnext().text)
    diesel = float(root.xpath('.//td[text()="Diesel"]')[0].getnext().text)
    # </somewhat-naive-html-parsing>
    return {
        'bensin95': bensin,
        'diesel': diesel,
        'bensin95_discount': None,  # Costco has no discount program
        'diesel_discount': None
    }


def get_individual_n1_prices():
    url = 'https://backend.n1.is/api/fuelling/stations/public/'
    res = requests.get(url, headers=utils.headers(mask_off=True))
    res.raise_for_status()
    data = res.json()
    prices = {}
    for entry in data:
        n1_station_id = str(entry['stationId'])
        name = entry['stationName'].strip()
        if n1_station_id in ('4846', '246', ):
            # 4846, N1 Hvammstangi Eldsneytisdæla, diesel pump only, skip for now
            # 246, N1 Klettagörðum, diesel pump only, skip for now
            continue
        key = globs.N1_LOCATION_RELATION[n1_station_id]
        bensin = None
        diesel = None
        for price in entry['prices']:
            if price['productId'] == '12':  # Bensín ET
                bensin = price['selfService']
            elif price['productId'] == '35':  # Dísel
                diesel = price['selfService']
        if bensin is None:
            raise Exception('no bensin price for N1 station "%s" (%s)' % (name, n1_station_id, ))
        if diesel is None:
            raise Exception('no diesel price for N1 station "%s" (%s)' % (name, n1_station_id, ))
        if 'isLowCost' in entry and entry['isLowCost'] is True:
            bensin_discount = None
            diesel_discount = None
        else:
            bensin_discount = round((bensin - globs.N1_MINIMUM_DISCOUNT), 1)
            diesel_discount = round((diesel - globs.N1_MINIMUM_DISCOUNT), 1)
        prices[key] = {
            'bensin95': bensin,
            'diesel': diesel,
            'bensin95_discount': bensin_discount,
            'diesel_discount': diesel_discount
        }
    return prices


def get_individual_olis_prices():
    url = 'https://ob.olis.is/_od_api/price/'
    res = requests.get(url, headers=utils.headers())
    res.raise_for_status()
    data = res.json()
    parsed = {'stations': {}}
    for entry in data['data']:
        if entry['name'] == 'PIERPUMP':
            continue
        if entry['OB'] == 1:
            continue
        station_key = globs.OLIS_LOCATION_RELATION[entry['name']]
        if station_key not in parsed['stations']:
            parsed['stations'][station_key] = {}
        if entry['type'] == 'SjalfsafgreidslaBensin95':
            parsed['stations'][station_key]['bensin95'] = entry['price']
        elif entry['type'] == 'SjalfsafgreidslaDisel':
            parsed['stations'][station_key]['diesel'] = entry['price']
        elif entry['type'] == 'SjalfsafgreidslaLitudDiesel':
            continue
        else:
            raise Exception('Unexpected type "%s"' % (entry['type'], ))
    prices = {}
    olis_stations = utils.load_json(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), '../stations/olis.json')
    )
    for key in olis_stations:
        bensin95 = parsed['stations'][key]['bensin95']
        diesel = parsed['stations'][key]['diesel']
        bensin95_discount = round((bensin95 - globs.OLIS_MINIMUM_DISCOUNT), 1)
        diesel_discount = round((diesel - globs.OLIS_MINIMUM_DISCOUNT), 1)
        prices[key] = {
            'bensin95': bensin95,
            'diesel': diesel,
            'bensin95_discount': bensin95_discount,
            'diesel_discount': diesel_discount
        }
    return prices


def get_individual_ob_prices():
    url = 'https://ob.olis.is/_od_api/price/'
    res = requests.get(url, headers=utils.headers())
    res.raise_for_status()
    data = res.json()
    parsed = {'stations': {}}
    for entry in data['data']:
        if entry['name'] == 'PIERPUMP':
            continue
        if entry['name'] == '':
            continue
        if entry['OB'] != 1:
            continue
        if entry['name'] in ['Ketilás']:
            continue  # those stations seem to only sell diesel fuel, skip for now
        station_key = globs.OB_LOCATION_RELATION[entry['name']]
        if station_key not in parsed['stations']:
            parsed['stations'][station_key] = {}
        if entry['type'] == 'SjalfsafgreidslaBensin95':
            parsed['stations'][station_key]['bensin95'] = entry['price']
        elif entry['type'] == 'SjalfsafgreidslaDisel':
            parsed['stations'][station_key]['diesel'] = entry['price']
        elif entry['type'] == 'SjalfsafgreidslaLitudDiesel':
            continue
        else:
            raise Exception('Unexpected type "%s"' % (entry['type'], ))
    prices = {}
    ob_stations = utils.load_json(
        os.path.join(os.path.dirname(os.path.realpath(__file__)), '../stations/ob.json')
    )
    for key in ob_stations:
        bensin95 = parsed['stations'][key]['bensin95']
        diesel = parsed['stations'][key]['diesel']
        if key not in globs.OB_DISCOUNTLESS_STATIONS:
            bensin95_discount = round((bensin95 - globs.OB_MINIMUM_DISCOUNT), 1)
            diesel_discount = round((diesel - globs.OB_MINIMUM_DISCOUNT), 1)
        else:
            bensin95_discount = None
            diesel_discount = None
        prices[key] = {
            'bensin95': bensin95,
            'diesel': diesel,
            'bensin95_discount': bensin95_discount,
            'diesel_discount': diesel_discount
        }
    return prices


def get_individual_orkan_prices():
    # Note, page containing price data is: https://www.orkan.is/orkustodvar/
    # see webdrivers.py for further info
    res_data = webdrivers.run_orkan_browser_instance()
    def read_current_orkan_prices():
        current_price_data_file = os.path.abspath(os.path.join(
            os.path.dirname(os.path.realpath(__file__)), '../vaktin/gas.min.json'
        ))
        prices = {}
        current_price_data = utils.load_json(current_price_data_file)
        for station in current_price_data['stations']:
            if not station['key'].startswith('or_'):
                continue
            prices[station['key']] = {
                'bensin95': station['bensin95'],
                'diesel': station['diesel'],
                'bensin95_discount': station['bensin95_discount'],
                'diesel_discount': station['diesel_discount']
            }
        return prices
    if res_data['error'] is not None:
        logman.warning('Selenium Webdriver Orkan failure, using current price data as fallback.')
        logman.warning(res_data['error'])
        return read_current_orkan_prices()
    html = lxml.etree.fromstring(res_data['html'], lxml.etree.HTMLParser())
    prices_cards = html.findall('.//div[@class="prices__card"]/div[@class="prices__card-content"]')
    prices = {}
    for card in prices_cards:
        card_values = card.findall('.//div[@class="prices__price-value"]')
        station_name = card_values[0].text.strip()
        if station_name == 'Orkustöð':
            continue  # skip header row
        if station_name == 'Landeyjar':
            continue  # seems to be charging station only, skipping for now
        if 'rafhleðsla' in station_name:
            # "Selfoss rafhleðsla"
            continue  # skip electric charging stations
        bensin95 = float(card_values[1].text.strip().replace(',', '.'))
        diesel = float(card_values[2].text.strip().replace(',', '.'))
        key = globs.ORKAN_LOCATION_RELATION[station_name]
        if key not in globs.ORKAN_DISCOUNTLESS_STATIONS:
            bensin95_discount = round(bensin95 - globs.ORKAN_MINIMUM_DISCOUNT, 1)
            diesel_discount = round(diesel - globs.ORKAN_MINIMUM_DISCOUNT, 1)
        else:
            bensin95_discount = None
            diesel_discount = None
        prices[key] = {
            'bensin95': bensin95,
            'diesel': diesel,
            'bensin95_discount': bensin95_discount,
            'diesel_discount': diesel_discount
        }
    
    if len(prices.keys()) == 0:
        logman.warning(
            'Failed reading Orkan price data from HTML, using current price data as fallback.')
        return read_current_orkan_prices()
    return prices


def testrun(selection):
    if logman.Logger is None:
        logman.init(role='cli', log_to_file=False)
    run_all = ('all' in selection)
    if run_all or 'ao' in selection:
        logman.info('Atlantsolía')
        logman.info(get_individual_atlantsolia_prices())
    if run_all or 'co' in selection:
        logman.info('Costco')
        logman.info(get_global_costco_prices())
    if run_all or 'n1' in selection:
        logman.info('N1')
        logman.info(get_individual_n1_prices())
    if run_all or 'ol' in selection:
        logman.info('Olís')
        logman.info(get_individual_olis_prices())
    if run_all or 'ob' in selection:
        logman.info('ÓB')
        logman.info(get_individual_ob_prices())
    if run_all or 'or' in selection or 'ox' in selection:
        logman.info('Orkan')
        logman.info(get_individual_orkan_prices())


if __name__ == '__main__':
    testrun(['all'])
