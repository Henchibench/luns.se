"""Standalone scraper script for GitHub Actions.

Runs all restaurant scrapers and writes static JSON files
that the Next.js frontend reads at runtime.

If a scraper fails, falls back to the previous data from the live site.
"""

import json
import logging
import os
import random
import sys
import time
from datetime import date, datetime
from zoneinfo import ZoneInfo

import requests

# Add project root to path so we can import the scraper modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.scrapers.restaurants.bar_schiacciate_scraper import BarSchiacciateScraper
from app.scrapers.restaurants.benne_pastabar_scraper import BennePastabarScraper
from app.scrapers.restaurants.bistro3_scraper import Bistro3Scraper
from app.scrapers.restaurants.bistrot_scraper import BistrotScraper
from app.scrapers.restaurants.bongo_scraper import BongoScraper
from app.scrapers.restaurants.brodernas_kok_scraper import BrodernasKokScraper
from app.scrapers.restaurants.bombay_bistro_scraper import BombayBistroScraper
from app.scrapers.restaurants.chili_lime_scraper import ChiliLimeScraper
from app.scrapers.restaurants.cuckoos_nest_scraper import CuckoosNestScraper
from app.scrapers.restaurants.jarntorget_extra_scrapers import (
    VitaScraper, GillestuganScraper, SchnitzelplatzScraper, TaiShanghaiScraper,
)
from app.scrapers.restaurants.daawat_scraper import DaawatScraper
from app.scrapers.restaurants.district_one_scraper import DistrictOneScraper
from app.scrapers.restaurants.encounter_asian_scraper import EncounterAsianScraper
from app.scrapers.restaurants.feskekorka_scraper import FeskekorkaScraper
from app.scrapers.restaurants.heurlins_scraper import HeurlinsScraper
from app.scrapers.restaurants.husman_scraper import HusmanScraper
from app.scrapers.restaurants.jasons_matstuga_scraper import JasonsMatstugaScraper
from app.scrapers.restaurants.kooperativet_scraper import KooperativetScraper
from app.scrapers.restaurants.kathmandu_scraper import KathmanduScraper
from app.scrapers.restaurants.la_fontana_scraper import LaFontanaScraper
from app.scrapers.restaurants.krubbstugan_scraper import KrubbstuganScraper
from app.scrapers.restaurants.masala_scraper import MasalaScraper
from app.scrapers.restaurants.mimolett_scraper import MimolettScraper
from app.scrapers.restaurants.miss_f_scraper import MissFScraper
from app.scrapers.restaurants.oishii_scraper import OishiiScraper
from app.scrapers.restaurants.ophelia_scraper import OpheliaScraper
from app.scrapers.restaurants.ostgota_kok_scraper import OstgotaKokScraper
from app.scrapers.restaurants.pegs_and_tails_scraper import PegsAndTailsScraper
from app.scrapers.restaurants.pier11_scraper import Pier11Scraper
from app.scrapers.restaurants.poh_keh_scraper import PohKehScraper
from app.scrapers.restaurants.pinocchio_scraper import PinocchioScraper
from app.scrapers.restaurants.saab_arena_scraper import SaabArenaScraper
from app.scrapers.restaurants.restaurang_bo_scraper import RestaurangBOScraper
from app.scrapers.restaurants.seven_seasons_scraper import SevenSeasonsScraper
from app.scrapers.restaurants.skyline_scraper import SkylineScraper
from app.scrapers.restaurants.stangs_matlador_scraper import StangsMatladorScraper
from app.scrapers.restaurants.stangs_mjardevi_scraper import StangsMjardeviScraper
from app.scrapers.restaurants.sukaldari_scraper import SukaldariScraper
from app.scrapers.restaurants.silvis_scraper import SilvisScraper
from app.scrapers.restaurants.taj_mahal_scraper import TajMahalScraper
from app.scrapers.restaurants.byns_trattoria_scraper import BynsTrattoriaScraper
from app.scrapers.restaurants.terrassen_scraper import TerrassenScraper
from app.scrapers.restaurants.uni3_scraper import Uni3Scraper
from app.scrapers.restaurants.universitetsklubben_scraper import UniversitetsklubbenScraper
from app.restaurant_data import restaurant_locations, LOCATIONS
from app.scrapers.menu_week import menu_monday

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
logger = logging.getLogger(__name__)

OUTPUT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "nextjs-luns-se", "public", "data"
)

LIVE_MENUS_URL = "https://luns.se/data/menus.json"

MAX_RETRIES = 2
RETRY_DELAY = 3  # seconds


def eligible_previous_menus(data, today):
    """Keep only menus traced to a successful fetch in the displayed period."""
    dates = data.get("metadata", {}).get("menu_source_dates", {})
    previous = {}
    for name, rows in data.get("menus", {}).items():
        try:
            fetched = date.fromisoformat(dates[name])
        except (KeyError, TypeError, ValueError):
            continue
        daily = restaurant_locations.get(name, {}).get("daily_menu_only", False)
        if fetched > today or menu_monday(fetched) != menu_monday(today):
            continue
        if (daily or fetched.weekday() >= 5) and fetched != today:
            continue
        previous[name] = (rows, dates[name])
    return previous


def load_previous_menus(today):
    """Fetch live menus with known source dates eligible for reuse."""
    try:
        resp = requests.get(LIVE_MENUS_URL, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        previous = eligible_previous_menus(data, today)
        logger.info(f"[FALLBACK] {len(previous)} menus eligible for reuse")
        return previous
    except Exception as e:
        logger.warning(f"[FALLBACK] Could not load previous data: {e}")
        return {}


def is_scrape_failure(items):
    """Check if scraper returned an error/fallback message instead of real data."""
    if len(items) == 1:
        msg = items[0]
        return (msg.startswith("Kunde inte") or msg.startswith("Ett fel")
                or msg.startswith("Ingen lunch") or msg.startswith("Error:"))
    return False


def scrape_with_retry(scraper):
    """Run a scraper with retries and backoff."""
    for attempt in range(MAX_RETRIES + 1):
        try:
            result = scraper.scrape()
            items = result.get(scraper.name, [])
            if is_scrape_failure(items) and attempt < MAX_RETRIES:
                delay = RETRY_DELAY + attempt
                logger.warning(f"[RETRY] {scraper.name}: got fallback message, retrying in {delay}s (attempt {attempt + 1}/{MAX_RETRIES})...")
                time.sleep(delay)
                continue
            return result
        except Exception as e:
            if attempt < MAX_RETRIES:
                delay = RETRY_DELAY + attempt
                logger.warning(f"[RETRY] {scraper.name}: {e}, retrying in {delay}s (attempt {attempt + 1}/{MAX_RETRIES})...")
                time.sleep(delay)
            else:
                raise
    return scraper.scrape()


def scrape_all_menus(previous_menus, today):
    """Run all scrapers and return the combined menus dict."""
    scrapers = [
        BarSchiacciateScraper(),
        BennePastabarScraper(),
        Bistro3Scraper(),
        BistrotScraper(),
        BongoScraper(),
        BrodernasKokScraper(),
        BombayBistroScraper(),
        ChiliLimeScraper(),
        CuckoosNestScraper(),
        VitaScraper(),
        GillestuganScraper(),
        SchnitzelplatzScraper(),
        TaiShanghaiScraper(),
        DaawatScraper(),
        DistrictOneScraper(),
        EncounterAsianScraper(),
        FeskekorkaScraper(),
        HeurlinsScraper(),
        HusmanScraper(),
        JasonsMatstugaScraper(),
        KooperativetScraper(),
        KathmanduScraper(),
        KrubbstuganScraper(),
        LaFontanaScraper(),
        MasalaScraper(),
        MimolettScraper(),
        MissFScraper(),
        OishiiScraper(),
        OpheliaScraper(),
        OstgotaKokScraper(),
        PegsAndTailsScraper(),
        Pier11Scraper(),
        PohKehScraper(),
        PinocchioScraper(),
        SaabArenaScraper(),
        RestaurangBOScraper(),
        SevenSeasonsScraper(),
        SkylineScraper(),
        StangsMatladorScraper(),
        StangsMjardeviScraper(),
        SukaldariScraper(),
        SilvisScraper(),
        TajMahalScraper(),
        BynsTrattoriaScraper(),
        TerrassenScraper(),
        Uni3Scraper(),
        UniversitetsklubbenScraper(),
    ]

    menus = {}
    source_dates = {}
    for scraper in scrapers:
        try:
            result = scrape_with_retry(scraper)
            items = result[scraper.name]
        except Exception as e:
            logger.error(f"[FAIL] {scraper.name}: {e}")
            items = ["Ett fel uppstod vid hämtning av menyn"]
        if items and not is_scrape_failure(items):
            source_dates[scraper.name] = today.isoformat()
            logger.info(f"[OK] {scraper.name}: {len(items)} items")
        elif scraper.allow_previous_menu and scraper.name in previous_menus:
            items, source_dates[scraper.name] = previous_menus[scraper.name]
            logger.warning(f"[FALLBACK] {scraper.name}: source dated {source_dates[scraper.name]}")
        else:
            logger.warning(f"[FAIL] {scraper.name}: no current menu available")
        menus[scraper.name] = items

    return menus, source_dates


def shuffle_menus(menus):
    """Blandar om restaurangernas ordning, en ny ordning varje dag.

    Listan skrevs i bokstavsordning, vilket inte är neutralt: den som heter
    Bar Schiacciate stod överst varje dag för alltid, och den som heter Uni3
    längst ner. Ögat börjar uppifrån, så alfabetet blev en tyst förmån.

    Slumpen sås av dagens datum i stället för att vara ny vid varje körning.
    Skrapan går två gånger på förmiddagen, och utan sådden hade sidan bytt
    ordning mitt framför den som satt och läste den. Nu ser alla samma ordning
    hela dagen, och en ny i morgon.

    Datumet är svenskt och inte UTC. Menyerna är sorterade på svenska
    veckodagar, och då ska ordningen byta när dygnet byter här.
    """
    today = datetime.now(ZoneInfo("Europe/Stockholm")).date().isoformat()
    order = list(menus)
    random.Random(today).shuffle(order)
    logger.info(f"[ORDNING] Blandad för {today}, först: {order[0]}")
    return {name: menus[name] for name in order}


def build_locations_response(restaurants):
    """Build the location list for the frontend picker.

    Only locations that actually have a scraped restaurant are emitted, so a
    location can be prepared in LOCATIONS before its scrapers exist without
    showing up as an empty choice in the picker.
    """
    areas = {r["area"] for r in restaurants.values()}
    locations = []
    for area in sorted(areas):
        meta = LOCATIONS.get(area)
        if not meta:
            logger.warning(f"[LOCATION] '{area}' has restaurants but no entry in LOCATIONS — skipping")
            continue
        locations.append({
            "id": area,
            "label": meta["label"],
            "city": meta["city"],
            "mapQuery": meta["map_query"],
            "latitude": meta["latitude"],
            "longitude": meta["longitude"],
            "restaurantCount": sum(1 for r in restaurants.values() if r["area"] == area),
        })
    return locations


def build_restaurants_response(menus):
    """Build the restaurants JSON matching the /restaurants API shape."""
    restaurants = {}
    for restaurant_name in menus.keys():
        info = restaurant_locations.get(restaurant_name, {})
        restaurants[restaurant_name] = {
            "name": restaurant_name,
            "area": info.get("area", "Unknown"),
            "website": info.get("website"),
            "menu_url": info.get("menu_url"),
            "maps": info.get("maps"),
            "instagram": info.get("instagram"),
            "review_score": info.get("review_score"),
            "lunch_hours": info.get("lunch_hours"),
            # Skriven för hand, inte skrapad — en mening om vad stället är.
            "description": info.get("description"),
            # Sant för restauranger som bara publicerar dagens meny, aldrig
            # veckans. Tomma dagar hos dem är väntat och inte ett skrapfel.
            "daily_menu_only": info.get("daily_menu_only", False),
            # Saknas för restauranger vi inte kunnat placera. Frontenden ritar
            # ingen nål då — en nål på fel ställe är sämre än ingen nål.
            "latitude": info.get("latitude"),
            "longitude": info.get("longitude"),
            "has_menu": True,
        }
    return {
        "restaurants": restaurants,
        "total": len(restaurants),
        "locations": build_locations_response(restaurants),
    }


def build_menus_response(menus):
    """Build the menus JSON matching the /menus API shape."""
    now = datetime.now()
    day_index = now.weekday()  # 0=Monday ... 6=Sunday
    return {
        "menus": menus,
        "metadata": {
            "total_restaurants": len(menus),
            "current_day_index": day_index,
            "is_weekend": day_index >= 5,
            "filters_applied": {
                "locations": [],
                "food_types": [],
                "search_terms": [],
                "restaurants": [],
            },
        },
        "scrape_timestamp": now.isoformat(),
    }


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    today = datetime.now(ZoneInfo("Europe/Stockholm")).date()
    previous_menus = load_previous_menus(today)

    logger.info("Starting menu scrape...")
    menus, source_dates = scrape_all_menus(previous_menus, today)
    menus = shuffle_menus(menus)

    menus_data = build_menus_response(menus)
    menus_data["metadata"]["menu_source_dates"] = source_dates
    restaurants_data = build_restaurants_response(menus)
    restaurants_data["scrape_timestamp"] = menus_data["scrape_timestamp"]

    menus_path = os.path.join(OUTPUT_DIR, "menus.json")
    restaurants_path = os.path.join(OUTPUT_DIR, "restaurants.json")

    with open(menus_path, "w", encoding="utf-8") as f:
        json.dump(menus_data, f, ensure_ascii=False, indent=2)
    logger.info(f"Wrote {menus_path}")

    with open(restaurants_path, "w", encoding="utf-8") as f:
        json.dump(restaurants_data, f, ensure_ascii=False, indent=2)
    logger.info(f"Wrote {restaurants_path}")

    logger.info(f"Done — {len(menus)} restaurants scraped.")


if __name__ == "__main__":
    main()
