"""Generate phone-only layout rules for a page template.

The desktop design is never touched: every rule is scoped to html.dc-phone
(set by stage.js below 760px) and keyed to a data-m attribute added to the
element. Rules reflow grids, wrap rows, shrink oversized padding, widths and
type, and lift absolutely placed blocks into the normal flow."""
import re
from html.parser import HTMLParser

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr',
        'path', 'circle', 'rect', 'line', 'polyline', 'polygon', 'ellipse', 'stop', 'use'}


class Tree(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.text = text
        self.lines = [0]
        for m in re.finditer('\n', text):
            self.lines.append(m.end())
        self.nodes = []
        self.stack = []
        self.feed(text)

    def off(self):
        l, c = self.getpos()
        return self.lines[l - 1] + c

    def handle_starttag(self, tag, attrs):
        n = dict(tag=tag, attrs=dict(attrs), start=self.off(), parent=self.stack[-1] if self.stack else None, kids=[])
        n['raw'] = self.get_starttag_text()
        idx = len(self.nodes)
        self.nodes.append(n)
        if n['parent'] is not None:
            self.nodes[n['parent']]['kids'].append(idx)
        if tag not in VOID and not n['raw'].endswith('/>'):
            self.stack.append(idx)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.stack and self.nodes[self.stack[-1]]['start'] == self.off():
            self.stack.pop()

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.nodes[self.stack[i]]['tag'] == tag:
                end = self.text.index('>', self.off()) + 1
                for j in self.stack[i:]:
                    self.nodes[j]['end'] = end
                del self.stack[i:]
                break


def css(style):
    d = {}
    for part in style.split(';'):
        if ':' in part:
            k, v = part.split(':', 1)
            d[k.strip().lower()] = v.strip()
    return d


def px(v):
    m = re.fullmatch(r'(-?\d+(?:\.\d+)?)px', v.strip()) if v else None
    return float(m.group(1)) if m else None


def tracks(v):
    v = re.sub(r'repeat\((\d+),\s*((?:[^()]|\([^()]*\))+)\)', lambda m: ' '.join([m.group(2).strip()] * int(m.group(1))), v)
    out, depth, cur = [], 0, ''
    for ch in v:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if ch == ' ' and depth == 0:
            if cur:
                out.append(cur)
            cur = ''
        else:
            cur += ch
    if cur:
        out.append(cur)
    return out


def real_kids(tree, i):
    """Children as rendered: look through sc-if / sc-for wrappers."""
    res = []
    for k in tree.nodes[i]['kids']:
        if tree.nodes[k]['tag'] in ('sc-if', 'sc-for'):
            res.extend(real_kids(tree, k))
        else:
            res.append(k)
    return res


def scale_font(v):
    if v >= 56:
        return max(34, round(v * 0.56))
    if v >= 36:
        return max(26, round(v * 0.68))
    if v >= 26:
        return round(v * 0.82)
    return None


def pad_list(v):
    parts = v.split()
    if len(parts) == 1:
        parts = parts * 4
    elif len(parts) == 2:
        parts = parts * 2
    elif len(parts) == 3:
        parts = [parts[0], parts[1], parts[2], parts[1]]
    return parts


def rules_for(tree, i, page):
    n = tree.nodes[i]
    st = css(n['attrs'].get('style') or '')
    r = {}
    tag = n['tag']
    pos = st.get('position')
    # root page box
    if 'dc-page' in (n['attrs'].get('class') or ''):
        return {'width': '100%', 'min-height': '0', 'height': 'auto'}
    disp = st.get('display', '')
    kids = real_kids(tree, i)
    if 'grid' in disp and 'grid-template-columns' in st:
        tr = tracks(st['grid-template-columns'])
        kid_styles = [css(tree.nodes[k]['attrs'].get('style') or '') for k in kids]
        spans = [ks.get('grid-column', '') for ks in kid_styles]
        small_fixed = any(px(t) is not None and px(t) <= 96 for t in tr) or 'auto' in tr
        all_media = kids and all(tree.nodes[k]['tag'] in ('img', 'figure', 'picture', 'video') or
                                 (tree.nodes[k]['tag'] == 'div' and 'aspect-ratio' in (tree.nodes[k]['attrs'].get('style') or ''))
                                 for k in kids)
        if any('span' in s for s in spans):
            r['grid-template-columns'] = 'repeat(2, minmax(0, 1fr))'
            if 'grid-auto-rows' in st and px(st['grid-auto-rows']):
                r['grid-auto-rows'] = '%dpx' % round(px(st['grid-auto-rows']) * 0.62)
            for k, s in zip(kids, spans):
                m = re.search(r'span\s+(\d+)', s)
                if m:
                    span = int(m.group(1))
                    KID[k] = dict(KID.get(k, {}), **{'grid-column': 'span %d' % (2 if span >= 3 else 1)})
        elif small_fixed and len(tr) <= 3:
            pass  # icon/label/arrow rows stay as they are
        elif len(tr) >= 3 and all_media:
            r['grid-template-columns'] = 'repeat(2, minmax(0, 1fr))'
        elif len(tr) >= 2:
            r['grid-template-columns'] = 'minmax(0, 1fr)'
        g = px(st.get('gap', '')) or px(st.get('column-gap', ''))
        if g and g > 20:
            r['gap'] = '20px'
    if disp.startswith('flex') or disp == 'inline-flex':
        if st.get('flex-direction', 'row').startswith('row') and len(kids) >= 2:
            r['flex-wrap'] = 'wrap'
            for k in kids:
                kst = css(tree.nodes[k]['attrs'].get('style') or '')
                if re.fullmatch(r'[\d.]+\s+[\d.]+\s+0(px|%)?', kst.get('flex', '').strip()):
                    media = tree.nodes[k]['tag'] in ('figure', 'img', 'picture')
                    KID[k] = dict(KID.get(k, {}), flex='1 1 %s' % ('calc(50% - 8px)' if media else '100%'))
        g = px(st.get('gap', ''))
        if g and g > 20:
            r['gap'] = '%dpx' % max(12, round(g * 0.6))
    # padding
    for key in ('padding', 'padding-left', 'padding-right', 'padding-top', 'padding-bottom'):
        if key not in st:
            continue
        if key == 'padding':
            parts = pad_list(st[key])
            vals = [px(p) for p in parts]
            if any(v is not None and v > 24 for v in vals):
                t, rr, b, l = [(v if v is not None else 0) for v in vals]
                t = min(t, 56) if t > 56 else t
                b = min(b, 56) if b > 56 else b
                rr = 20 if rr > 24 else rr
                l = 20 if l > 24 else l
                r['padding'] = '%dpx %dpx %dpx %dpx' % (t, rr, b, l)
        else:
            v = px(st[key])
            if v and v > 24:
                r[key] = '20px' if key in ('padding-left', 'padding-right') else '%dpx' % min(v, 56)
    mw = px(st.get('max-width', ''))
    if mw and mw >= 900 and 'auto' in st.get('margin', ''):
        hp = pad_list(st.get('padding', '0'))
        if not any((px(v) or 0) > 0 for v in (hp[1], hp[3])):
            r['padding-left'] = '20px'
            r['padding-right'] = '20px'
            r['box-sizing'] = 'border-box'
    cols = st.get('columns', '') or st.get('column-count', '')
    if re.fullmatch(r'\d+', cols.strip()) and int(cols) >= 3:
        r['columns'] = '2'
        r['column-gap'] = '20px'
    for key in ('margin-left', 'margin-right'):
        v = px(st.get(key, ''))
        if v and v > 40:
            r[key] = '0'
    # widths
    for key in ('width', 'min-width', 'max-width', 'flex-basis'):
        v = px(st.get(key, ''))
        if v and v > 340:
            r[key] = {'width': '100%', 'min-width': '0', 'max-width': '100%', 'flex-basis': 'auto'}[key]
    fx = st.get('flex', '')
    m = re.match(r'(\d+)\s+(\d+)\s+(\d+)px', fx)
    if m and int(m.group(3)) > 340:
        r['flex'] = '1 1 100%'
    h = px(st.get('height', ''))
    if h and h > 360 and tag in ('img', 'video', 'iframe', 'div', 'figure', 'a'):
        r['height'] = '%dpx' % round(h * 0.55)
    # type
    fs = px(st.get('font-size', ''))
    if fs:
        nf = scale_font(fs)
        if nf:
            r['font-size'] = '%dpx' % nf
            lh = st.get('line-height')
            if lh and px(lh):
                r['line-height'] = '%.2f' % (px(lh) / fs)
    # blocks placed absolutely on the page itself join the normal flow
    par = n['parent']
    while par is not None and tree.nodes[par]['tag'] in ('sc-if', 'sc-for'):
        par = tree.nodes[par]['parent']
    if pos == 'absolute' and par is not None and 'dc-page' in (tree.nodes[par]['attrs'].get('class') or '') \
            and not st.get('inset', '').startswith('0'):
        r.update({'position': 'relative', 'left': 'auto', 'top': 'auto', 'right': 'auto', 'bottom': 'auto',
                  'margin-left': '20px', 'margin-right': '20px', 'width': 'auto'})
    elif pos == 'absolute':
        left, top = px(st.get('left', '')), px(st.get('top', ''))
        right = px(st.get('right', ''))
        w = px(st.get('width', ''))
        if (left is not None and left > 300) or (w and w > 340) or (right is not None and right > 300):
            r.update({'position': 'relative', 'left': 'auto', 'top': 'auto', 'right': 'auto', 'bottom': 'auto'})
    return r


KID = {}


def transform(body, page, overrides=None):
    """Return (body with data-m attributes, css text)."""
    global KID
    KID = {}
    tree = Tree(body)
    rules = {}
    for i, n in enumerate(tree.nodes):
        if n['tag'] in ('sc-if', 'sc-for', 'svg') or tree_in_svg(tree, i) or kept(tree, i):
            continue
        r = rules_for(tree, i, page)
        if r:
            rules[i] = r
    for k, v in KID.items():
        rules[k] = dict(rules.get(k, {}), **v)
    inserts = []
    out_css = []
    for i, r in sorted(rules.items()):
        n = tree.nodes[i]
        key = 'm%d' % i
        inserts.append((n['start'] + 1 + len(n['tag']), ' data-m="%s"' % key))
        decl = ';'.join('%s:%s !important' % (k, v) for k, v in r.items())
        out_css.append('html.dc-phone [data-m="%s"]{%s}' % (key, decl))
    for off, txt in sorted(inserts, reverse=True):
        body = body[:off] + txt + body[off:]
    return body, '\n'.join(out_css)


def tree_in_svg(tree, i):
    p = tree.nodes[i]['parent']
    while p is not None:
        if tree.nodes[p]['tag'] == 'svg':
            return True
        p = tree.nodes[p]['parent']
    return False


def kept(tree, i):
    p = i
    while p is not None:
        if 'm-keep' in (tree.nodes[p]['attrs'].get('class') or ''):
            return True
        p = tree.nodes[p]['parent']
    return False
