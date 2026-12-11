"""India's registered Geographical Indications as a map layer: data/gi-crafts.json.

    python3 tools/gi.py [world file] [out]      (or --test)

Reads the table on Wikipedia's "List of geographical indications in India" (it mirrors the GI Registry, Chennai),
takes each product's own article for its Wikidata id and point, else the place in its name ("Mysore Silk" ->
Mysore), else its state. Rows whose Wikidata id is already in the world file are left to it. Same row shape as the
world layer: name, lat, lon, country, wikidata (or gi<n>), kind. Runs weekly in GitHub Actions (world-crafts.yml).
"""
import json, re, sys, time, urllib.parse, urllib.request
from datetime import date
from html.parser import HTMLParser

API = 'https://en.wikipedia.org/w/api.php'
PAGE = 'List of geographical indications in India'
UA = {'User-Agent': 'servantsofknowledge-walls-data/1.0 (open data project)'}
CRAFT = [('weaving', r'weav|silk|loom|textile|carpet|rug|durr|shawl|sari|saree|ikat|fabric|cotton|handloom|khadi|pashmina|mekhela|phanek|brocade'),
         ('embroidery', r'embroider|chikan|kasuti|phulkari|batik|block print|print|dye|ajrakh|bandhani|appliqu|kantha|quilt|kalamkari'),
         ('pottery', r'potter|ceramic|porcelain|terracotta|clay|glass|bangle'), ('metal', r'metal|brass|bronze|bell|silver|gold|copper|bidri|dhokra|filigree|jewel|knife|lock|kannadi|mirror'),
         ('wood', r'wood|toy|doll|lacquer|carv|bamboo|cane|mask|inlay'), ('painting', r'paint|pattachitra|chitra|madhubani|warli|pithora|thangka|phad'),
         ('instrument', r'veena|sitar|violin|instrument|drum|tabla|nadaswaram|mridang')]


def get(params, tries=5):
    for attempt in range(tries):
        try:
            q = urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2})
            return json.loads(urllib.request.urlopen(urllib.request.Request(f'{API}?{q}', headers=UA), timeout=60).read())
        except Exception as error:
            print('retry', error, file=sys.stderr); time.sleep(5 * (attempt + 1))
    raise SystemExit('Wikipedia did not answer')


class Tables(HTMLParser):
    """Rows of every wikitable: each cell is (text, first linked title). rowspan cells are repeated down."""
    def __init__(self):
        super().__init__(); self.tables, self.depth, self.cell, self.row, self.span = [], 0, None, None, {}
    def handle_starttag(self, tag, at):
        at = dict(at)
        if tag == 'table' and 'wikitable' in (at.get('class') or ''):
            self.tables.append([]); self.depth, self.span = 1, {}
        elif tag == 'table' and self.depth: self.depth += 1
        elif self.depth == 1 and tag == 'tr': self.row = []
        elif self.depth == 1 and tag in ('td', 'th') and self.row is not None:
            self.cell = ['', None, tag == 'th', int(re.sub(r'\D', '', at.get('rowspan') or '') or 1)]
        elif self.cell is not None and tag == 'a' and self.cell[1] is None and (at.get('href') or '').startswith('/wiki/') and ':' not in at['href'][6:]:
            self.cell[1] = urllib.parse.unquote(at['href'][6:].split('#')[0]).replace('_', ' ')
        elif self.cell is not None and tag == 'sup': self.cell.append('sup')
    def handle_endtag(self, tag):
        if tag == 'table' and self.depth: self.depth -= 1
        elif self.cell is not None and tag == 'sup' and self.cell[-1] == 'sup': self.cell.pop()
        elif self.depth == 1 and tag in ('td', 'th') and self.cell is not None:
            while len(self.row) in self.span: self.fill()
            text, title, head, rows = self.cell[:4]
            if rows > 1: self.span[len(self.row)] = [(re.sub(r'\s+', ' ', text).strip(), title, head), rows - 1]
            self.row.append((re.sub(r'\s+', ' ', text).strip(), title, head)); self.cell = None
        elif self.depth == 1 and tag == 'tr' and self.row is not None:
            while len(self.row) in self.span: self.fill()
            if self.row: self.tables[-1].append(self.row)
            self.row = None
    def fill(self):
        i = len(self.row); c, n = self.span[i]; self.row.append(c)
        if n > 1: self.span[i][1] = n - 1
        else: del self.span[i]
    def handle_data(self, data):
        if self.cell is not None and self.cell[-1] != 'sup': self.cell[0] += data


def rows_of(html):
    """(name, article, type, state) for every GI row, whatever the column order."""
    p = Tables(); p.feed(html); out = []
    for table in p.tables:
        head = next((r for r in table if all(c[2] for c in r)), None)
        if not head: continue
        names = [c[0].lower() for c in head]
        col = lambda pat: next((i for i, n in enumerate(names) if re.search(pat, n)), None)
        ni, ti, si = col(r'geographical indication|property|product|goods|^name|item'), col(r'type|class|categor|goods'), col(r'state|region|territor')
        if ni is None or si is None: continue
        if ti == ni: ti = None
        for r in table:
            if r is head or len(r) <= max(ni, si) or all(c[2] for c in r): continue
            name = re.sub(r'\s*\[.*?\]', '', r[ni][0]).strip(' *†')
            if name and not re.fullmatch(r'[\d.]+', name):
                out.append((name, r[ni][1], r[ti][0] if ti is not None and ti < len(r) else '', re.sub(r'\s*\[.*?\]', '', r[si][0])))
    return out


def lookup(titles):
    """title -> (qid, lat, lon) for every title that resolves; follows redirects."""
    found, titles = {}, sorted({t for t in titles if t})
    for i in range(0, len(titles), 50):
        batch = titles[i:i + 50]
        j = get({'action': 'query', 'prop': 'coordinates|pageprops', 'ppprop': 'wikibase_item', 'titles': '|'.join(batch), 'redirects': 1, 'colimit': 'max'})['query']
        back = {}
        for m in j.get('normalized', []) + j.get('redirects', []):
            back.setdefault(m['to'], []).append(m['from'])
        for page in j.get('pages', []):
            if page.get('missing'): continue
            c = (page.get('coordinates') or [{}])[0]
            hit = (page.get('pageprops', {}).get('wikibase_item'), c.get('lat'), c.get('lon'))
            names = [page['title']]
            while names:
                n = names.pop(); found[n] = hit; names += back.pop(n, [])
        time.sleep(0.5)
    return found


def prefixes(name):
    """Place-name guesses from a product name, longest first: 'Banaras Brocades and Sarees' -> 'Banaras Brocades', 'Banaras'."""
    words = re.sub(r'\(.*?\)', '', name).replace('’', "'").split()
    words = [w for w in words if not re.fullmatch(r"(?i)of|the|and|&|-", w)] if len(words) > 1 else words
    return [re.sub(r"'s?$", '', ' '.join(words[:n]).strip(' ,')) for n in range(len(words) - 1, 0, -1)]


def kind_of(name, gi_type):
    t = gi_type.lower()
    if re.search(r'agri|food|fruit|spice|tea|rice|beverage', t): return 'food'
    k = next((k for k, pat in CRAFT if re.search(pat, name, re.I)), None)
    return k or ('craft' if re.search(r'handicraft|textile|craft', t) or not t else 'made')


def main(world, out):
    html = get({'action': 'parse', 'page': PAGE, 'prop': 'text', 'redirects': 1})['parse']['text']
    rows = rows_of(html)
    assert len(rows) > 300, f'only {len(rows)} GI rows: the page layout changed, refusing to overwrite'
    states = {r[3] for r in rows}
    tried = {r[1] or r[0] for r in rows} | {p for r in rows for p in prefixes(r[0])} | states
    found = lookup(tried)
    try:
        have = {w[4] for w in json.load(open(world)).get('crafts', [])}
    except (OSError, ValueError):
        have = set()
    seen, out_rows, lost = set(), [], 0
    for n, (name, article, gi_type, state) in enumerate(rows):
        own = found.get(article or name, (None, None, None))
        qid = own[0] if own[0] and not re.search(r'(?i)^list of|geographical indication', article or '') else None
        point = next((found[t][1:] for t in ([article or name] + prefixes(name) + [state]) if t in found and found[t][1] is not None), None)
        key = qid or f'gi{n + 1}'
        if not point: lost += 1; continue
        if key in seen or key in have: continue
        seen.add(key)
        out_rows.append([name, round(point[0], 4), round(point[1], 4), 'India', key, kind_of(name, gi_type)])
    json.dump({'source': 'GI Registry of India via Wikipedia (CC BY-SA), points from Wikipedia and Wikidata', 'retrieved': date.today().isoformat(), 'count': len(out_rows),
               'fields': ['name', 'lat', 'lon', 'country', 'wikidata', 'kind'], 'crafts': out_rows}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'GI rows,', len(out_rows), 'on the map,', lost, 'without a point,', len(rows) - len(out_rows) - lost, 'already in the world layer or repeated')


if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:  # self-check of the offline parts
        html = '''<table class="wikitable"><tr><th>S.No</th><th>Geographical Indication</th><th>Type</th><th>State</th></tr>
        <tr><td>1</td><td><a href="/wiki/Mysore_silk">Mysore Silk</a><sup>[3]</sup></td><td>Handicraft</td><td rowspan="2">Karnataka</td></tr>
        <tr><td>2</td><td>Coorg Orange</td><td>Agricultural</td></tr></table>'''
        assert rows_of(html) == [('Mysore Silk', 'Mysore silk', 'Handicraft', 'Karnataka'), ('Coorg Orange', None, 'Agricultural', 'Karnataka')], rows_of(html)
        assert prefixes('Banaras Brocades and Sarees') == ['Banaras Brocades', 'Banaras'] and prefixes('Kullu Shawl') == ['Kullu']
        assert kind_of('Mysore Silk', 'Handicraft') == 'weaving' and kind_of('Coorg Orange', 'Agricultural') == 'food' and kind_of('Channapatna Toys and Dolls', 'Handicraft') == 'wood'
        print('ok')
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else 'data/world-crafts.json', sys.argv[2] if len(sys.argv) > 2 else 'data/gi-crafts.json')
