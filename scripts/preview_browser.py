#!/usr/bin/env python3
"""Offline full README preview; requires playwright, markdown-it-py and Chromium."""
import argparse
import base64
from pathlib import Path
from xml.etree import ElementTree as ET
from markdown_it import MarkdownIt
from playwright.sync_api import sync_playwright
import re

ROOT = Path(__file__).resolve().parents[1]
WIDTHS = (320, 375, 390, 430, 768, 1024, 1440, 1920)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--chromium', default=None)
    parser.add_argument('--output', type=Path, default=ROOT/'preview-output')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    text = (ROOT/'README.md').read_text()
    paths = sorted(set(re.findall(r'(?:src|srcset)="(\./[^\"]+)"', text)))
    html = MarkdownIt('commonmark', {'html':True}).render(text)
    uri_map = {}
    for path in paths:
        f = ROOT/path
        ET.parse(f)
        uri = 'data:image/svg+xml;base64,' + base64.b64encode(f.read_bytes()).decode()
        uri_map[uri] = path
        html = html.replace(path, uri)
    css = '''html{color-scheme:light dark}body{margin:0;padding:24px;font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif;color:#1f2328;background:#fff}main{max-width:896px;margin:auto}img{max-width:100%;height:auto;display:block}p{margin:16px 0}h2{font-size:24px;margin-top:24px;border-bottom:1px solid #d0d7de;padding-bottom:8px}a{color:#0969da;text-decoration:none}a:hover{text-decoration:underline}details{padding:8px 0} @media(max-width:600px){body{padding:16px}}@media(prefers-color-scheme:dark){body{color:#e6edf3;background:#0d1117}a{color:#58a6ff}h2{border-color:#30363d}}'''
    document = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>'+css+'</style><main>'+html+'</main>'
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium, args=['--no-sandbox'])
        for mode in ('no-preference','reduce'):
          for theme in ('light','dark'):
            for width in WIDTHS:
                page = browser.new_page(viewport={'width':width,'height':950},color_scheme=theme,reduced_motion=mode,device_scale_factor=1)
                page.set_content(document)
                page.wait_for_function('Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0)')
                selected = uri_map[page.locator('picture img').first.evaluate('(i)=>i.currentSrc')]
                expected = './assets/'+('static' if mode=='reduce' else 'ultimate')+'/hero-'+('mobile-' if width<=600 else '')+theme+'.svg'
                assert selected == expected, (selected,expected)
                selected_all = [uri_map[u] for u in page.locator('img').evaluate_all('(xs)=>xs.map(i=>i.currentSrc)')]
                assert all(('/static/' in u or u.endswith('-static.svg')) == (mode=='reduce') for u in selected_all),(mode,selected_all)
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                assert page.locator('img').evaluate_all('(xs)=>xs.every(i=>{let b=i.getBoundingClientRect();return b.width>0&&b.height>0&&b.left>=0&&b.right<=innerWidth+0.5})')
                assert page.locator('img').evaluate_all('(xs)=>xs.every(i=>i.alt.trim().length>0)')
                if mode=='reduce' and width in (390,1440):
                    page.screenshot(path=str(args.output/f'{theme}-{width}.png'),full_page=True,animations='allow')
                print(f'{mode} {theme} {width}: {page.locator("img").count()} images; {selected}; no overflow',flush=True)
                page.close()
        for path in paths:
            f = ROOT/path
            page = browser.new_page(viewport={'width':1000,'height':800}, reduced_motion='no-preference')
            page.set_content(f.read_text())
            is_static = '/static/' in path or path.endswith('-static.svg')
            assert (page.evaluate('document.getAnimations().length')==0)==is_static, path
            frames=[]
            for fraction in (0,.28,.53,.78):
                page.evaluate('f=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=a.effect.getTiming().duration*f+(a.effect.getTiming().delay||0)})',fraction)
                page.wait_for_timeout(35)
                frames.append(page.locator('svg').screenshot(animations='allow'))
            assert (len(set(frames))==1)==is_static, ('unexpected animation frame change',path)
            page.emulate_media(reduced_motion='reduce')
            page.set_content(f.read_text())
            page.wait_for_function('Array.from(document.querySelectorAll("svg *")).every(x=>getComputedStyle(x).animationName==="none")')
            assert page.evaluate('document.getAnimations().length')==0, ('motion not disabled',path)
            boxes=page.locator('svg text').evaluate_all('(xs)=>xs.map(x=>{let b=x.getBBox();return [x.textContent,b.x,b.y,b.width,b.height]})')
            w,h=page.locator('svg').evaluate('(x)=>[x.viewBox.baseVal.width,x.viewBox.baseVal.height]')
            assert all(x>=-0.5 and y>=-0.5 and x+bw<=w+0.5 and y+bh<=h+0.5 for _,x,y,bw,bh in boxes),(path,boxes)
            print(f'{f.name}: XML, animation frames, reduced motion, text bounds passed',flush=True)
            page.close()
        browser.close()
    print('Full offline README preview passed.')

if __name__ == '__main__':
    main()
