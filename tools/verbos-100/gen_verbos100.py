"""Genera paginas/verbos-100.html y paginas/verbos-100-1..5.html.

Uso (desde la raíz del repo):
    python3 tools/verbos-100/gen_verbos100.py

Los verbos, ejemplos y frases de los ejercicios están en verbs_data.py.
Edita ese archivo y vuelve a ejecutar el script.
¡Ojo! El script SOBRESCRIBE esas 6 páginas: los cambios hechos a mano en ellas se pierden.
"""
import os, sys, random, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from verbs_data import V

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
        <div class="vgrid">
''')
    for i, x in enumerate(verbs):
        out.append(f'''          <div class="vcard">
            <span class="vcard-num">{first+i}</span>
            <div class="vcard-emo" aria-hidden="true">{x["emo"]}</div>
            <div class="vcard-inf">{E(x["inf"])}</div>
            <div class="vcard-en">{E(x["en"])}</div>
            <div class="vcard-ej">{E(x["ej"])}<span class="en">{E(x["ej_en"])}</span></div>
          </div>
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
            s, ans, en = x[t['key']]
            out.append(f'''              <div class="fill-item" data-answer="{A(ans)}">
                <div class="fi-sentence"><span class="fi-num">{i}.</span> {blank(s)} <span class="fi-options">({E(x["inf"])})</span><span class="en">{E(en)}</span></div>
                <span class="fill-hint"></span>
              </div>
''')
        out.append('            </div>\n' + actions('fill') + f'\n          </div>\n        </div><!-- /ex-{t["key"]} -->\n')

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
      <p>Los verbos más frecuentes del español, en 5 grupos de 20. Cada grupo tiene una infografía y ejercicios en presente, indefinido, imperfecto, futuro simple y futuro próximo.</p>
    </div>

    <div class="content v100">
      <div class="breadcrumb"><a href="ejercicios.html">Ejercicios</a><span class="sep">/</span><span>100 verbos</span></div>

      <div class="tip yellow" style="margin-bottom:24px">
        <span class="ti">🗺️</span>
        <span><strong>Cómo practicar:</strong> 1) mira la infografía y lee los ejemplos; 2) haz el ejercicio de vocabulario; 3) practica los 20 verbos en cada tiempo verbal.
          <span class="en">How to practise: look at the infographic, do the vocabulary exercise, then practise the 20 verbs in each tense.</span></span>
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
          <div class="tc-footer"><span class="tc-level tc-level--grp">6 ejercicios</span><span class="tc-arrow">→</span></div>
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
