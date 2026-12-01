import re

from bs4 import Tag

from ..base_scraper import BaseScraper
from ..menu_week import DAYS, menu_monday, validity_row
from .jarntorget_extra_scrapers import dish, notice


class DaawatScraper(BaseScraper):
    allow_previous_menu = False

    def __init__(self):
        super().__init__({
            'name': 'Daawat Masthugget',
            'website': 'https://daawat.se/masthugget/',
            'menu_url': 'https://daawatmasthugget.kvartersmenyn.se/',
        })

    def parse_menu(self, soup, monday):
        sections = [h.parent for h in soup.select('.divider-full > h5')
                    if h.get_text(strip=True) == 'Lunchmeny']
        if len(sections) != 1:
            raise ValueError('Lunchsektionen saknas eller är tvetydig')
        section = sections[0]
        labels = [p.get_text(' ', strip=True) for p in section.find_all('p', recursive=False)]
        dates = [m.groups() for label in labels if (m := re.fullmatch(r'VECKA (\d{1,2}), (\d{4})', label))]
        if len(dates) != 1:
            raise ValueError('Vecka eller år saknas')
        week, year = map(int, dates[0])
        if (year, week) != monday.isocalendar()[:2]:
            return notice('Restaurangen har ännu ingen bekräftad meny för den här veckan.')
        prices = [m[1] for label in labels if (m := re.fullmatch(r'Pris (\d+):-', label))]
        blocks = [block for block in section.select('.day > .meny')
                  if any(word in DAYS for heading in block.find_all(['b', 'strong'], recursive=False)
                         for word in heading.stripped_strings)]
        if len(prices) != 1 or len(blocks) != 1:
            raise ValueError('Lunchpris eller menyblock saknas')
        block = blocks[0]
        for marker in block.select('i[style]'):
            if 'opacity: 0.1' in marker['style'] and re.fullmatch('[a-z]{2,5}', marker.get_text(strip=True)):
                marker.decompose()
        headings = block.find_all(['b', 'strong'], recursive=False)
        groups = {}
        group = None
        for heading in headings:
            parts = list(heading.stripped_strings)
            if parts == ['Lyxa till lunchen!']:
                break
            if parts and parts[0] in (*DAYS, 'Stående Alternativ'):
                group = parts.pop(0)
                if group in groups:
                    raise ValueError('Dubblerad rubrik')
                groups[group] = []
            if not parts:
                continue
            if group is None:
                raise ValueError('Rätt utan dagsrubrik')
            title = ' '.join(parts)
            price = re.search(r' (\d+) kr$', title)
            if group == 'Stående Alternativ' and not price:
                raise ValueError('Pris saknas för stående alternativ')
            details = []
            for node in heading.next_siblings:
                if isinstance(node, Tag) and node.name in ('b', 'strong'):
                    break
                details.append(node.get_text(' ', strip=True) if isinstance(node, Tag) else str(node))
            description = self.clean_text(' '.join(details))
            if not description:
                raise ValueError('Rättens beskrivning saknas')
            name = title[:price.start()] if price else title
            amount = price[1] if price else prices[0]
            groups[group].append(f'{name}. {description} ({amount} kr)')
        if list(groups) != [*DAYS, 'Stående Alternativ'] or not all(groups.values()):
            raise ValueError('Menyns dagsgrupper är ofullständiga')
        rows = [validity_row(monday)]
        for day in DAYS:
            rows.extend(dish(day, 'Lunch', entry) for entry in groups[day])
            rows.extend(dish(day, 'Stående alternativ', entry) for entry in groups['Stående Alternativ'])
        return rows

    def scrape(self):
        try:
            soup = self.get_page_content()
            if soup is None:
                raise ValueError('Källsidan svarade inte')
            rows = self.parse_menu(soup, menu_monday())
        except ValueError as error:
            self.log_error(str(error))
            rows = notice('Lunchmenyn kunde inte läsas. Se restaurangens meny.')
        return {self.name: rows}
