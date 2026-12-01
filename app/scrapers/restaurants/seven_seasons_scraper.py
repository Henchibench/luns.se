from datetime import timedelta

from ..base_scraper import BaseScraper
from ..menu_week import DAYS, menu_monday, validity_row
from .jarntorget_extra_scrapers import dish, notice


class SevenSeasonsScraper(BaseScraper):
    allow_previous_menu = False

    def __init__(self):
        super().__init__({
            'name': 'Seven Seasons',
            'website': 'https://www.compass-group.se/restauranger-och-menyer/ovriga-restauranger/seven-seasons/',
        })

    def parse_menu(self, soup, monday):
        sections = [h.parent for h in soup.select('section > h2') if h.get_text(strip=True) == 'Lunch']
        if not sections:
            raise ValueError('Lunchsektionen saknas')
        dates = {(monday + timedelta(days=i)).isoformat(): day for i, day in enumerate(DAYS)}
        per_day = {}
        for section in sections:
            for article in section.find_all('article', recursive=False):
                stamp = article.select_one('h3 > time[datetime]')
                day = dates.get(stamp['datetime']) if stamp else None
                if not day:
                    continue
                rows = []
                for p in article.select(':scope > div > p'):
                    if not p.get_text(strip=True):
                        continue
                    label = p.find('strong')
                    if not label or not label.get_text(strip=True).endswith(':'):
                        raise ValueError('En menyrad saknar kategori')
                    category = label.get_text(strip=True).rstrip(':').strip()
                    label.extract()
                    for br in p.find_all('br'):
                        br.replace_with('\n')
                    lines = [self.clean_text(x) for x in p.get_text().splitlines() if x.strip()]
                    if not lines or lines[0].startswith('Contains:'):
                        raise ValueError('En menyrad saknar rätt')
                    text = ' '.join([lines[0], *(line for line in lines[1:] if line.startswith('Contains:'))])
                    rows.append(dish(day, category, text))
                if day in per_day and rows != per_day[day]:
                    raise ValueError('Motstridiga menyer för samma datum')
                per_day[day] = rows
        rows = [validity_row(monday)]
        for day in DAYS:
            rows.extend(per_day.get(day) or notice('Ingen lunchmeny är publicerad för dagen.', [day]))
        return rows

    def scrape(self):
        try:
            soup = self.get_page_content()
            if soup is None:
                raise ValueError('Lunchsidan svarade inte')
            rows = self.parse_menu(soup, menu_monday())
        except ValueError as error:
            self.log_error(str(error))
            rows = notice('Lunchmenyn kunde inte läsas. Se restaurangens meny.')
        return {self.name: rows}
