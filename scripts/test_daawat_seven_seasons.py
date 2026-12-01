from datetime import date
import unittest

from bs4 import BeautifulSoup

from app.scrapers.menu_week import DAYS
from app.scrapers.restaurants.daawat_scraper import DaawatScraper
from app.scrapers.restaurants.seven_seasons_scraper import SevenSeasonsScraper


class LunchMenuTests(unittest.TestCase):
    def test_daawat_carries_shared_dishes_only_within_the_source_week(self):
        menu = ''.join(f'<b>{day}<br>Rätt {day}</b><br>Beskrivning<br>' for day in DAYS)
        menu += '<b>Stående Alternativ<br>Alternativ 169 kr</b><br>Beskrivning<br><b>Lyxa till lunchen!</b><br>Extra ris'
        markup = f'<div class="divider-full"><h5>Lunchmeny</h5><p>VECKA 49, 2026</p><p>Pris 155:-</p><div class="day"><div class="meny">{menu}</div><div class="meny"><b>PRIS</b></div></div></div>'
        scraper = DaawatScraper()
        rows = scraper.parse_menu(BeautifulSoup(markup, 'html.parser'), date(2026, 11, 30))
        for day in DAYS:
            self.assertIn(f'{day}|<strong>Lunch</strong> - Rätt {day}. Beskrivning (155 kr)', rows)
            self.assertIn(f'{day}|<strong>Stående alternativ</strong> - Alternativ. Beskrivning (169 kr)', rows)
        self.assertFalse(any('Extra ris' in row for row in rows))
        stale = scraper.parse_menu(BeautifulSoup(markup, 'html.parser'), date(2026, 12, 7))
        self.assertFalse(any('|' in row for row in stale))

    def test_seven_seasons_deduplicates_days_and_keeps_source_declarations(self):
        block = '<article><h3><time datetime="2026-12-01">Tisdag</time></h3><div><p><strong>Veg:</strong> Svamp<br>Mushrooms<br>Contains: Sesame</p></div></article>'
        old = block.replace('2026-12-01', '2026-11-24').replace('Svamp', 'Äldre rätt')
        scraper = SevenSeasonsScraper()
        markup = f'<section><h2>Lunch</h2>{block}{block}{old}</section>'
        rows = scraper.parse_menu(BeautifulSoup(markup, 'html.parser'), date(2026, 11, 30))
        self.assertEqual([r for r in rows if '|' in r], ['Tisdag|<strong>Veg</strong> - Svamp Contains: Sesame'])
        self.assertEqual(sum('Menybesked:' in r for r in rows), 4)
        conflict = f'<section><h2>Lunch</h2>{block}{block.replace("Sesame", "Lactose")}</section>'
        with self.assertRaises(ValueError):
            scraper.parse_menu(BeautifulSoup(conflict, 'html.parser'), date(2026, 11, 30))
