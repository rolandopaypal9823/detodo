# -*- coding: utf-8 -*-
"""Clase del martes 5 de enero de 2027: solo fechas y links (lo de siempre).

   Sale de las landings A y B del 22/12 y de la thank you del 22/12.
   Cambia fechas, UTMs, la clave del aviso de entrada y los grupos de WhatsApp.
   Las frases de "última clase del año" pasan a "primera clase del año", porque el 5/1 dejan de ser ciertas.

   Entra : landing-siempre-on/clase-22-diciembre/index-popup.html y index-popup-b.html
           nfm-clase-paga/thankyou-oto.html (se edita en el lugar, como cada clase)
   Sale  : landing-siempre-on/clase-05-enero/index-popup.html y index-popup-b.html
           nfm-clase-paga/thankyou-oto.html (después correr gen-thankyou-sin-popup.py)

   Correr desde la raíz del repo:  python3 landing-siempre-on/clase-05-enero/build-desde-22dic.py
"""
import io

SRC = 'landing-siempre-on/clase-22-diciembre/'
DST = 'landing-siempre-on/clase-05-enero/'
WA_HT = 'https://go.wha.link/clase-05-01-ht'   # etapas A y B (high ticket)
WA_LT = 'https://go.wha.link/clase-05-01-lt'   # etapa C (low ticket)


def rep(s, a, b, n=None):
    c = s.count(a)
    assert c > 0, 'no está: ' + a
    if n is not None:
        assert c == n, '%s aparece %d veces, esperaba %d' % (a, c, n)
    return s.replace(a, b)


COMUNES = [
    ('Última clase del año con', 'Primera clase del año con', 1),
    ('Última clase en vivo del año', 'Primera clase en vivo del año', 3),
    ('La última clase del año empieza en', 'La primera clase del año empieza en', 1),
    ('Es la última clase en vivo del año', 'Es la primera clase en vivo del año', 2),
    ('Reservá tu lugar · última clase del año', 'Reservá tu lugar · primera clase del año', 1),
    ('AVISO DE ENTRADA · última clase del año', 'AVISO DE ENTRADA · primera clase del año', 1),
    ('Clase del martes 22 de diciembre', 'Clase del martes 5 de enero', 1),
    ('Mar 22 dic', 'Mar 5 ene', 1),
    ('>martes 22<', '>martes 5<', 1),
    ('Martes 22 de diciembre', 'Martes 5 de enero', 2),
    ('no pagues el precio de este año.', 'no pagues el precio de 2026.', 1),
    ('Este año lo sostuviste', 'En 2026 lo sostuviste', 1),
    ("FECHA: '2026-12-22',                       // martes 22 de diciembre",
     "FECHA: '2027-01-05',                       // martes 5 de enero", 1),
    ('nfm_aviso_22dic', 'nfm_aviso_05ene', None),
]

for nombre, utm_viejo, utm_nuevo, extra in [
    ('index-popup.html', 'clase-dic22-a', 'clase-ene05-a', [('>22 de diciembre<', '>5 de enero<', 1)]),
    ('index-popup-b.html', 'clase-dic22-b', 'clase-ene05-b',
     [('antes de empezar 2027.', 'en la primera semana de 2027.', 1)]),
]:
    s = io.open(SRC + nombre, encoding='utf-8').read()
    for a, b, n in COMUNES + extra:
        s = rep(s, a, b, n)
    s = rep(s, "'" + utm_viejo + "'", "'" + utm_nuevo + "'", 1)
    for viejo in ('22 de diciembre', 'Mar 22', 'última clase', '2026-12-22', 'dic22', 'antes de empezar 2027'):
        assert viejo not in s, nombre + ' todavía tiene: ' + viejo
    io.open(DST + nombre, 'w', encoding='utf-8').write(s)
    print('escrito', DST + nombre)

# ── thank you (base con pop-up; la sin pop-up se regenera con gen-thankyou-sin-popup.py) ──
T = 'nfm-clase-paga/thankyou-oto.html'
s = io.open(T, encoding='utf-8').read()
for a, b, n in [
    ('Versión FIJA de la clase del martes 22 de diciembre', 'Versión FIJA de la clase del martes 5 de enero', 1),
    ('https://go.wha.link/ultima-clase-22-12-de-neurociencia', WA_HT, 3),
    ('>martes 22<', '>martes 5<', 1),
    ('data-thx-fecha="diaNum">22<', 'data-thx-fecha="diaNum">5<', 1),
    ('>Diciembre 2026<', '>Enero 2027<', 1),
    ('SÓLO la clase del martes 22 de diciembre · Tu sistema para liderar 2027 (última clase del año, landings A y B).',
     'SÓLO la clase del martes 5 de enero · Tu sistema para liderar 2027 (primera clase del año, landings A y B).', 1),
    ("fecha:'2026-12-22', tema:'AR', utm:'clase-dic22-a',", "fecha:'2027-01-05', tema:'AR', utm:'clase-ene05-a',", 1),
    ("'dic22'].join", "'ene05'].join", 1),
    # grupo de la etapa C (low ticket)
    ("      wa:'" + WA_HT + "',\n",
     "      wa:'" + WA_HT + "',\n"
     "      /* Grupo de la etapa C (low ticket). Si la persona viene de la C, el botón va acá. */\n"
     "      wa_c:'" + WA_LT + "',\n", 1),
    ("  var WA_PROPIO = !!(WA_CODIGO || clase.def.wa);\n",
     "  var WA_PROPIO = !!(WA_CODIGO || clase.def.wa);\n"
     "  /* Etapa C → grupo low ticket (sin abrir la app con código: va por el link web). */\n"
     "  if(ETAPA === 'C' && clase.def.wa_c){ WA = clase.def.wa_c; WA_CODIGO = ''; }\n", 1),
]:
    s = rep(s, a, b, n)
for viejo in ('ultima-clase-22-12', '2026-12-22', 'dic22', 'martes 22'):
    assert viejo not in s, 'la thank you todavía tiene: ' + viejo
io.open(T, 'w', encoding='utf-8').write(s)
print('escrito', T)
