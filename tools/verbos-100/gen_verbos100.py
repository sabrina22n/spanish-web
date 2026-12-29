"""Genera paginas/verbos-100.html y paginas/verbos-100-1..5.html.

Uso (desde la raíz del repo):
    python3 tools/verbos-100/gen_verbos100.py

Los verbos, ejemplos y frases de los ejercicios están en verbs_data.py;
las tres historias de cada grupo están en stories_data.py.
Edita esos archivos y vuelve a ejecutar el script.
¡Ojo! El script SOBRESCRIBE esas 6 páginas: los cambios hechos a mano en ellas se pierden.
"""
import os, re, sys, random, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verbs_data import V
from stories_data import S

OUT = os.path.join(HERE, '..', '..', 'paginas') + os.sep
E = lambda s: html.escape(s, quote=False)
A = lambda s: html.escape(s, quote=True)

GROUPS = [
    dict(n=1, color='red',    icon='1️⃣', title='Verbos 1–20'),
    dict(n=2, color='blue',   icon='2️⃣', title='Verbos 21–40'),
    dict(n=3, color='green',  icon='3️⃣', title='Verbos 41–60'),
    dict(n=4, color='orange', icon='4️⃣', title='Verbos 61–80'),
    dict(n=5, color='purple', icon='5️⃣', title='Verbos 81–100'),
]

TENSES = [
    dict(key='pres', tab='🟢 Presente', link='verbos-indicativo-presente.html', name='Presente',
         tip='Completa con el verbo en <strong>presente</strong>. Fíjate en el sujeto: yo, tú, él/ella/usted, nosotros, ellos/ustedes. ¡Cuidado con los irregulares (tengo, hago, puedo…)!',
         tip_en='Fill in with the verb in the present tense. Watch the subject and the irregular verbs.'),
    dict(key='indef', tab='✅ Indefinido', link='verbos-indicativo-indefinido.html', name='Pretérito indefinido',
         tip='Completa con el verbo en <strong>pretérito indefinido</strong>: acciones terminadas en el pasado (<em>ayer, anoche, el año pasado, en 1995…</em>).',
         tip_en='Fill in with the preterite: finished actions in the past.'),
    dict(key='imp', tab='🎞️ Imperfecto', link='verbos-indicativo-imperfecto.html', name='Pretérito imperfecto',
         tip='Completa con el verbo en <strong>pretérito imperfecto</strong>: costumbres y descripciones del pasado (<em>antes, de niño, siempre, todos los días…</em>). Solo hay tres irregulares: <strong>ser, ir, ver</strong>.',
         tip_en='Fill in with the imperfect: past habits and descriptions. Only three irregular verbs: ser, ir, ver.'),
    dict(key='fut', tab='🔮 Futuro simple', link='verbos-indicativo-futuro.html', name='Futuro simple',
         tip='Completa con el verbo en <strong>futuro simple</strong>: infinitivo + <strong>-é, -ás, -á, -emos, -án</strong>. Irregulares: tendré, haré, podré, diré, saldré, vendré, pondré…',
         tip_en='Fill in with the simple future: infinitive + -é, -ás, -á, -emos, -án.'),
    dict(key='prox', tab='🚀 Futuro próximo', link='verbos-indicativo-futuro-proximo.html', name='Futuro próximo',
         tip='Completa con <strong>ir a + infinitivo</strong>: voy / vas / va / vamos / van + <strong>a</strong> + infinitivo. Escribe las tres palabras (ej.: <em>vamos a comer</em>).',
         tip_en='Fill in with ir a + infinitive (going to…). Write all three words.'),
]

def head(title):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Gramática Española</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../css/styles.css">
</head>
<body>

<header class="top-bar">
  <a href="../index.html" class="top-bar-logo">📚 <span class="site-name">Español con Sabrina</span></a>
  <button class="hamburger" id="hamburger" aria-label="Menú">☰</button>
</header>

<div class="app-body">
  <nav class="sidebar" id="sidebar-nav" aria-label="Navegación principal"></nav>

  <main class="page-main">
'''

FOOT = '''  </main>
</div><!-- /.app-body -->

<footer>
  <p>Gramática Española · <a href="../index.html">Volver al inicio</a></p>
</footer>

<script src="../js/nav.js"></script>
<script src="../js/main.js"></script>
<script>buildSidebar('verbos-100');</script>
</body>
</html>
'''

def blank(sentence, inp='<span class="fi-blank"><input type="text" class="fill-input" placeholder="?"></span>'):
    assert sentence.count('___') == 1, sentence
    a, b = sentence.split('___')
    return E(a) + inp + E(b)

def actions(kind):
    return f'''            <div class="ex-actions">
              <button class="{kind}-check ex-btn ex-btn--primary">Verificar</button>
              <button class="{kind}-reset ex-btn ex-btn--ghost">Reiniciar</button>
              <span class="{kind}-score"></span>
            </div>'''

def irregular_order(items, seed):
    """Shuffle so that no item keeps its original position (no visible pattern)."""
    rnd = random.Random(seed)
    idx = list(range(len(items)))
    while True:
        rnd.shuffle(idx)
        if all(i != p for p, i in enumerate(idx)):
            return [items[i] for i in idx]

TENSE_LABEL = {'indef': 'indef.', 'imperf': 'imperf.'}
FILL_RE = re.compile(r'\{([^{}]+)\}')
DND_RE  = re.compile(r'\[([^\[\]]+)\]')

def paragraphs(text):
    return [p.strip() for p in text.strip().split('\n\n') if p.strip()]

def check_coverage(used, verbs, where):
    want = {x['inf'] for x in verbs}
    missing, extra = want - set(used), set(used) - want
    assert not missing and not extra, f'{where}: faltan {sorted(missing)} / sobran {sorted(extra)}'

def story_header(st):
    return f'''          <div class="story-head-v100"><span class="story-ico">{st["icon"]}</span> {E(st["title"])}</div>'''

def translation(en):
    body = '<br><br>\n                '.join(E(p) for p in paragraphs(en))
    return f'''            <details class="story-translation">
              <summary>🇬🇧 Ver traducción <span class="en-inline">(show translation)</span></summary>
              <p>
                {body}
              </p>
            </details>'''

def fill_story(n, key, verbs):
    st = S[n][key]
    used = []
    def sub(c):
        parts = c.split('|')
        if len(parts) == 2:
            inf, ans = parts; hint = inf
        else:
            inf, tense, ans = parts; hint = f'{inf} · {TENSE_LABEL[tense]}'
        used.append(inf.lower())
        ans = ans.replace('/', '|')
        return (f'<span class="fill-item" data-answer="{A(ans)}"><span class="fi-blank"><input type="text" class="fill-input" placeholder="?"></span>'
                f'<span class="fill-hint"></span></span> <span class="fi-options">({E(hint)})</span>')
    paras = []
    for p in paragraphs(st['text']):
        chunks = FILL_RE.split(p)
        # even = text, odd = blank
        html_p = ''.join(E(c) if i % 2 == 0 else sub(c) for i, c in enumerate(chunks))
        paras.append(f'            <div class="story-text" style="margin-bottom:16px">\n              {html_p}\n            </div>')
    check_coverage(used, verbs, f'grupo {n} {key}')
    if st['tense'] == 'presente':
        tip = ('Lee la historia y conjuga el verbo entre paréntesis en <strong>presente</strong>.',
               'Read the story and conjugate the verb in brackets in the present tense.')
    else:
        tip = ('Lee la historia y conjuga el verbo entre paréntesis en el tiempo indicado: <strong>indef.</strong> = pretérito indefinido, <strong>imperf.</strong> = pretérito imperfecto.',
               'Read the story and conjugate the verb in the tense shown: indef. = preterite, imperf. = imperfect.')
    nl = '\n'
    return f'''
        <!-- ═════ HISTORIA {key[1]} ═════ -->
        <div id="ex-{key}" class="ex-panel">
          <div class="tip blue" style="margin-bottom:16px">
            <span class="ti">💡</span>
            <span>{tip[0]}
              <span class="en">{tip[1]}</span></span>
          </div>
          <div class="fill-group">
{story_header(st)}
{nl.join(paras)}
{translation(st["en"])}
{actions("fill")}
          </div>
        </div><!-- /ex-{key} -->
'''

def dnd_story(n, verbs):
    st = S[n]['h3']
    used, words = [], []
    def zone(c):
        inf, ans = c.split('|')
        used.append(inf.lower()); words.append(ans.lower())
        return f'<span class="drop-zone" data-answer="{A(ans.lower())}"></span>'
    paras = []
    for p in paragraphs(st['text']):
        chunks = DND_RE.split(p)
        html_p = ''.join(E(c) if i % 2 == 0 else zone(c) for i, c in enumerate(chunks))
        paras.append(f'            <div class="story-text" style="margin-bottom:16px">\n              {html_p}\n            </div>')
    check_coverage(used, verbs, f'grupo {n} h3')
    bank = irregular_order(words, seed=n*7919)
    tiles = '\n'.join(f'              <span class="tile" id="tile-h{n}-{i}" draggable="true" data-word="{A(w)}">{E(w.upper())}</span>'
                      for i, w in enumerate(bank))
    nl = '\n'
    return f'''
        <!-- ═════ HISTORIA 3 (ARRASTRAR) ═════ -->
        <div id="ex-h3" class="ex-panel">
          <div class="tip blue" style="margin-bottom:16px">
            <span class="ti">💡</span>
            <span>Los verbos ya están conjugados. Arrastra cada uno a su hueco según el <strong>significado</strong> y el <strong>contexto</strong> (o toca el verbo y después el hueco).
              <span class="en">The verbs are already conjugated. Drag each one to its gap according to meaning and context (or tap the verb, then the gap).</span></span>
          </div>
          <div class="dnd-group">
{story_header(st)}
            <div class="dnd-bank">
{tiles}
            </div>
{nl.join(paras)}
{translation(st["en"])}
{actions("dnd")}
          </div>
        </div><!-- /ex-h3 -->
'''

def group_page(g):
    n = g['n']
    verbs = V[(n-1)*20 : n*20]
    first = (n-1)*20 + 1
    out = [head(f'100 verbos · {g["title"]}')]
    out.append(f'''
    <div class="hero">
      <h1>💯 {g["title"]}</h1>
      <p>Grupo {n} de los 100 verbos más usados en español. Mira la infografía, aprende los verbos y practícalos en cinco tiempos.</p>
    </div>

    <nav class="sticky-nav" aria-label="Secciones">
      <ul>
        <li><a href="#infografia">🖼️ Infografía</a></li>
        <li><a href="#ejercicios">✏️ Ejercicios</a></li>
      </ul>
    </nav>

    <div class="content v100" style="--grp: var(--{g["color"]})">
      <div class="breadcrumb"><a href="ejercicios.html">Ejercicios</a><span class="sep">/</span><a href="verbos-100.html">100 verbos</a><span class="sep">/</span><span>{g["title"]}</span></div>

      <!-- INFOGRAFÍA -->
      <section id="infografia" class="section">
        <h2 class="section-title"><span class="ico">🖼️</span> Infografía <span class="en-inline">(the 20 verbs)</span></h2>
        <div class="tip blue" style="margin-bottom:16px">
          <span class="ti">💡</span>
          <span>Toca una carta para girarla y ver la traducción.
            <span class="en">Tap a card to flip it and see the translation.</span></span>
        </div>
        <div class="vgrid">
''')
    for i, x in enumerate(verbs):
        out.append(f'''          <button type="button" class="vcard" aria-pressed="false">
            <span class="vcard-inner">
              <span class="vcard-face vcard-front">
                <span class="vcard-num">{first+i}</span>
                <span class="vcard-emo" aria-hidden="true">{x["emo"]}</span>
                <span class="vcard-inf">{E(x["inf"])}</span>
                <span class="vcard-ej">{E(x["ej"])}</span>
                <span class="vcard-flip" aria-hidden="true">↻</span>
              </span>
              <span class="vcard-face vcard-back" lang="en" aria-hidden="true">
                <span class="vcard-num">{first+i}</span>
                <span class="vcard-en">{E(x["en"])}</span>
                <span class="vcard-ej">{E(x["ej_en"])}</span>
                <span class="vcard-flip" aria-hidden="true">↻</span>
              </span>
            </span>
          </button>
''')
    out.append('''        </div>
      </section>

      <!-- EJERCICIOS -->
      <section id="ejercicios" class="section">
        <h2 class="section-title"><span class="ico">✏️</span> Ejercicios <span class="en-inline">(exercises)</span></h2>

        <div class="ex-tabs">
          <button class="ex-tab active" data-group="vocab">🧩 Vocabulario</button>
''')
    for t in TENSES:
        out.append(f'          <button class="ex-tab" data-group="{t["key"]}">{t["tab"]}</button>\n')
    out.append('          <button class="ex-tab" data-group="h1">📖 Historia 1</button>\n')
    out.append('          <button class="ex-tab" data-group="h2">📜 Historia 2</button>\n')
    out.append('          <button class="ex-tab" data-group="h3">🧲 Historia 3</button>\n')
    out.append('        </div>\n')

    # ── Vocabulary drag & drop ──
    items = irregular_order(verbs, seed=n*101)
    bank  = irregular_order(verbs, seed=n*103)
    out.append('''
        <!-- ═════ VOCABULARIO ═════ -->
        <div id="ex-vocab" class="ex-panel active">
          <div class="tip blue" style="margin-bottom:16px">
            <span class="ti">💡</span>
            <span>Arrastra cada verbo a su significado (o toca el verbo y después el hueco).
              <span class="en">Drag each verb to its meaning (or tap the verb, then the gap).</span></span>
          </div>
          <div class="dnd-group">
            <div class="dnd-bank">
''')
    for x in bank:
        out.append(f'              <span class="tile" id="tile-v{n}-{A(x["inf"])}" draggable="true" data-word="{A(x["inf"])}">{E(x["inf"].upper())}</span>\n')
    out.append('            </div>\n            <div class="dnd-list vocab-list">\n')
    for i, x in enumerate(items, 1):
        out.append(f'              <div class="dnd-item"><div class="di-sentence"><span class="fi-num">{i}.</span> <span class="vocab-emo" aria-hidden="true">{x["emo"]}</span> <span class="vocab-en">{E(x["en"])}</span> → <span class="drop-zone" data-answer="{A(x["inf"])}"></span></div></div>\n')
    out.append('            </div>\n' + actions('dnd') + '\n          </div>\n        </div><!-- /ex-vocab -->\n')

    # ── Tense fill-ins ──
    for ti, t in enumerate(TENSES):
        order = irregular_order(verbs, seed=n*1000 + ti*17 + 7)
        out.append(f'''
        <!-- ═════ {t["name"].upper()} ═════ -->
        <div id="ex-{t["key"]}" class="ex-panel">
          <div class="tip blue" style="margin-bottom:16px">
            <span class="ti">💡</span>
            <span>{t["tip"]} <a href="{t["link"]}">Repasa la teoría →</a>
              <span class="en">{E(t["tip_en"])}</span></span>
          </div>
          <div class="fill-group fx-{t["key"]}">
            <div class="fill-list">
''')
        for i, x in enumerate(order, 1):
            s, ans, _en = x[t['key']]  # la traducción no se muestra en los ejercicios
            out.append(f'''              <div class="fill-item" data-answer="{A(ans)}">
                <div class="fi-sentence"><span class="fi-num">{i}.</span> {blank(s)} <span class="fi-options">({E(x["inf"])})</span></div>
                <span class="fill-hint"></span>
              </div>
''')
        out.append('            </div>\n' + actions('fill') + f'\n          </div>\n        </div><!-- /ex-{t["key"]} -->\n')

    # ── Stories ──
    out.append(fill_story(n, 'h1', verbs))
    out.append(fill_story(n, 'h2', verbs))
    out.append(dnd_story(n, verbs))

    # ── Prev / next ──
    prev = f'<a href="verbos-100-{n-1}.html" class="vgroup-link">← Verbos {(n-2)*20+1}–{(n-1)*20}</a>' if n > 1 else '<a href="verbos-100.html" class="vgroup-link">← Todos los grupos</a>'
    nxt  = f'<a href="verbos-100-{n+1}.html" class="vgroup-link">Verbos {n*20+1}–{(n+1)*20} →</a>' if n < 5 else '<a href="verbos-100.html" class="vgroup-link">Todos los grupos →</a>'
    out.append(f'''      </section>

      <div class="vgroup-nav">
        {prev}
        {nxt}
      </div>

    </div><!-- /.content -->
''')
    out.append(FOOT)
    return ''.join(out)

def index_page():
    out = [head('Los 100 verbos más usados')]
    out.append('''
    <div class="hero">
      <h1>💯 Los 100 verbos más usados</h1>
      <p>Los verbos más frecuentes del español, en 5 grupos de 20. Cada grupo tiene una infografía, ejercicios en presente, indefinido, imperfecto, futuro simple y futuro próximo, y tres historias.</p>
    </div>

    <div class="content v100">
      <div class="breadcrumb"><a href="ejercicios.html">Ejercicios</a><span class="sep">/</span><span>100 verbos</span></div>

      <div class="tip yellow" style="margin-bottom:24px">
        <span class="ti">🗺️</span>
        <span><strong>Cómo practicar:</strong> 1) mira la infografía y lee los ejemplos; 2) haz el ejercicio de vocabulario; 3) practica los 20 verbos en cada tiempo verbal; 4) termina con las tres historias.
          <span class="en">How to practise: look at the infographic, do the vocabulary exercise, practise the 20 verbs in each tense, then finish with the three stories.</span></span>
      </div>

      <div class="topic-grid">
''')
    for g in GROUPS:
        n = g['n']
        verbs = V[(n-1)*20 : n*20]
        emos = ''.join(x['emo'] for x in verbs[:5])
        preview = ', '.join(x['inf'] for x in verbs[:8]) + '…'
        out.append(f'''        <a href="verbos-100-{n}.html" class="topic-card" style="--grp: var(--{g["color"]})">
          <div class="tc-icon">{g["icon"]}</div>
          <div class="tc-title">{g["title"]}</div>
          <div class="tc-emos" aria-hidden="true">{emos}</div>
          <div class="tc-desc">{E(preview)}</div>
          <div class="tc-footer"><span class="tc-level tc-level--grp">9 ejercicios</span><span class="tc-arrow">→</span></div>
        </a>
''')
    out.append('''      </div>

    </div><!-- /.content -->
''')
    out.append(FOOT)
    return ''.join(out)

if __name__ == '__main__':
    with open(OUT + 'verbos-100.html', 'w') as f:
        f.write(index_page())
    for g in GROUPS:
        with open(OUT + f'verbos-100-{g["n"]}.html', 'w') as f:
            f.write(group_page(g))
    print('ok')
