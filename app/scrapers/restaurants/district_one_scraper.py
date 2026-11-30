import csv
import io
import re
from urllib.parse import urljoin

import requests

from ..base_scraper import BaseScraper
from ..menu_week import DAYS, menu_monday, validity_row


class DistrictOneScraper(BaseScraper):
    allow_previous_menu = False
    # Restaurangens publika lunchark, verifierat mot lunch.js den 30 november 2026.
    SHEET_URL = ('https://docs.google.com/spreadsheets/d/'
                 '1Lu7uxtjt2bhSZ5eteO5kNKEpDb3MKcJwmvStaB631xA/gviz/tq?tqx=out:csv')

    def __init__(self):
        super().__init__({
            'name': 'District One',
            'website': 'https://www.districtone.se/',
            'menu_url': 'https://www.districtone.se/#lunch',
        })

    def scrape(self):
        try:
            soup = self.get_page_content(self.url)
            sheet_url = self.SHEET_URL
            info = []
            if soup is not None:
                if not soup.select_one('#lunch') or not soup.select_one('script[src="lunch.js"]'):
                    raise ValueError('lunchsektionen eller dess skript saknas')
                script = requests.get(urljoin(self.url, 'lunch.js'), timeout=15)
                script.raise_for_status()
                source = re.search(r'const SHEET_URL\s*=\s*"(https://docs\.google\.com/spreadsheets/d/[\w-]+/gviz/tq\?tqx=out:csv)"', script.text)
                if not source:
                    raise ValueError('källan till lunchflikarna saknas')
                sheet_url = source[1]
                info = [li.get_text(' ', strip=True) for li in soup.select('#lunch .lunch-features-list li')]
            response = requests.get(sheet_url, timeout=15)
            response.raise_for_status()
            reader = csv.reader(io.StringIO(response.content.decode('utf-8-sig')))
            if next(reader, [])[:3] != ['Dag', 'Kategori', 'Rätt (SV)']:
                raise ValueError('okända kolumner')
            rows = [tuple(field.strip() for field in row[:3]) for row in reader if len(row) >= 3]
            monday = menu_monday()
            weeks = [day for day, _, _ in rows if day.startswith('Vecka')]
            if weeks != [f'Vecka {monday.isocalendar().week}']:
                return {self.name: [f'INFO:{day} - Restaurant Info: Menybesked: Ingen bekräftad meny för den här veckan.' for day in DAYS]}
            items = []
            for day in DAYS:
                dishes = [f'{day}|<strong>{category or "Lunch"}</strong> - {dish}'
                          for label, category, dish in rows if label in (day, 'Hela veckan') and dish]
                if not dishes:
                    items.append(f'INFO:{day} - Restaurant Info: Menybesked: Ingen lunch är publicerad för dagen.')
                items.extend(dishes)
                items.extend(f'INFO:{day} - Restaurant Info: {line}' for line in info)
            return {self.name: items + [validity_row(monday)]}
        except (requests.RequestException, ValueError, csv.Error) as error:
            self.log_error(f'Kunde inte läsa lunchmenyn: {error}')
            return {self.name: ['Ett fel uppstod vid hämtning av menyn']}
