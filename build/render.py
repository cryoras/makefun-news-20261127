#!/usr/bin/env python3
"""An early-edition world-news engraving, drawn locally with Pillow.

All coordinates belong to this composition; no downloaded art or assets.
Read FACTS.md before changing any caption, date, or quantitative mark.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HOME = Path(__file__).resolve().parents[1]
SCALE = 2
CREAM = (247, 243, 234)
BLACK = (23, 23, 21)
ACCENT = (173, 38, 43)
MUTED = (107, 100, 88)
HAIR = (211, 204, 189)
FONT_DIR = Path('/usr/share/fonts/truetype/liberation')
FACES = {'display': 'LiberationSerif-Bold.ttf',
         'body': 'LiberationSans-Regular.ttf',
         'label': 'LiberationSans-Bold.ttf',
         'italic': 'LiberationSerif-Italic.ttf'}


class Press:
    """Logical points make antialiasing independent of editorial geometry."""
    def __init__(self):
        self.sheet = Image.new('RGB', (1024 * SCALE, 1024 * SCALE), CREAM)
        self.pen = ImageDraw.Draw(self.sheet)
        self.typefaces = {}
        self.text_boxes = []

    def face(self, kind, size):
        key = (kind, size)
        if key not in self.typefaces:
            self.typefaces[key] = ImageFont.truetype(str(FONT_DIR / FACES[kind]), size * SCALE)
        return self.typefaces[key]

    @staticmethod
    def points(coords):
        return [(round(x * SCALE), round(y * SCALE)) for x, y in coords]

    def line(self, coords, color=BLACK, weight=1):
        self.pen.line(self.points(coords), fill=color, width=round(weight * SCALE), joint='curve')

    def polygon(self, coords, color=BLACK):
        self.pen.polygon(self.points(coords), fill=color)

    def rectangle(self, box, color=BLACK, outline=None, weight=1):
        self.pen.rectangle(tuple(round(v * SCALE) for v in box), fill=color,
                           outline=outline, width=round(weight * SCALE))

    def ellipse(self, box, color=None, outline=BLACK, weight=1):
        self.pen.ellipse(tuple(round(v * SCALE) for v in box), fill=color,
                         outline=outline, width=round(weight * SCALE))

    def arc(self, box, start, end, color=BLACK, weight=1):
        self.pen.arc(tuple(round(v * SCALE) for v in box), start, end,
                     fill=color, width=round(weight * SCALE))

    def text(self, x, y, content, size=16, kind='body', color=BLACK,
             width=None, anchor='lt', backing=False):
        face = self.face(kind, size)
        pos = (round(x * SCALE), round(y * SCALE))
        bounds = self.pen.textbbox(pos, content, font=face, anchor=anchor)
        if width is not None:
            assert self.pen.textlength(content, font=face) <= width * SCALE, content
        assert min(bounds[:2]) >= 0 and max(bounds[2:]) <= 1024 * SCALE, content
        if backing:
            self.pen.rectangle((bounds[0]-5, bounds[1]-3, bounds[2]+5, bounds[3]+3), fill=CREAM)
        self.pen.text(pos, content, font=face, anchor=anchor, fill=color)
        self.text_boxes.append((content, tuple(v / SCALE for v in bounds)))

    def badge(self, x, y, number, radius=11):
        self.ellipse((x-radius, y-radius, x+radius, y+radius), ACCENT, CREAM)
        self.text(x, y, str(number), 14, 'label', CREAM, anchor='mm')

    def heading(self, x, y, lines, size, width):
        for offset, line in enumerate(lines):
            self.text(x, y + offset * (size + 1), line, size, 'display', width=width)


# Coarse coastlines authored for this map, in geographic degrees.
# Borders are intentionally omitted: the map locates reporting, not claims.
LAND = [
    [(-169,65),(-161,70),(-144,70),(-136,68),(-128,71),(-115,69),
     (-104,73),(-94,72),(-88,68),(-82,68),(-76,63),(-68,61),
     (-61,55),(-54,52),(-58,48),(-64,45),(-69,46),(-72,42),
     (-76,37),(-79,33),(-80,26),(-83,25),(-84,30),(-90,29),
     (-95,24),(-97,22),(-94,18),(-89,16),(-86,16),(-83,11),
     (-78,9),(-80,7),(-85,10),(-91,14),(-101,18),(-107,24),
     (-112,29),(-116,29),(-114,24),(-110,23),(-115,32),(-121,36),
     (-124,43),(-129,50),(-135,56),(-147,60),(-157,57),(-164,59)],
    [(-80,9),(-74,12),(-67,10),(-60,9),(-54,4),(-49,0),(-44,-2),
     (-37,-5),(-35,-10),(-39,-17),(-40,-22),(-47,-26),(-51,-32),
     (-58,-38),(-63,-42),(-67,-48),(-68,-54),(-73,-51),(-75,-43),
     (-73,-35),(-71,-27),(-70,-19),(-76,-12),(-81,-4),(-81,3)],
    [(-53,60),(-38,62),(-20,76),(-37,82),(-57,76)],
    [(-17,30),(-5,36),(12,37),(33,31),(43,12),(51,11),(43,-10),
     (32,-28),(19,-35),(12,-19),(9,1),(-7,5),(-17,16)],
    [(-10,36),(-9,43),(-1,48),(8,54),(5,61),(20,71),(31,70),(28,60),
     (45,67),(71,72),(106,77),(139,71),(176,65),(161,55),(144,49),
     (131,42),(121,27),(109,20),(106,7),(99,11),(92,23),(81,9),
     (72,22),(61,26),(55,16),(45,13),(36,30),(35,36),(28,41),
     (25,37),(20,40),(16,45),(13,42),(8,44),(2,42)],
    [(113,-23),(126,-14),(138,-12),(145,-18),(154,-28),(148,-39),
     (134,-35),(119,-35)],
    [(130,32),(137,36),(142,45),(145,44),(140,35),(133,31)],
    [(-8,50),(-6,57),(-3,59),(1,52)],
    [(45,-13),(50,-16),(47,-26),(43,-23)],
    [(96,5),(104,-5),(107,-6),(102,1)],
    [(108,-6),(120,-8),(127,-8),(117,-6)],
    [(109,6),(119,6),(117,-4),(111,-2)],
    [(131,-3),(148,-4),(151,-10),(140,-8)],
    [(166,-46),(173,-40),(178,-36),(176,-42),(170,-47)]
]


def atlas(p):
    left, top, right, bottom = 38, 172, 986, 344

    def project(lon, lat):
        return left + (lon + 180) * (right-left)/360, top + (83-lat)*(bottom-top)/143

    p.rectangle((left, top, right, bottom), (241, 236, 224), HAIR)
    for longitude in range(-150, 181, 30):
        xx, _ = project(longitude, 0)
        p.line([(xx, top), (xx, bottom)], HAIR)
    for latitude in [-30, 0, 30, 60]:
        _, yy = project(0, latitude)
        p.line([(left, yy), (right, yy)], HAIR)
    for coast in LAND:
        p.polygon([project(lon, lat) for lon, lat in coast])
    for text, x, y in [('PACIFIC', 132, 281), ('ATLANTIC', 410, 294),
                       ('INDIAN OCEAN', 782, 320)]:
        p.text(x, y, text, 12, 'italic', MUTED, anchor='mm', backing=True)
    locations = [
        (1, 56.4, 26.6, 702, 278, 'HORMUZ', 720, 272),
        (2, 29.5, 1.6, 545, 317, 'DR CONGO', 560, 312),
        (3, 139.7, 35.7, 916, 218, 'TOKYO', 930, 212),
        (4, 47.9, 29.3, 580, 258, 'KUWAIT', 515, 251),
        (5, -0.1, 51.5, 474, 193, 'UK', 489, 186),
        (6, -76.6, 39.3, 279, 216, 'US EAST COAST', 203, 192),
    ]
    for n, lon, lat, bx, by, name, tx, ty in locations:
        xx, yy = project(lon, lat)
        p.line([(xx, yy), (bx, by)], ACCENT, 1.5)
        p.ellipse((xx-3, yy-3, xx+3, yy+3), ACCENT, CREAM)
        p.badge(bx, by, n)
        p.text(tx, ty, name, 10, 'label', backing=True)
    p.text(38, 353, 'Sketch map — not to scale', 11, 'italic', MUTED)
    p.text(986, 353, 'Numbers locate the stories below', 11, 'body', MUTED, anchor='rt')


def shipping_lane(p):
    """An oil carrier in a narrow channel; no unverified strike depicted."""
    p.text(785, 409, 'HORMUZ · OIL SUPPLY ROUTE', 12, 'label', MUTED, anchor='mt')
    p.polygon([(574,436),(606,424),(652,426),(682,438),(765,441),
               (801,432),(859,437),(904,429),(983,433),(983,439),
               (902,437),(862,445),(799,440),(765,449),(676,447),(649,434),(605,433)], HAIR)
    # Bridge, funnel, manifold, deck rail, and broad loaded hull.
    p.polygon([(592,482),(958,482),(943,512),(622,512),(606,500)])
    p.line([(602,488),(949,488)], ACCENT, 4)
    p.rectangle((619,453,657,481))
    p.rectangle((614,452,661,460))
    for x in range(621, 654, 8):
        p.rectangle((x,455,x+4,458), CREAM)
    p.line([(633,451),(633,438),(645,438)], weight=2)
    p.rectangle((670,460,681,482))
    p.rectangle((670,459,681,464), ACCENT)
    for x in range(710, 925, 37):
        p.line([(x,481),(x,469),(x+22,469),(x+22,481)], weight=2)
        p.line([(x+3,474),(x+19,474)], MUTED)
    for x in range(638, 932, 13):
        p.line([(x,503),(x+5,497)], MUTED)
    for y, dx in [(520,0),(529,16),(538,-8)]:
        p.line([(596+dx,y),(646+dx,y-2),(707+dx,y+1),(772+dx,y-1),
                (844+dx,y+2),(946+dx,y)], BLACK)
    p.polygon([(579,551),(629,544),(689,551),(747,546),(822,552),
               (889,546),(984,550),(984,557),(579,557)], HAIR)


def treatment_scene(p):
    # Isolation tent and masked worker, an editorial health engraving.
    p.polygon([(120,668),(134,626),(193,611),(249,636),(263,668)], HAIR)
    p.line([(120,668),(134,626),(193,611),(249,636),(263,668),(120,668)], weight=2)
    p.line([(193,612),(190,667)], MUTED)
    p.rectangle((159,641,180,668), CREAM, BLACK)
    p.text(209,643,'ISOLATION',8,'label',anchor='mm')
    p.ellipse((60,610,96,645), CREAM, BLACK, 2)
    p.rectangle((67,621,91,631), HAIR, BLACK)
    p.line([(65,633),(92,633)], MUTED)
    p.polygon([(61,640),(95,640),(111,670),(45,670)], CREAM)
    p.line([(45,670),(55,644),(66,640),(89,640),(100,646),(111,670)], weight=2)
    p.line([(78,644),(78,669)], MUTED)
    p.text(287,614,'12,021',31,'display',ACCENT)
    p.text(287,646,'confirmed cases',13)
    p.text(287,664,'5,904 deaths',13,'label',ACCENT)


def inflation_comparison(p):
    # Two bars share a zero baseline. No invented trend or forecast.
    x, base, scale = 692, 671, 17
    p.line([(x,base),(962,base)], MUTED)
    for offset, value, caption, color in [(0,2,'BOJ target',MUTED),(140,2.9,'Tokyo core',ACCENT)]:
        bx = x + offset
        p.rectangle((bx,base-value*scale,bx+102,base), color)
        p.text(bx+51,base-value*scale-5,f'{value:g}%',20,'display',color,anchor='mb')
        p.text(bx+51,base+6,caption,12,'label',anchor='mt')
    p.text(546,624,'CPI',24,'display')
    p.text(546,651,'YEAR ON YEAR',10,'label',MUTED)


def radar(p, x, y):
    p.line([(x+30,y+37),(x+47,y+12),(x+64,y+37)], weight=2)
    p.line([(x+47,y+12),(x+66,y+2)], weight=2)
    p.arc((x+47,y-16,x+88,y+19),20,160,BLACK,3)
    p.line([(x+51,y+11),(x+85,y+11)], weight=2)
    p.line([(x+30,y+38),(x+125,y+38)], weight=2)
    p.rectangle((x+97,y+18,x+138,y+37), HAIR, BLACK)
    p.line([(x+106,y+18),(x+106,y+3)], weight=2)
    p.arc((x+79,y+1,x+133,y+29),220,315,ACCENT,2)
    p.arc((x+70,y,x+142,y+40),230,313,ACCENT)
    p.text(x+165,y+10,'AIR-DEFENCE',10,'label',MUTED)
    p.text(x+165,y+25,'SITE',10,'label',MUTED)


def terminal(p, x, y):
    p.rectangle((x,y,x+120,y+15), BLACK)
    p.text(x+60,y+8,'UK ARRIVALS',9,'label',CREAM,anchor='mm')
    p.line([(x+5,y+16),(x+5,y+43),(x+115,y+43),(x+115,y+16)], weight=2)
    p.line([(x+50,y+17),(x+50,y+42)], HAIR)
    p.rectangle((x+73,y+24,x+85,y+38),ACCENT)
    p.line([(x+77,y+24),(x+77,y+20),(x+82,y+20),(x+82,y+24)], weight=1)
    p.ellipse((x+73,y+38,x+76,y+41),BLACK)
    p.ellipse((x+82,y+38,x+85,y+41),BLACK)
    p.line([(x+145,y+12),(x+193,y+12)], ACCENT,3)
    p.polygon([(x+193,y+12),(x+184,y+7),(x+184,y+17)],ACCENT)
    p.line([(x+193,y+31),(x+145,y+31)], BLACK,3)
    p.polygon([(x+145,y+31),(x+154,y+26),(x+154,y+36)])
    p.text(x+210,y+6,'IN',9,'label',ACCENT)
    p.text(x+210,y+26,'OUT',9,'label')


def storm(p, x, y):
    # Rain, a wind-bent tree, and distribution lines in a flooded street.
    for dx in range(10,265,17):
        p.line([(x+dx,y),(x+dx-6,y+12)], MUTED)
    for dx in [40,130]:
        p.line([(x+dx,y+7),(x+dx+3,y+42)], weight=3)
        p.line([(x+dx-17,y+12),(x+dx+17,y+12)], weight=2)
    p.line([(x+23,y+13),(x+79,y+23),(x+147,y+13)], weight=2)
    p.line([(x+190,y+40),(x+184,y+18),(x+169,y+11)], weight=3)
    p.line([(x+183,y+22),(x+204,y+13),(x+220,y+15)], weight=2)
    p.line([(x+184,y+24),(x+165,y+20),(x+158,y+14)], weight=2)
    for dy in [35,40]:
        p.line([(x+8,y+dy),(x+78,y+dy-2),(x+150,y+dy+1),(x+270,y+dy-1)], ACCENT)


def print_page():
    p = Press()
    p.text(38,20,'THE DAILY PICTURE',11,'label')
    p.text(986,20,'EARLY EDITION · 02:25 UTC',11,'label',ACCENT,anchor='rt')
    p.text(512,43,'THE WORLD IN ONE DAY',47,'display',anchor='mt')
    p.text(512,94,'27 NOVEMBER 2026',36,'display',ACCENT,anchor='mt')
    p.text(512,135,'WORLD NEWS — FRIDAY 27 NOVEMBER 2026',13,'label',anchor='mt')
    p.line([(38,155),(986,155)],weight=3)
    p.text(38,160,'THE DAY ON THE MAP',9,'label',ACCENT)
    atlas(p)

    p.line([(38,378),(986,378)],weight=3)
    p.badge(51,398,1,13)
    p.text(74,390,'ENERGY / GULF',12,'label',ACCENT)
    p.text(986,390,'REUTERS / BLOOMBERG · FRI 27 NOV',11,'label',anchor='rt')
    p.heading(38,417,['Gulf attacks keep','oil on edge'],43,510)
    p.text(38,511,'Brent near month’s high; oil heads for',17,width=510)
    p.text(38,534,'its first weekly gain this month.',17,width=510)
    p.text(38,559,'ATTACKS REPORTED THU 26 NOV',11,'label',ACCENT)
    shipping_lane(p)

    p.line([(38,582),(986,582)],weight=1)
    p.line([(512,594),(512,773)],HAIR)
    p.badge(49,601,2)
    p.text(69,594,'HEALTH / DR CONGO',12,'label',ACCENT)
    p.badge(539,601,3)
    p.text(559,594,'ECONOMY / JAPAN',12,'label',ACCENT)
    treatment_scene(p)
    inflation_comparison(p)
    p.heading(38,693,['Congo Ebola cases','top 12,000'],30,455)
    p.text(38,757,'Fighting disrupts containment.',15,width=455)
    p.heading(528,697,['Tokyo core inflation: 2.9%'],29,458)
    p.text(528,737,'November prices excluding fresh food;',15,width=458)
    p.text(528,757,'new data add to pressure on the BOJ.',15,width=458)
    p.text(38,780,'AP / REUTERS · REPORTED THU 26 NOV',10,'label',ACCENT)
    p.text(528,780,'REUTERS / BLOOMBERG · RELEASED FRI 27 NOV',10,'label',ACCENT)

    p.line([(38,801),(986,801)],weight=2)
    for x in [348,674]:
        p.line([(x,814),(x,961)],HAIR)
    small = [
        (38,4,'SECURITY / KUWAIT',['Two Italians killed','in Kuwait'],
         ['Italy and Kuwait blame Iran;', 'Tehran denies involvement.'],'BBC / REUTERS'),
        (365,5,'SOCIETY / UK',['Net migration','falls to 77,000'],
         ['Provisional annual estimate;', 'year ending June 2026.'],'BBC / REUTERS / ONS'),
        (691,6,'WEATHER / USA',['Storm darkens','US holiday'],
         ['East Coast flooding, outages', 'and disrupted holiday flights.'],'AP / REUTERS')
    ]
    for x,n,section,head,deck,source in small:
        p.badge(x+10,821,n)
        p.text(x+28,814,section,11,'label',ACCENT)
        p.heading(x,839,head,27,295)
        for i,line in enumerate(deck):
            p.text(x,899+i*17,line,14,width=295)
        p.text(x,979,source+' · REPORTED THU 26 NOV',9,'label',ACCENT,width=295)
    radar(p,42,932)
    terminal(p,371,932)
    storm(p,696,932)
    p.line([(38,990),(986,990)],weight=2)
    p.text(512,997,'Six stories from Friday 27 November 2026 · Compiled from wire reports',12,'body',anchor='mt')
    p.text(512,1013,'Sources: Reuters, AP, BBC, Bloomberg, ONS — 26–27 Nov 2026',9,'label',MUTED,anchor='mt')
    final = p.sheet.resize((1024,1024),Image.Resampling.LANCZOS)
    final.save(HOME / 'entry.png',format='PNG',optimize=True,compress_level=9)
    assert (HOME / 'entry.png').stat().st_size <= 1048576
    print(f'Wrote entry.png: {len(p.text_boxes)} checked text bounds; 1024 × 1024')


if __name__ == '__main__':
    print_page()
