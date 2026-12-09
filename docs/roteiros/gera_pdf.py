#!/usr/bin/env python3
"""gera_pdf.py -- converte os roteiros e o manual de uso (Markdown) em PDF.

Sem dependencias: um conversor de Markdown simples (o subconjunto usado nestes
arquivos) gera um HTML com as imagens embutidas, e um navegador baseado em
Chromium (Edge, Chrome ou Chromium) imprime o PDF.

    python3 docs/roteiros/gera_pdf.py docs/roteiros/roteiro-1-fft.md [...]

O PDF sai ao lado de cada .md. Se nenhum navegador for achado, fica o .html, que
pode ser impresso em PDF pelo proprio navegador.
"""
import base64, html, os, re, shutil, subprocess, sys, tempfile

CSS = """
@page { size: A4; margin: 18mm 17mm 18mm 17mm; }
body { font-family: 'Segoe UI', 'DejaVu Sans', Arial, sans-serif; font-size: 10.5pt;
       line-height: 1.45; color: #1f2937; }
h1 { font-size: 19pt; color: #1e3a8a; border-bottom: 2px solid #1e3a8a;
     padding-bottom: 4px; margin: 0 0 10px; }
h2 { font-size: 13.5pt; color: #1e3a8a; margin: 18px 0 6px; page-break-after: avoid; }
h3 { font-size: 11.5pt; margin: 14px 0 4px; page-break-after: avoid; }
p { margin: 5px 0; }
code { font-family: Consolas, 'DejaVu Sans Mono', monospace; font-size: 9.5pt;
       background: #f1f5f9; padding: 0 3px; border-radius: 3px; }
pre { background: #f1f5f9; border: 1px solid #cbd5e1; border-radius: 4px; padding: 7px 10px;
      font-size: 9pt; white-space: pre-wrap; page-break-inside: avoid; }
pre code { background: none; padding: 0; }
table { border-collapse: collapse; margin: 8px 0; width: 100%; font-size: 9.5pt;
        page-break-inside: avoid; }
th, td { border: 1px solid #94a3b8; padding: 3px 6px; text-align: left; vertical-align: top; }
th { background: #e2e8f0; }
img { display: block; max-width: 92%; max-height: 105mm; margin: 8px auto;
      border: 1px solid #cbd5e1; page-break-inside: avoid; }
blockquote { border-left: 4px solid #f59e0b; background: #fffbeb; margin: 8px 0;
             padding: 4px 10px; }
hr { border: none; border-top: 1px solid #cbd5e1; margin: 12px 0; }
ul, ol { margin: 4px 0 4px 0; padding-left: 22px; }
li { margin: 2px 0; }
a { color: #1d4ed8; text-decoration: none; }
"""


def inline(s, base):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)

    def img(m):
        alt, src = m.group(1), m.group(2)
        p = os.path.join(base, src)
        if os.path.exists(p):
            data = base64.b64encode(open(p, 'rb').read()).decode()
            src = 'data:image/png;base64,' + data
        return f'<img alt="{alt}" src="{src}">'
    s = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', img, s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*([^*\s][^*]*)\*(?![\w*])', r'<em>\1</em>', s)
    return s


def md_html(texto, base):
    linhas = texto.split('\n')
    out, i, n = [], 0, len(linhas)
    while i < n:
        l = linhas[i]
        if l.startswith('```'):
            j = i + 1
            bloco = []
            while j < n and not linhas[j].startswith('```'):
                bloco.append(linhas[j]); j += 1
            out.append('<pre><code>' + html.escape('\n'.join(bloco)) + '</code></pre>')
            i = j + 1; continue
        if re.match(r'^#{1,3} ', l):
            k = len(l) - len(l.lstrip('#'))
            out.append(f'<h{k}>{inline(l[k:].strip(), base)}</h{k}>'); i += 1; continue
        if l.strip() == '---':
            out.append('<hr>'); i += 1; continue
        if l.startswith('|'):
            rows = []
            while i < n and linhas[i].startswith('|'):
                rows.append(linhas[i]); i += 1
            cel = lambda r: [c.strip() for c in r.strip().strip('|').split('|')]
            h = cel(rows[0])
            t = '<table><tr>' + ''.join(f'<th>{inline(c, base)}</th>' for c in h) + '</tr>'
            for r in rows[2:]:
                t += '<tr>' + ''.join(f'<td>{inline(c, base)}</td>' for c in cel(r)) + '</tr>'
            out.append(t + '</table>'); continue
        if l.startswith('>'):
            bl = []
            while i < n and linhas[i].startswith('>'):
                bl.append(linhas[i][1:].strip()); i += 1
            out.append('<blockquote>' + inline(' '.join(bl), base) + '</blockquote>'); continue
        m = re.match(r'^(\s*)([-*]|\d+\.) ', l)
        if m:
            tag = 'ol' if m.group(2)[0].isdigit() else 'ul'
            itens = []
            while i < n and re.match(r'^(\s*)([-*]|\d+\.) ', linhas[i]):
                cur = re.sub(r'^\s*([-*]|\d+\.) ', '', linhas[i]); i += 1
                while i < n and linhas[i].startswith('  ') and linhas[i].strip() \
                        and not re.match(r'^\s*([-*]|\d+\.) ', linhas[i]):
                    cur += ' ' + linhas[i].strip(); i += 1
                itens.append(cur)
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x, base)}</li>' for x in itens) + f'</{tag}>')
            continue
        if not l.strip():
            i += 1; continue
        par = [l.strip()]
        i += 1
        while i < n and linhas[i].strip() and not re.match(r'^(#|\||>|```|---|\s*([-*]|\d+\.) )', linhas[i]):
            par.append(linhas[i].strip()); i += 1
        out.append('<p>' + inline(' '.join(par), base) + '</p>')
    return '\n'.join(out)


def navegador():
    cands = [shutil.which(x) for x in ('msedge', 'chromium', 'chromium-browser', 'google-chrome')]
    cands += [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
              r'C:\Program Files\Microsoft\Edge\Application\msedge.exe']
    for c in cands:
        if c and os.path.exists(c):
            return c
    return None


def main():
    nav = navegador()
    for md in sys.argv[1:]:
        md = os.path.abspath(md)
        base = os.path.dirname(md)
        titulo = re.search(r'^# (.+)$', open(md, encoding='utf8').read(), re.M)
        corpo = md_html(open(md, encoding='utf8').read(), base)
        doc = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
               f'<title>{html.escape(titulo.group(1) if titulo else "")}</title>'
               f'<style>{CSS}</style></head><body>{corpo}</body></html>')
        pdf = md[:-3] + '.pdf'
        if not nav:
            open(md[:-3] + '.html', 'w', encoding='utf8').write(doc)
            print('sem navegador: gerado', md[:-3] + '.html')
            continue
        with tempfile.TemporaryDirectory() as tmp:
            h = os.path.join(tmp, 'doc.html')
            open(h, 'w', encoding='utf8').write(doc)
            subprocess.run([nav, '--headless', '--disable-gpu', '--no-pdf-header-footer',
                            f'--user-data-dir={os.path.join(tmp, "perfil")}',
                            f'--print-to-pdf={pdf}', 'file:///' + h.replace('\\', '/')],
                           check=True, capture_output=True, timeout=120)
        print('ok', pdf)


if __name__ == '__main__':
    main()
