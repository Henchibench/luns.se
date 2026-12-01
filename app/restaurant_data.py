# Location metadata.
#
# Which restaurants belong to a location is NOT listed here — it is derived
# from each restaurant's "area" field in restaurant_locations below, so the
# two can never drift apart. This dict only carries what cannot be derived:
# where to centre the weather lookup and how to phrase the Google Maps query.
#
# A location only reaches the frontend once at least one scraped restaurant
# has that area, so entries can be prepared before their scrapers exist.
LOCATIONS = {
    "Lindholmen": {
        "label": "Lindholmen",
        "city": "Göteborg",
        "map_query": "lindholmen göteborg",
        "latitude": 57.7059,
        "longitude": 11.9359,
    },
    "Järntorget/Linné": {
        "label": "Järntorget/Linné",
        "city": "Göteborg",
        "map_query": "järntorget linné göteborg",
        "latitude": 57.6998935,
        "longitude": 11.9525030,
    },
    "Tannefors": {
        "label": "Tannefors",
        "city": "Linköping",
        "map_query": "tannefors linköping",
        "latitude": 58.4108,
        "longitude": 15.6470,
    },
    # Mjärdevi sträcker sig här längre än stadsdelsgränsen. Pegs & Tails och
    # Universitetsklubben ligger på Campus Valla, Pinocchio i Lambohov — men
    # alla tre räknas som Mjärdevis lunchutbud av mjardevi.se själva, och det
    # är den indelning folk som jobbar där använder. Geografin får ge vika för
    # hur området faktiskt hänger ihop.
    "Mjärdevi": {
        "label": "Mjärdevi",
        "city": "Linköping",
        "map_query": "mjärdevi linköping",
        "latitude": 58.3940,
        "longitude": 15.5590,
    },
}

# Restaurant locations dictionary
restaurant_locations = {
    "Bar Schiacciate": {
        "description": "Italiensk mackbar grundad 2023 kring schiacciatan, ett tunnare och krispigare syskon till focaccia. Bröden bakas på plats och fylls med mortadella, stracciatella och prosciutto.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Bar%20Schiacciate%2C%20Lindholmsall%C3%A9n%2022C%2C%20G%C3%B6teborg",
        "latitude": 57.7096229,
        "longitude": 11.9416225,
        "website": "https://www.barschiacciate.se",
        "instagram": "https://www.instagram.com/barschiacciate/",
        "area": "Lindholmen",
        "lunch_hours": "Mån–fre 08–20"
    },
    "Benne Pastabar": {
        "description": "Färsk pasta som tillverkas på plats varje dag och såser lagade från grunden. Bakom det en uttalad idé: att alla ska ha råd med vällagad mat på restaurang.",
        "maps": "https://maps.app.goo.gl/7sGxXMU8q4wW3LBWA",
        "latitude": 57.7082797,
        "longitude": 11.9430027,
        "website": "https://bennepastabar.se/",
        "instagram": "https://www.instagram.com/bennepastabar/",
        "area": "Lindholmen",
        "lunch_hours": "Mån–fre 11–21"
    },
    "Bistro 3": {
        "description": "Sallader och välfyllda wraps med marinerade råvaror, plus pinsa och en salladsbuffé. Lunchen serveras både i bistron och uppe på takterrassen Rooftop.",
        "maps": "https://maps.app.goo.gl/vdJa9Hiq8Jx5KzaF6",
        "latitude": 57.7101793,
        "longitude": 11.9477941,
        "website": "https://bistro3.se",
        "area": "Lindholmen",
        "lunch_hours": "Mån–fre 11–14"
    },
    "Bistrot": {
        "description": "Modern lunchrestaurang vid Lindholmspirens strandpromenad. Vällagat med rustik bistrokänsla, svenska och internationella smaker, och alltid kött, fisk och vegetariskt på menyn.",
        "maps": "https://maps.app.goo.gl/avRsfzoVuwcrawUK7",
        "latitude": 57.7061134,
        "longitude": 11.9387859,
        "website": "https://www.bistrot.se/",
        "instagram": "https://www.instagram.com/bistrotlindholmen/",
        "area": "Lindholmen"
    },
    "Bombay Bistro": {
        "description": "Indisk restaurang med prisvärd vardagslunch och à la carte på kvällar och helger. Klassiker som butter chicken och vindaloo, med nybakat naan.",
        "maps": "https://maps.app.goo.gl/XS7Lj6ZrKdRQYJem7",
        "latitude": 57.708413,
        "longitude": 11.937699,
        "website": "https://www.bombaybistro.se/",
        "instagram": "https://www.instagram.com/bombaybistrogbg/",
        "area": "Lindholmen"
    },
    "Cuckoo's Nest": {
        "description": "Restaurang, bar och mötesplats vid Lindholmspiren. Vardagslunchen består av dagens rätt, veckans vegetariska och tre lunchklassiker.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Cuckoo%27s%20Nest%2C%20Lindholmspiren%204%2C%20417%2056%20G%C3%B6teborg",
        "latitude": 57.7077154,
        "longitude": 11.9409213,
        "website": "https://www.cuckoosnest.se/",
        "menu_url": "https://www.cuckoosnest.se/menyer/lunch",
        "instagram": "https://www.instagram.com/cuckoosnest_restaurant/",
        "area": "Lindholmen",
        "lunch_hours": "Mån–fre 11.30–13.30"
    },
    "Encounter Asian": {
        "description": "Asiatiskt kök som spänner från koreansk bibimbap till kinesisk shaguo och japansk yakiniku. Sushi och nudelsoppor på samma meny.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Encounter%20Asian%2C%20Lindholmen%2C%20G%C3%B6teborg",
        "latitude": 57.709112,
        "longitude": 11.937264,
        "website": "https://encounterasian.se",
        "area": "Lindholmen"
    },
    "District One": {
        "description": "Asiatiskt i Lindholmen Science Park med inspiration från Japan, Vietnam och Thailand. Sushi, ramen, pho och curry, plus ett par svenska husmansrätter till lunch.",
        "maps": "https://maps.app.goo.gl/RwHPDeykZvKpaTL26",
        "latitude": 57.7096404,
        "longitude": 11.9429148,
        "website": "https://www.districtone.se/",
        "instagram": "https://www.instagram.com/districtone.se/",
        "area": "Lindholmen"
    },
    "Restaurang Ophelia": {
        "description": "Kvartersrestaurang vid Lindholmens småbåtshamn med smaker från Sverige och Medelhavet och asiatiska inslag. Serverar vardagslunch och har uteservering under sommaren.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Restaurang%20Ophelia%2C%20Theres%20Svenssons%20gata%2015%2C%20G%C3%B6teborg",
        "latitude": 57.7060325,
        "longitude": 11.9442223,
        "website": "https://www.restaurangophelia.se/sv",
        "menu_url": "https://www.restaurangophelia.se/sv#lunch",
        "instagram": "https://www.instagram.com/restaurang_ophelia",
        "area": "Lindholmen",
        "lunch_hours": "Mån–fre 11.00–14.00"
    },
    "Kooperativet": {
        "description": "Food court med sex kök under samma tak mitt i Lindholmen Science Park, och en av stadens mest välbesökta lunchrestauranger på vardagar.",
        "maps": "https://maps.app.goo.gl/my6t4v54DmjTEBpt6",
        "latitude": 57.7085322,
        "longitude": 11.9446582,
        "website": "https://www.kooperativet.se/",
        "instagram": "https://www.instagram.com/kooperativetlindholmen/",
        "area": "Lindholmen"
    },
    "Masala Kitchen": {
        "description": "Indiskt med lunch mellan 11 och 14, en av flera Masala-restauranger i Göteborg.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Masala%20Kitchen%2C%20Lindholmen%2C%20G%C3%B6teborg",
        "latitude": 57.7065735,
        "longitude": 11.9453508,
        "website": "https://masalakitchen.se/lunch/",
        "area": "Lindholmen"
    },
    "Mimolett": {
        "description": "Italiensk lunch med pasta och risotto, med inslag av fisk och grillat. Den krämiga risotton och högrevsburgaren är det gästerna återkommer för.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Mimolett%2C%20Lindholmen%2C%20G%C3%B6teborg",
        "latitude": 57.7080059,
        "longitude": 11.9353462,
        # Ingen website. restaurangmimolett.se ligger kvar i DNS men skickar
        # vidare till helt andra sajter: en fransk WordPress-installation vid
        # ett tillfälle, en nederländsk vid nästa. Att låta WWW-länken peka dit
        # vore att skicka besökare till en okänd sajt i restaurangens namn.
        # Instagram finns kvar och får bära kontakten tills domänen är i ordning.
        "instagram": "https://www.instagram.com/restaurangmimolett/",
        "area": "Lindholmen"
    },
    "Miss F": {
        "description": "Café med frukost och lunch, mest känt för sina grillade matiga mackor. Även pajer, sallader och bibimbap, och uteservering med utsikt över vattnet.",
        "maps": "https://maps.app.goo.gl/bQFos82i7oNAazfv5",
        "latitude": 57.708312,
        "longitude": 11.944489,
        "website": "https://www.facebook.com/missfgbg/",
        "instagram": "https://www.instagram.com/missfgbg/",
        "area": "Lindholmen"
    },
    "Oishii": {
        "description": "Sushibar på Lindholmsvägen. Maten lagas i eget kök och äts på plats eller tas med.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Oishii%2C%20Lindholmen%2C%20G%C3%B6teborg",
        "latitude": 57.7055045,
        "longitude": 11.9336158,
        "website": "https://oishii.se/",
        "instagram": "https://www.instagram.com/oishii_gbg/",
        "area": "Lindholmen"
    },
    "Restaurant Pier 11": {
        "description": "Lunchbuffé med hållbarhet i fokus. Säsongens råvaror, husmanskost blandat med internationellt, och gott om grönsaker och rotfrukter.",
        "maps": "https://maps.app.goo.gl/VMJKfEYDJ6QFrtfn6",
        "latitude": 57.704871,
        "longitude": 11.9416524,
        "website": "https://ericssonbynordrest.se/restaurang/restaurant-pier-11/",
        "instagram": "https://www.instagram.com/pier11lindholmen/",
        "area": "Lindholmen"
    },
    "Uni3 – World of Food": {
        "description": "Matsal där lunchen delas upp på stationerna Water, Fire och Metal, med en rätt från varje.",
        "maps": "https://maps.app.goo.gl/4Ec1qUTYguYDXSwz7",
        "latitude": 57.7112876,
        "longitude": 11.9460612,
        "website": "https://www.compass-group.se/restauranger-och-menyer/ovriga-restauranger/uni3-world-of-food/",
        "instagram": "https://www.instagram.com/uni3worldoffood/",
        "area": "Lindholmen"
    },
    "Seven Seasons": {
        "description": "Hållbar lunch där året delas in i sju matårstider i stället för fyra. Menyn följer naturens rytm snarare än kalendern.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Seven%20Seasons%2C%20Planetgatan%208%2C%20G%C3%B6teborg",
        "latitude": 57.7102849,
        "longitude": 11.9472573,
        "website": "https://www.compass-group.se/restauranger-och-menyer/ovriga-restauranger/seven-seasons/",
        "area": "Lindholmen",
        "lunch_hours": "Vardagar 11.00 till 13.30"
    },
    "Vita": {
        "description": "Italiensk restaurang i Saluhall Briggen på Nordhemsgatan. Vardagslunch med soppa eller sallad, kaffe och kaka.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Vita%2C%20Nordhemsgatan%2028%2C%20G%C3%B6teborg",
        "latitude": 57.6984844,
        "longitude": 11.9497919,
        "website": "https://vitarestaurang.se/",
        "menu_url": "https://vitarestaurang.se/meny",
        "area": "Järntorget/Linné",
        "lunch_hours": "Mån–fre 11.30–14.00"
    },
    "Gillestugan Jerntorget": {
        "description": "Restaurang och pub vid Järntorget med vardagslunch inklusive sallad och kaffe.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Gillestugan%20Jerntorget%2C%20J%C3%A4rntorget%207%2C%20G%C3%B6teborg",
        "latitude": 57.6995797,
        "longitude": 11.9535721,
        "website": "https://gillestuganjerntorget.se/",
        "menu_url": "https://gillestuganjerntorget.se/lunch-jarntorget/",
        "area": "Järntorget/Linné",
        "lunch_hours": "Mån–fre 11.30–15.00"
    },
    "Schnitzelplatz Lagerhuset": {
        "description": "Restaurang i Lagerhuset på Heurlins plats med schnitzel, dagens lunch och veckans vegetariska alternativ.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Schnitzelplatz%20Lagerhuset%2C%20Heurlins%20plats%201%2C%20G%C3%B6teborg",
        "latitude": 57.7019445,
        "longitude": 11.9539655,
        "website": "https://schnitzelplatz.se/",
        "menu_url": "https://schnitzelplatz.se/lunch/",
        "area": "Järntorget/Linné"
    },
    "Daawat Masthugget": {
        "description": "Indisk lunch på Första Långgatan 30.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Daawat%20Masthugget%2C%20F%C3%B6rsta%20L%C3%A5nggatan%2030%2C%20G%C3%B6teborg",
        "latitude": 57.699355,
        "longitude": 11.944284,
        "website": "https://daawat.se/masthugget/",
        "menu_url": "https://daawatmasthugget.kvartersmenyn.se/",
        "area": "Järntorget/Linné",
        "lunch_hours": "Vardagar 11.00 till 15.00"
    },
    "Tai Shanghai": {
        "description": "Kinesisk restaurang på Haga Östergata med lunch tisdag till fredag. Lunchmenyn publiceras på Kvartersmenyn.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Tai%20Shanghai%2C%20Haga%20%C3%96stergata%204%2C%20G%C3%B6teborg",
        "latitude": 57.6994209,
        "longitude": 11.9546318,
        "website": "https://www.kvartersmenyn.se/index.php/rest/14533/4",
        "menu_url": "https://www.kvartersmenyn.se/index.php/rest/14533/4",
        "area": "Järntorget/Linné",
        "lunch_hours": "Tis–fre 11.00–16.00"
    },
    "Poh-Keh Masthugget": {
        "description": "Poké bowls och bibimbap på Masthuggskajen. Den officiella sidan hänvisar beställningar till restaurangens externa meny.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Poh-Keh%20Masthugget%2C%20Masthamnsgatan%205%2C%20413%2029%20G%C3%B6teborg",
        "latitude": 57.7006653,
        "longitude": 11.9494338,
        "website": "https://www.poh-keh.se/",
        "menu_url": "https://www.foodora.se/restaurant/ejtq/poh-keh-masthugget-ejtq",
        "instagram": "https://www.instagram.com/eatpohkeh/",
        "area": "Järntorget/Linné",
        "lunch_hours": "Mån–fre 11.00–15.00"
    },
    "Restaurang BO": {
        "description": "Kvarterskrog på Masthamnsgatan som serverar dagens lunch på vardagar. Veckans rätter läses automatiskt från restaurangens egen menybild.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Restaurang%20BO%2C%20Masthamnsgatan%2015%2C%20413%2029%20G%C3%B6teborg",
        "latitude": 57.7003257,
        "longitude": 11.9467919,
        "website": "https://www.restaurangbo.se/",
        "menu_url": "https://www.restaurangbo.se/lunchmat",
        "area": "Järntorget/Linné"
    },
    "Heurlins": {
        "description": "Bistro och konditori vid Järntorget med veckans lunchrätter och hantverksbakade lunchmackor.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Heurlins%2C%20J%C3%A4rnb%C3%A4raregatan%206A%2C%20413%2030%20G%C3%B6teborg",
        "latitude": 57.7014,
        "longitude": 11.9536,
        "website": "https://heurlinsgbg.se/",
        "menu_url": "https://heurlinsgbg.se/lunch",
        "instagram": "https://www.instagram.com/heurlinsgbg/",
        "area": "Järntorget/Linné",
        "lunch_hours": "Ons–fre 11.30–14.00"
    },
    "Kathmandu": {
        "description": "Nepalesiska och indiska rätter på Första Långgatan. Stående lunchmeny för udda och jämna veckor, med momo som dagligt alternativ.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Kathmandu%2C%20F%C3%B6rsta%20L%C3%A5nggatan%2014%2C%20413%2003%20G%C3%B6teborg",
        "latitude": 57.6998394,
        "longitude": 11.9498280,
        "website": "https://www.kathmandurestaurang.se/sv",
        "menu_url": "https://www.kathmandurestaurang.se/sv/lunchmeny",
        "area": "Järntorget/Linné",
        "lunch_hours": "Mån–fre 11.00–15.00"
    },
    "Bongo": {
        "description": "Kvarterskrog på Andra Långgatan med dagens rätt samt veckans fisk och vegetariska rätt.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Bongo%2C%20Andra%20L%C3%A5nggatan%2015%2C%20413%2003%20G%C3%B6teborg",
        "latitude": 57.6992609,
        "longitude": 11.9490381,
        "website": "https://goteborg.bongobar.se/",
        "menu_url": "https://goteborg.bongobar.se/lunch",
        "instagram": "https://www.instagram.com/bongo_gbg/",
        "area": "Järntorget/Linné",
        "lunch_hours": "Mån–fre 11.30–14.00"
    },
    "Byns Trattoria": {
        "description": "Italiensk trattoria på Tredje Långgatan med kött, fisk, pasta, pizza och sallad på vardagslunchen.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Byns%20Trattoria%2C%20Tredje%20L%C3%A5nggatan%2013%2C%20413%2003%20G%C3%B6teborg",
        "latitude": 57.6987300,
        "longitude": 11.9497150,
        "website": "https://www.bynstrattoria.se/",
        "menu_url": "https://www.bynstrattoria.se/food/lunch",
        "instagram": "https://www.instagram.com/byns_trattoria/",
        "area": "Järntorget/Linné",
        "lunch_hours": "Mån–fre 11.30–14.00"
    },
    "Feskekörka": {
        "description": "Fiskhall och matdestination vid Rosenlundskanalen med flera restauranger och fisk och skaldjur i fokus.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Feskek%C3%B6rka%2C%20Fisktorget%204%2C%20411%2020%20G%C3%B6teborg",
        "latitude": 57.7010468,
        "longitude": 11.9574731,
        "website": "https://www.feskekorka.se/",
        "menu_url": "https://www.feskekorka.se/lunchmeny",
        "instagram": "https://www.instagram.com/feskekorka_gbg/",
        "area": "Järntorget/Linné"
    },
    "Taj Mahal": {
        "description": "Indisk lunch på Första Långgatan med en vegetarisk eller vegansk tallrik och flera kyckling-, lamm- och nötköttsrätter på den stående veckomenyn.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Taj%20Mahal%2C%20F%C3%B6rsta%20L%C3%A5nggatan%2024%2C%20413%2028%20G%C3%B6teborg",
        "latitude": 57.6996011,
        "longitude": 11.9471068,
        "website": "https://www.tajmahalgbg.se/lunch/",
        "instagram": "https://www.instagram.com/tajmahalgbg/",
        "area": "Järntorget/Linné",
        "lunch_hours": "Mån–fre 11.00–16.00"
    },
    "Silvis": {
        "description": "Orientaliskt kök på Nordhemsgatan. Den stående lunchmenyn rymmer bland annat spett, långkokt högrev, lax och lammfärsbiffar.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Silvis%2C%20Nordhemsgatan%2018%2C%20413%2006%20G%C3%B6teborg",
        "latitude": 57.6995209,
        "longitude": 11.9493868,
        "website": "https://silvis.nu/lunchmeny_i_linne_jarntorget/",
        "area": "Järntorget/Linné",
        "lunch_hours": "Tis–fre 11.00–14.00"
    },
    "Terrassen": {
        "description": "Compass Group-restaurang vid Saab i Tannefors. Dagens rätt, dagens soppa och \"Snabbt & Gott\" i olika prislägen.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Ensbov%C3%A4gen+3%2C+582+54+Link%C3%B6ping",
        "latitude": 58.4024082,
        "longitude": 15.6613493,
        "website": "https://www.compass-group.se/restauranger-och-menyer/ovriga-restauranger/terrassen/",
        "area": "Tannefors",
        "lunch_hours": "Mån–fre 11.00–13.30"
    },
    "Krubbstugan": {
        "description": "Restaurang och catering på Gelbgjutaregatan. Dagens rätter och veckans special växlar, medan raggmunken och de bruna bönorna alltid finns kvar.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Gelbgjutaregatan+2%2C+581+87+Link%C3%B6ping",
        "latitude": 58.4064633,
        "longitude": 15.6509863,
        "website": "https://krubbstugan.se",
        "area": "Tannefors",
        "lunch_hours": "Mån–fre 11.00–14.00"
    },
    "Pegs & Tails": {
        "description": "Krog vid Campus Valla. En dagens rätt per veckodag, och dessutom veckans fisk, veckans green och ett par rätter som står kvar hela veckan.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Pegs+%26+Tails%2C+Universitetsv%C3%A4gen+8%2C+583+30+Link%C3%B6ping",
        "latitude": 58.4014320,
        "longitude": 15.5705894,
        "website": "https://www.pegsandtails.se",
        "area": "Mjärdevi",
        "lunch_hours": "Vardagar 11.30–14.00"
    },
    "Pinocchio": {
        "description": "Restaurang och pizzeria i Lambohov, strax söder om Mjärdevi. Två rätter om dagen på lunchmenyn, som byts varje vecka.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Pinocchio+Rest.+%26+Pizzeria%2C+Tr%C3%B6skaregatan+29%2C+583+33+Link%C3%B6ping",
        # Tröskaregatan 29, uppgiven av användaren och bekräftad mot Googles
        # egen platsuppgift. OpenStreetMap sa nummer 33, vilket var fel.
        "latitude": 58.3880316,
        "longitude": 15.5655798,
        "website": "https://pinoccio.se",
        "area": "Mjärdevi"
    },
    "La Fontana": {
        "description": "Italienskt i Mjärdevi med lunchbuffé varje vardag. Onsdag och fredag tänder de grillen, och det finns dagens pizza hela veckan.",
        "maps": "https://www.google.com/maps/search/?api=1&query=La+Fontana%2C+Teknikringen+7%2C+583+30+Link%C3%B6ping",
        "latitude": 58.3938460,
        "longitude": 15.5612025,
        "website": "http://lafontanamjardevi.se",
        "area": "Mjärdevi",
        "lunch_hours": "Mån–fre 11.00–14.00"
    },
    "Restaurang Husman": {
        "description": "Husmanskost på Teknikringen med två dagsrätter, plus pasta eller wok, vegetariskt och en sallad. Grillen står framme hela veckan med hamburgar- och kebabtallrikar.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Restaurang+Husman%2C+Teknikringen+8%2C+583+30+Link%C3%B6ping",
        "latitude": 58.3948533,
        "longitude": 15.5614184,
        "website": "https://restauranghusman.se",
        "area": "Mjärdevi",
        "lunch_hours": "Mån–fre 11.00–14.00"
    },
    "Chili & Lime": {
        "description": "Husmanskost och asiatisk buffé i Mjärdevi Center. Två dagsrätter att välja mellan, och varje dag dessutom poke bowl, vegetariskt och något från grillen.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Chili+%26+Lime%2C+Teknikringen+10%2C+583+30+Link%C3%B6ping",
        # Teknikringen 10 enligt deras egen sida, bekräftat i OpenStreetMap.
        "latitude": 58.3941110,
        "longitude": 15.5589143,
        "website": "http://www.chili-lime.se",
        "area": "Mjärdevi"
    },
    "Brödernas kök": {
        "description": "Bowls och sallader på Teknikringen. En dagens bowl per veckodag, och en säsongsmeny som står kvar hela veckan. Plocksallad från buffén går också att sätta ihop själv.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Br%C3%B6dernas+K%C3%B6k%2C+Teknikringen+10%2C+583+30+Link%C3%B6ping",
        # Teknikringen 10 enligt deras egen sida, bekräftat i OpenStreetMap.
        "latitude": 58.3942950,
        "longitude": 15.5592605,
        "website": "https://www.brodernaskok.se",
        "area": "Mjärdevi",
        "lunch_hours": "Mån–fre 11.00–13.30"
    },
    "Stångs Mjärdevi": {
        "description": "Klimatsmart restaurang i Collegium på Teknikringen, med närodlade råvaror. Dagens rätt och dagens grönt varje dag, plus veckans sallad och dessert. Tio procent rabatt före 11.30 och efter 13.00.",
        "maps": "https://www.google.com/maps/search/?api=1&query=St%C3%A5ngs+Mj%C3%A4rdevi%2C+Teknikringen+7%2C+583+30+Link%C3%B6ping",
        # Ur kartlänken på deras egen sida.
        "latitude": 58.3935717,
        "longitude": 15.5585668,
        "website": "https://stangsmjardevi.se",
        "instagram": "https://www.instagram.com/stangsmjardevi/",
        "area": "Mjärdevi",
        "lunch_hours": "Mån–fre 11.00–14.00"
    },
    "Stångs Matlådor": {
        "description": "Stångs Mjärdevis matlådor ur de obemannade varukylarna på kontoren i området — Stångs Express i deras egna ord. Man tar en låda ur kylen och betalar med QR-kod, kort eller Swish. Sortimentet nedan är alla kylars tillsammans; alla alternativ finns inte i alla kylar.",
        "maps": "https://www.google.com/maps/search/?api=1&query=St%C3%A5ngs+Mj%C3%A4rdevi%2C+Teknikringen+7%2C+583+30+Link%C3%B6ping",
        # Kylarna står utspridda hos företagen och det finns ingen publik
        # förteckning över var. Punkten sätts därför på köket i Collegium,
        # som är det enda stället matlådorna säkert går att få tag på.
        "latitude": 58.3935717,
        "longitude": 15.5585668,
        "website": "https://stangsmjardevi.se/stangs-express/",
        "area": "Mjärdevi",
        # En varukyl har inga lunchtider — den står så länge kontoret gör det,
        # och hur länge varierar med huset. Fältet utelämnas hellre än gissas.
    },
    "Sukaldari": {
        "description": "Foodtruck med hemgjorda burgare och dressingar, uppkallad efter baskiskans ord för kock. Står vid Dataton på Teknikringen måndag till onsdag och på fredagar — på torsdagar är den vid Saab på Ensbovägen, och då står ingen meny här. Menyn är fast, inte veckovis.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Sukaldari%2C+Teknikringen+22%2C+583+35+Link%C3%B6ping",
        # Ur kartlänken på deras egen sida, som pekar på Dataton. Nominatim
        # bekräftar att punkten ligger i Mjärdevi.
        "latitude": 58.3941106,
        "longitude": 15.5554433,
        "website": "https://sukaldari.se",
        "instagram": "https://instagram.com/sukaldari.se",
        "area": "Mjärdevi",
        # Inga öppettider utsatta någonstans på deras sida, och en foodtrucks
        # tider är inget att gissa sig till. Fältet utelämnas hellre än fylls
        # med något som ser säkert ut.
    },
    "Universitetsklubben": {
        "description": "Campusrestaurang i huset Vallfarten på Linköpings universitet, med två matsalar. Två rätter om dagen, ofta en vegetarisk.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Universitetsklubben%2C+Vallfarten%2C+Campus+Valla%2C+Link%C3%B6ping",
        # Vallfarten enligt OpenStreetMap — huset restaurangen själv uppger.
        "latitude": 58.3972517,
        "longitude": 15.5723987,
        "website": "https://www.nordrest.se/restaurang/universitetsklubben/",
        "area": "Mjärdevi",
        "lunch_hours": "Mån–fre 11.30–13.30"
    },
    "Jasons Matstuga": {
        "description": "Jason växte upp i Mjölby, började i restaurangbranschen i Linköping och kom tillbaka efter tjugo år utomlands. Här möter svensk husmanskost en asiatisk buffé, och båda ingår i lunchen.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Jasons+Matstuga%2C+Torvingegatan+16%2C+582+78+Link%C3%B6ping",
        # Torvingegatan 16, slaget i OpenStreetMap. Kvarteret heter Kallerstad
        # där, men ligger vägg i vägg med Tannefors och hör till samma
        # lunchområde som Skyline och Terrassen.
        "latitude": 58.4173106,
        "longitude": 15.6723059,
        "website": "https://www.jasonmatstuga.com",
        "area": "Tannefors",
        "lunch_hours": "Mån–fre 11.00–14.00"
    },
    "Skyline": {
        "description": "Café, bar och bricklunch en trappa upp i terminalen på Linköping City Airport, med matsvinnet som uttalad hjärtefråga. Menyn läggs ut en dag i taget, så här syns bara dagens rätter.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Link%C3%B6pings+flygplats%2C+582+54+Link%C3%B6ping",
        "latitude": 58.4075379,
        "longitude": 15.6580456,
        "website": "http://restaurangskyline.se",
        "area": "Tannefors",
        "lunch_hours": "Vardagar 11.00–13.00",
        # Sidan visar en enda dag, den som är idag. Övriga vardagar går inte
        # att hämta i förväg, och frontenden skriver då en annan tomrad än
        # den vanliga "ingen meny idag" — det här är inte ett fel.
        "daily_menu_only": True
    },
    # Restaurangen heter RP – Restaurang & Bar, men i Linköping säger man SAAB
    # Arena, och det är namnet folk letar efter. Det egna namnet står först i
    # beskrivningen så att den som känner till det ändå hittar rätt.
    "SAAB Arena": {
        "description": "RP – Restaurang & Bar inne i Saab Arena, med salladsbuffé till lunchen. Två rätter om dagen måndag till torsdag, grillbuffé på fredagen, och en vegetarisk rätt som står kvar hela veckan. Medlemmar i Linköping Hockey Club får rabatt.",
        "maps": "https://www.google.com/maps/search/?api=1&query=Saab+Arena%2C+Gumpekullav%C3%A4gen+1%2C+582+78+Link%C3%B6ping",
        # Arenabyggnaden i OpenStreetMap. Restaurangen ligger inne i huset och
        # har ingen egen gatuadress, så husets punkt är så nära entrén vi kan
        # komma. Kvarteret heter Kallerstad men OSM för det till Tannefors,
        # liksom Jasons Matstuga och Skyline.
        "latitude": 58.4173938,
        "longitude": 15.6355515,
        "website": "https://www.lhc.eu/lunch",
        "area": "Tannefors"
        # Inga lunchtider anges någonstans på lhc.eu, så fältet står tomt
        # hellre än gissat.
    },
    "Östgöta Kök": {
        "description": "Klimatsmart husmanskost på Garnisonen, där den vegetariska rätten spelar huvudrollen. En vegetarisk och en animalisk rätt varje dag, plus veckans sallad, veckans fisk och ett par klassiker som står kvar hela veckan. Eget bageri med surdegsbröd från morgonen.",
        "maps": "https://www.google.com/maps/search/?api=1&query=%C3%96stg%C3%B6ta+K%C3%B6k%2C+Artillerigatan+15%2C+587+58+Link%C3%B6ping",
        # Restaurangens egen nod i OpenStreetMap, Artillerigatan 15.
        "latitude": 58.3958660,
        "longitude": 15.6179954,
        # Ligger på Garnisonen, drygt två kilometer väster om Tannefors, och
        # förs hit på beställning snarare än på geografi.
        "website": "https://linkoping.ostgotakok.se",
        "area": "Tannefors",
        "lunch_hours": "Mån–fre 11.00–14.00"
    },
}
