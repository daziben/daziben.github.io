#!/usr/bin/env python3
"""站点自检：链接完整性、锚点有效性、每页唯一 H1、图片 alt、title/description 唯一性。
用法：python3 tools/check.py"""
import html.parser
import os
import re
import sys
from urllib.parse import urldefrag, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['index.html', 'solutions.html', 'cases.html', 'docs.html', 'about.html', 'contact.html']


class Collector(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.imgs = []
        self.h1 = 0
        self.h_counts = {}
        self.title = ''
        self.desc = ''
        self._text_for = None
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.add(a['id'])
        if tag == 'a' and a.get('href'):
            self.links.append(a['href'])
        if tag == 'img':
            self.imgs.append(a)
        if tag == 'h1':
            self.h1 += 1
        if re.fullmatch(r'h[1-6]', tag):
            self.h_counts[tag] = self.h_counts.get(tag, 0) + 1
        if tag == 'title':
            self._text_for, self._buf = 'title', []
        if tag == 'meta' and a.get('name') == 'description':
            self.desc = a.get('content', '')

    def handle_endtag(self, tag):
        if self._text_for == 'title' and tag == 'title':
            self.title = ''.join(self._buf).strip()
            self._text_for = None

    def handle_data(self, data):
        if self._text_for == 'title':
            self._buf.append(data)


def main():
    problems = []
    titles, descs = {}, {}
    page_data = {}

    for page in PAGES:
        path = os.path.join(ROOT, page)
        if not os.path.exists(path):
            problems.append(f'[缺失] {page}')
            continue
        with open(path, encoding='utf-8') as f:
            raw = f.read()
        c = Collector()
        c.feed(raw)
        page_data[page] = c

        if c.h1 != 1:
            problems.append(f'[H1] {page} 出现 {c.h1} 个 h1（应为 1 个）')
        if not c.title:
            problems.append(f'[title] {page} 缺少 title')
        if not c.desc:
            problems.append(f'[description] {page} 缺少 meta description')
        if page in titles.get(c.title, []):
            problems.append(f'[title 重复] {page}')
        titles.setdefault(c.title, []).append(page)
        if c.desc in descs:
            problems.append(f'[description 重复] {page} 与 {descs[c.desc]}')
        descs[c.desc] = page

        for img in c.imgs:
            if not img.get('alt'):
                problems.append(f'[alt] {page} 图片缺少 alt：{img.get("src")}')
            if not (img.get('width') and img.get('height')):
                problems.append(f'[尺寸] {page} 图片缺少 width/height：{img.get("src")}')
            src = img.get('src', '')
            if src.startswith(('http', 'data:')):
                continue
            rel = unquote(urldefrag(src)[0])
            if not os.path.exists(os.path.join(ROOT, rel)):
                problems.append(f'[图片缺失] {page} -> {rel}')

        for href in c.links:
            if href.startswith(('mailto:', 'tel:', 'http://', 'https://', '#', 'javascript:')):
                target = href
                if href.startswith('#'):
                    frag = href[1:]
                    if frag not in c.ids:
                        problems.append(f'[页内锚点缺失] {page} -> {href}')
                continue
            base, frag = urldefrag(href)
            target_page = base if base else page
            if base and not os.path.exists(os.path.join(ROOT, unquote(base))):
                problems.append(f'[链接失效] {page} -> {href}')
                continue
            if frag and base:
                tp = unquote(base)
                if tp in PAGES:
                    other = page_data.get(tp)
                    if other is None:
                        with open(os.path.join(ROOT, tp), encoding='utf-8') as f2:
                            other = Collector()
                            other.feed(f2.read())
                        page_data[tp] = other
                    if frag not in other.ids:
                        problems.append(f'[跨页锚点缺失] {page} -> {href}')

    # sitemap 与实际页面一致性
    sm = os.path.join(ROOT, 'sitemap.xml')
    if os.path.exists(sm):
        with open(sm, encoding='utf-8') as f:
            locs = re.findall(r'<loc>(.*?)</loc>', f.read())
        for page in PAGES:
            expect = 'index.html' if page == 'index.html' else page
            if not any(l.rstrip('/').endswith('') and (l.endswith(page) or (page == 'index.html' and l.endswith('/'))) for l in locs):
                problems.append(f'[sitemap] 缺少 {page}')
    else:
        problems.append('[sitemap] 缺少 sitemap.xml')
    if not os.path.exists(os.path.join(ROOT, 'robots.txt')):
        problems.append('[robots] 缺少 robots.txt')

    print(f'页面：{len(PAGES)} 个 | 标题唯一：{len(titles)} | 描述唯一：{len(descs)}')
    for page in PAGES:
        c = page_data[page]
        hs = ' '.join(f'{k}:{v}' for k, v in sorted(c.h_counts.items()))
        print(f'  {page:16} h1={c.h1} 标题层级[{hs}] 内链={len(c.links)} 图片={len(c.imgs)}')
    if problems:
        print('\n发现 %d 个问题：' % len(problems))
        for p in problems:
            print('  ' + p)
        sys.exit(1)
    print('\n自检通过：链接、锚点、H1、alt、title/description、sitemap/robots 均正常。')


if __name__ == '__main__':
    main()
