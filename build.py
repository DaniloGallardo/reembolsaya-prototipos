# Ensambla los prototipos autocontenidos (un HTML por integrante) + índice.
import pathlib, re
S = pathlib.Path(__file__).parent / 'src'
OUT = pathlib.Path(__file__).parent / 'docs'
OUT.mkdir(exist_ok=True)
css = (S / 'common.css').read_text()
js = (S / 'common.js').read_text()
LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#0E9F9A"/>'
        '<path d="M9 23V9h7.2a4.6 4.6 0 0 1 1.3 9L22 23" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="24" cy="9" r="3" fill="#FFD166"/></svg>')
TPL = '''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{css}{extra_css}</style></head>
<body>{body}
<script>{js}</script><script>{script}</script></body></html>'''

def part(src, tag):
    m = re.search(rf'<!--{tag}-->(.*?)<!--/{tag}-->', src, re.S)
    return m.group(1).strip() if m else ''

for f in sorted(S.glob('p*.html')):
    src = f.read_text().replace('{{LOGO}}', LOGO)
    html = TPL.format(title=part(src, 'title'), css=css, extra_css=part(src, 'css'), body=part(src, 'body'),
                      js=js, script=part(src, 'script'))
    (OUT / f.name).write_text(html)
    print('ok', f.name, len(html))
idx = (S / 'index.html').read_text().replace('{{LOGO}}', LOGO)
(OUT / 'index.html').write_text(TPL.format(title='Prototipos ReembolsaYa · Grupo 01', css=css, extra_css=part(idx, 'css'),
                                           body=part(idx, 'body'), js=js, script=part(idx, 'script')))
print('ok index')
