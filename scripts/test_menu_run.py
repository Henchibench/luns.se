import unittest
from datetime import date
from unittest.mock import Mock, patch

from bs4 import BeautifulSoup

from app.scrapers.restaurants.bongo_scraper import BongoScraper
from app.scrapers.restaurants.byns_trattoria_scraper import BynsTrattoriaScraper
from app.scrapers.restaurants.district_one_scraper import DistrictOneScraper
from scripts import scrape_menus as runner


class MenuRunTests(unittest.TestCase):
    def test_district_one_fetches_live_sheet_when_homepage_is_unavailable(self):
        scraper = DistrictOneScraper()
        for week in (48, 49):
            csv_text = f'Dag,Kategori,Rätt (SV)\nVecka {week},,\nMåndag,Fisk,A\n'
            with patch.object(scraper, 'get_page_content', return_value=None), \
                 patch('app.scrapers.restaurants.district_one_scraper.requests.get',
                       return_value=Mock(content=csv_text.encode())) as fetch, \
                 patch('app.scrapers.restaurants.district_one_scraper.menu_monday', return_value=date(2026, 11, 30)):
                rows = scraper.scrape()[scraper.name]
            fetch.assert_called_once_with(scraper.SHEET_URL, timeout=15)
            self.assertEqual([row for row in rows if '|' in row],
                             ['Måndag|<strong>Fisk</strong> - A'] if week == 49 else [])
            self.assertFalse(any('Pris:' in row for row in rows))

    def test_fallback_requires_original_date_and_respects_calendar(self):
        monday = date(2026, 11, 30)
        menus = {'Skyline': ['daily'], 'District One': ['weekly']}
        dates = {name: monday.isoformat() for name in menus}
        data = {'menus': menus, 'metadata': {'menu_source_dates': dates}}
        self.assertEqual(set(runner.eligible_previous_menus(data, monday)), set(menus))
        self.assertEqual(set(runner.eligible_previous_menus(data, date(2026, 12, 1))), {'District One'})
        for day in (date(2026, 11, 27), date(2026, 12, 5), date(2026, 12, 7)):
            self.assertFalse(runner.eligible_previous_menus(data, day))
        self.assertFalse(runner.eligible_previous_menus({'menus': menus}, monday))

    def test_repeated_failures_keep_original_fetch_date(self):
        previous = {'Skyline': (['cached'], '2026-11-30'), 'Bongo': (['obsolete'], '2026-11-30')}
        def scrape(scraper):
            if scraper.name == 'Skyline':
                raise ValueError('unavailable')
            return {scraper.name: ['Ingen lunchmeny tillgänglig']}
        with patch.object(runner, 'scrape_with_retry', side_effect=scrape):
            menus, dates = runner.scrape_all_menus(previous, date(2026, 11, 30))
        self.assertEqual(menus['Skyline'], ['cached'])
        self.assertEqual(dates, {'Skyline': '2026-11-30'})
        self.assertNotIn('obsolete', menus['Bongo'])

    def test_bongo_separates_takeaway_and_weekly_dish(self):
        scraper = BongoScraper()
        lines = [f'{day.upper()} Dagens Fisk: 169 Fisk {day} Dagens Kött: 159 Kött {day}'
                 for day in scraper.DAYS]
        lines.extend(['Veckans Veg: 159 Veckorätt', 'TAKEAWAY', 'Dagens Fisk 100:-'])
        rows = scraper._daily_fish_and_meat(lines)
        self.assertEqual(len(rows), 15)
        for day in scraper.DAYS:
            self.assertIn(f'{day}|<strong>Dagens Fisk</strong> - Fisk {day} (169 kr)', rows)
            self.assertIn(f'{day}|<strong>Veckans Veg</strong> - Veckorätt (159 kr)', rows)
        with self.assertRaises(ValueError):
            scraper._daily_fish_and_meat(lines[1:])

    def test_byns_reports_weekday_closure_from_current_document(self):
        scraper = BynsTrattoriaScraper()
        page = BeautifulSoup('<div id="lunch-pdf"><iframe src="/lunch.pdf"></iframe></div>', 'html.parser')
        notice = 'Just nu har vi inte\nlunchöppet på\nvardagar.'
        with patch.object(scraper, 'get_page_content', return_value=page), \
             patch.object(scraper, 'fetch_pdf_text', return_value=(notice, None)):
            rows = scraper.scrape()[scraper.name]
        self.assertEqual(sum('Menybesked: Just nu har vi inte lunchöppet på vardagar.' in row for row in rows), 5)
        self.assertFalse(any('|' in row for row in rows))

    def test_district_one_reads_swedish_columns_only_for_displayed_week(self):
        scraper = DistrictOneScraper()
        page = BeautifulSoup('<section id="lunch"></section><script src="lunch.js"></script>', 'html.parser')
        script = Mock(text='const SHEET_URL = "https://docs.google.com/spreadsheets/d/test/gviz/tq?tqx=out:csv";')
        for week, expected in [(49, 6), (48, 0)]:
            csv_text = f'Dag,Kategori,Rätt (SV)\nVecka {week},,\nMåndag,Fisk,"A, B"\nHela veckan,Lunch,C\n'
            with patch.object(scraper, 'get_page_content', return_value=page), \
                 patch('app.scrapers.restaurants.district_one_scraper.requests.get',
                       side_effect=[script, Mock(content=csv_text.encode())]), \
                 patch('app.scrapers.restaurants.district_one_scraper.menu_monday', return_value=date(2026, 11, 30)):
                rows = scraper.scrape()[scraper.name]
            self.assertEqual(sum('|' in row for row in rows), expected)
            if expected:
                self.assertIn('Måndag|<strong>Fisk</strong> - A, B', rows)
