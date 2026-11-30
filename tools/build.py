#!/usr/bin/env python3
"""Builds index.html for Falafel Cafe from one menu list, so prices only live in one place."""
import html, json

UBER = "https://www.ubereats.com/store/falafel-cafe/6rSSxgKmRUSZqV8LlfEhPQ"
# Uber Eats "% liked it" badges stay in the data but are hidden on the site:
# they are the delivery app\'s numbers, not the restaurant\'s. Set True to show them.
SHOW_LIKED = False
MAPS = "https://www.google.com/maps/dir/?api=1&destination=950+Cobb+Pkwy+SE+Ste+100+Marietta+GA+30060"
EMBED = "https://www.google.com/maps?q=950+Cobb+Pkwy+SE+Ste+100,+Marietta,+GA+30060&output=embed"
TEL = "tel:+17704298999"

# group id, group title, items: (name, persian, price, description, image or None, liked or None)
MENU = [
 ("appetizers", "Appetizers", [
  ("Hummus", "", "8.95", "Made fresh from scratch: chickpeas, tahini, olive oil, lemon and our signature spice, with bread", "hummus", "98% liked it (170)"),
  ("Kashk-o-bademjan", "کشک بادمجان", "8.95", "Lightly pan-fried eggplant topped with cream of whey and sauteed onions, with bread", "kashk", "100% liked it (57)"),
  ("Mast-o-khiar", "ماست و خیار", "6.95", "Plain yogurt with diced cucumber and dried mint", None, "93% liked it (16)"),
  ("Mast-o-musir", "ماست و موسیر", "6.95", "Plain yogurt with chopped shallots", None, "100% liked it (17)"),
 ]),
 ("kabobs", "Kabobs", [
  ("Kabob-e-koubideh", "کباب کوبیده", "22.95", "Two skewers of charbroiled ground sirloin, spiced with ground onion and our special spice", "koubideh", "91% liked it (74)"),
  ("Joojeh kabob", "جوجه کباب", "17.95", "Marinated chicken breast over basmati rice, with charbroiled tomato", None, "88% liked it (85)"),
  ("Kabob-e-barg", "کباب برگ", "25.95", "Marinated beef tenderloin slices over basmati rice, with charbroiled tomatoes", "barg", "88% liked it (18)"),
  ("Lamb kabob", "کباب بره", "21.95", "Marinated lamb sirloin over basmati and saffron rice, with charbroiled tomatoes", "lamb", "89% liked it (29)"),
  ("Chicken sultani", "", "23.95", "A chicken kabob and a koubideh over basmati rice, with charbroiled tomatoes", "sultani", "87% liked it (56)"),
  ("Tenderloin sultani", "", "33.95", "A barg and a koubideh over basmati rice, with charbroiled tomatoes", "tsultani", "91% liked it (24)"),
 ]),
 ("stews", "Persian stews", [
  ("Ghormeh sabzi", "قورمه سبزی", "21.95", "Sauteed fresh herbs simmered with beef sirloin and black-eyed peas or kidney beans, with saffron rice", "ghormeh", "94% liked it (19)"),
  ("Gheimeh", "قیمه", "19.95", "Sirloin and split peas topped with shoestring potatoes, with saffron rice", "gheimeh", "90% liked it (20)"),
  ("Gheimeh bademjan", "قیمه بادمجان", "22.95", "Sirloin and split peas topped with fried eggplant, with saffron rice, salad and bread", None, "100% liked it (5)"),
  ("Fesenjan", "فسنجان", "19.95", "Chicken breast in a sweet-and-sour walnut and pomegranate sauce, with basmati rice", None, None),
 ]),
 ("platters", "Platters and delights", [
  ("Falafel platter", "", "16.95", "Three falafel, hummus, pita and your choice of salad. Vegan-friendly", "falafel-platter", "96% liked it (176)"),
  ("Gyro platter", "", "17.95", "Gyro meat (beef and lamb), tzatziki, hummus, pita and your choice of salad", "gyro-platter", "96% liked it (59)"),
  ("Chicken kabob delight", "", "17.95", "Chicken kabob over lettuce, cucumber, tomato and carrots, with bread and hummus", None, "87% liked it (16)"),
  ("Kabob-e-koubideh delight", "", "22.95", "Two koubideh skewers over tossed salad, with bread and hummus", None, None),
 ]),
 ("wraps", "Wraps", [
  ("Falafel wrap", "", "12.95", "Two falafel, hummus, tabbouleh, lettuce, tomatoes and pickles in warm pita", "falafel-wrap", "96% liked it (140)"),
  ("Gyro wrap", "", "12.95", "Gyro meat, tzatziki, lettuce, tomato, pickles and house dressing", "gyro-wrap", "98% liked it (69)"),
  ("Ground beef kabob wrap", "", "12.95", "Koubideh in toasted pita with lettuce, tomatoes, pickles and house dressing", None, "94% liked it (17)"),
  ("Chicken wrap", "", "12.95", "Grilled chicken kabob with lettuce, tomatoes, pickles and house dressing", None, "100% liked it (7)"),
 ]),
 ("salads", "Salads", [
  ("Shirazi salad", "سالاد شیرازی", "4.95", "Cucumber, tomato and onion with olive oil, lemon and dried mint", None, "96% liked it (33)"),
  ("Tabbouleh salad", "", "4.95", "Crushed wheat, fresh herbs and tomato with lemon and olive oil", None, None),
  ("Tossed salad", "", "4.95", "Lettuce, tomato, cucumber and carrot with house dressing", None, "94% liked it (17)"),
 ]),
 ("dessert", "Dessert", [
  ("Baklava", "", "6.95", "Crispy filo layered with nuts and syrup", None, "95% liked it (42)"),
 ]),
 ("drinks", "Drinks", [
  ("Doogh (yogurt soda)", "دوغ", "3.95", "Carbonated or non-carbonated", None, "92% liked it (14)"),
  ("Iced tea", "", "2.50", "Sweet or unsweet", None, "92% liked it (14)"),
  ("Canned soda", "", "2.50", "", None, "90% liked it (21)"),
  ("Bottled water", "", "1.50", "", None, None),
 ]),
 ("sides", "Sides", [
  ("Basmati rice", "", "5.50", "Topped with saffron rice", "rice", "100% liked it (19)"),
  ("Pita bread", "", "1.25", "", None, "94% liked it (35)"),
  ("Tzatziki sauce (2 oz)", "", "0.35", "", None, "100% liked it (16)"),
  ("House salad dressing (2 oz)", "", "0.35", "", None, "100% liked it (7)"),
 ]),
]
# Most popular: Uber Eats "most liked" order, then top-rated favorites
POPULAR = [("Kabob-e-koubideh", "Customer favorite"), ("Falafel wrap", "Customer favorite"), ("Chicken sultani", "Customer favorite"),
           ("Hummus", ""), ("Ghormeh sabzi", ""), ("Falafel platter", "")]

ITEMS = {i[0]: i for g in MENU for i in g[2]}
e = html.escape

def popular_html():
    out = []
    for name, badge in POPULAR:
        n, fa, price, desc, img, liked = ITEMS[name]
        b = f'<span class="badge">{e(badge)}</span>' if badge else ''
        lk = f'<span class="liked">{e(liked.replace("(", "· ").replace(")", " ratings"))}</span>' if liked and SHOW_LIKED else ''
        out.append(f'''        <a class="pop" href="#item-{slug(n)}">
          <span class="pop-img">{b}<img src="images/{img}.jpg" alt="{e(n)}" width="550" height="440" loading="lazy"></span>
          <span class="pop-row"><span class="pop-name">{e(n)}</span><span class="pop-price">${price}</span></span>
          {lk}
        </a>''')
    return "\n".join(out)

def slug(s): return "".join(c if c.isalnum() else "-" for c in s.lower()).strip("-")

def menu_html():
    cols = [[], []]
    # balance two desktop columns by item count, keeping menu order within each column
    order = [g for g in MENU]
    total = sum(len(g[2]) + 2 for g in order); acc = 0
    for g in order:
        (cols[0] if acc < total / 2 else cols[1]).append(g); acc += len(g[2]) + 2
    out = []
    for col in cols:
        out.append('        <div class="menu-col">')
        for gid, title, items in col:
            out.append(f'          <div class="group" id="{gid}">\n            <h3>{e(title)}</h3>\n            <ul>')
            for n, fa, price, desc, img, liked in items:
                th = f'<img class="thumb" src="images/{img}.jpg" alt="" width="56" height="56" loading="lazy">' if img else ''
                fa_html = f' <span class="fa" lang="fa">{e(fa)}</span>' if fa else ''
                d = f'<span class="desc">{e(desc)}</span>' if desc else ''
                lk = f'<span class="lk">{e(liked)}</span>' if liked and SHOW_LIKED else ''
                out.append(f'              <li id="item-{slug(n)}" class="{"has-thumb" if img else ""}">{th}<div class="row"><div class="top"><span class="name">{e(n)}{fa_html}</span><span class="dots" aria-hidden="true"></span><span class="price">${price}</span></div>{d}{lk}</div></li>')
            out.append('            </ul>\n          </div>')
        out.append('        </div>')
    return "\n".join(out)

chips = "\n".join(f'        <a href="#{gid}">{e(t)}</a>' for gid, t, _ in MENU)

TEMPLATE = open('tools/template.html').read()
page = (TEMPLATE.replace('{{POPULAR}}', popular_html()).replace('{{MENU}}', menu_html()).replace('{{CHIPS}}', chips)
        .replace('{{UBER}}', UBER).replace('{{MAPS}}', MAPS).replace('{{EMBED}}', EMBED).replace('{{TEL}}', TEL))
assert '{{' not in page
open('index.html', 'w').write(page)
print('built', len(page), 'bytes;', sum(len(g[2]) for g in MENU), 'menu items')
