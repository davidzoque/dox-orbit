#!/usr/bin/env python3
"""Genera info.json (formato JSON de Plugin Update Checker) para una release.

Variables de entorno: GITHUB_REF_NAME (tag, ej. v0.5.3) y GITHUB_REPOSITORY
(usuario/repo). Argumentos: plugin PHP, readme.txt y archivo de salida.
El JSON se arma con json.dump, nunca con texto concatenado, para que un
carácter raro en el readme no deje un info.json inválido.
"""
import html
import json
import os
import re
import sys
from datetime import datetime, timezone

SLUG = 'dox-orbit'


def header(text, key):
    # Lee un campo del encabezado del plugin o del readme ("Version:", "Requires PHP:", etc.)
    m = re.search(r'^[ \t/*#@]*' + re.escape(key) + r':[ \t]*(.+?)\s*$', text, re.M)
    return m.group(1) if m else None


def inline(text):
    # Escapa primero y despues convierte el Markdown en linea (codigo, negrita, enlaces)
    t = html.escape(text, quote=False)
    t = re.sub(r'`([^`]*)`', r'<code>\1</code>', t)
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^\s)"<>]+)\)', r'<a href="\2">\1</a>', t)
    return t


def changelog_html(readme, version):
    # Toma la entrada "= <version> =" de la sección "== Changelog ==" del readme.txt
    # y la convierte en HTML simple. Se limita a esa sección para no leer el
    # "Upgrade Notice", que repite los mismos números de versión.
    sec = re.search(r'^==\s*Changelog\s*==\s*$(.*?)(?=^==\s|\Z)', readme, re.M | re.S)
    if not sec:
        return None
    m = re.search(r'^=\s*' + re.escape(version) + r'\s*=\s*$(.*?)(?=^=\s|\Z)', sec.group(1), re.M | re.S)
    if not m:
        return None
    items = []
    for line in m.group(1).splitlines():
        if re.match(r'^\s*[*-]\s+', line):
            items.append(re.sub(r'^\s*[*-]\s+', '', line).strip())
        elif line.strip() and items and line.startswith(' '):
            items[-1] += ' ' + line.strip()
    if not items:
        return None
    esc = [inline(i) for i in items]
    return '<h4>' + html.escape(version) + '</h4><ul>' + ''.join('<li>' + i + '</li>' for i in esc) + '</ul>'


def main():
    plugin_file, readme_file, out_file = sys.argv[1:4]
    tag = os.environ['GITHUB_REF_NAME']
    repo = os.environ['GITHUB_REPOSITORY']
    version = tag[1:] if tag.startswith('v') else tag

    plugin = open(plugin_file, encoding='utf-8').read()
    readme = open(readme_file, encoding='utf-8').read()

    changelog = changelog_html(readme, version)
    if not changelog:
        # Sin entrada en el changelog no se publica: mejor fallar que dejar notas vacias
        sys.stderr.write("::error::readme.txt no tiene la entrada '= %s =' en '== Changelog ==' con al menos una viñeta.\n" % version)
        sys.exit(1)

    info = {
        'name': header(plugin, 'Plugin Name') or 'Dox Orbit',
        'slug': SLUG,
        'version': version,
        'download_url': 'https://github.com/%s/releases/download/%s/%s.zip' % (repo, tag, SLUG),
        'homepage': header(plugin, 'Plugin URI') or 'https://github.com/' + repo,
        'author': header(plugin, 'Author') or 'Dox Studio',
        'author_homepage': header(plugin, 'Author URI'),
        # El encabezado manda; si no trae el campo, se lee del readme.txt
        'requires': header(plugin, 'Requires at least') or header(readme, 'Requires at least'),
        'tested': header(plugin, 'Tested up to') or header(readme, 'Tested up to'),
        'requires_php': header(plugin, 'Requires PHP') or header(readme, 'Requires PHP'),
        'last_updated': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S'),
        'sections': {
            'description': html.escape(header(plugin, 'Description') or '', quote=False),
            'changelog': changelog,
        },
    }
    # Los campos opcionales que no se encuentran se omiten, no van vacíos
    info = {k: v for k, v in info.items() if v}

    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(info, f, ensure_ascii=False, indent=2)
        f.write('\n')


if __name__ == '__main__':
    main()
