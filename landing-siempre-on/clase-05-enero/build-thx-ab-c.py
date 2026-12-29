# -*- coding: utf-8 -*-
"""Dos thank you fijas para la clase del 5/1: una para A y B (grupo high ticket) y otra para C (grupo low ticket).

   Salen de la thank you de registro, que ya tiene la fecha del 5/1. Cada una lleva un solo grupo de
   WhatsApp, sin depender de la etapa que guarda el navegador.

   Entra : nfm-clase-paga/thankyou-registro-sin-popup.html
   Sale  : landing-siempre-on/clase-05-enero/thankyou-ab.html  y  thankyou-c.html
           entregas-ghl/thx-05ene-AB-bloque-ghl.html  y  thx-05ene-C-bloque-ghl.html

   Correr desde la raíz del repo:  python3 landing-siempre-on/clase-05-enero/build-thx-ab-c.py
"""
import io

SRC = 'nfm-clase-paga/thankyou-registro-sin-popup.html'
D = 'landing-siempre-on/clase-05-enero/'
HT = 'https://go.wha.link/clase-05-01-ht'
LT = 'https://go.wha.link/clase-05-01-lt'

LINEA_WA_C = ("      /* Grupo de la etapa C (low ticket). Si la persona viene de la C, el botón va acá. */\n"
              "      wa_c:'" + LT + "',\n")
LOGICA_C = ("  /* Etapa C → grupo low ticket (sin abrir la app con código: va por el link web). */\n"
            "  if(ETAPA === 'C' && clase.def.wa_c){ WA = clase.def.wa_c; WA_CODIGO = ''; }\n")

base = io.open(SRC, encoding='utf-8').read()
for parte in (LINEA_WA_C, LOGICA_C):
    assert base.count(parte) == 1, 'no está en la base: ' + parte[:60]
base = base.replace(LINEA_WA_C, '').replace(LOGICA_C, '')


def bloque(html):
    L = html.split('\n')
    a = next(i for i, l in enumerate(L) if 'DESDE ACÁ EMPIEZA' in l)
    b = next(i for i, l in enumerate(L) if 'HASTA ACÁ EL CUSTOM CODE' in l)
    return '\n'.join(L[a:b + 1]) + '\n'


for nombre, grupo, etiqueta, ghl in [
    ('thankyou-ab.html', HT, 'etapas A y B · grupo high ticket', 'thx-05ene-AB-bloque-ghl.html'),
    ('thankyou-c.html', LT, 'etapa C · grupo low ticket', 'thx-05ene-C-bloque-ghl.html'),
]:
    s = base.replace(HT, grupo)
    s = s.replace('Versión FIJA de la clase del martes 5 de enero',
                  'Versión FIJA de la clase del martes 5 de enero (' + etiqueta + ')', 1)
    otro = LT if grupo == HT else HT
    assert otro not in s, nombre + ' tiene el grupo equivocado'
    assert s.count(grupo) == 3, nombre + ': el grupo tendría que aparecer 3 veces (botón, wa y fallback)'
    io.open(D + nombre, 'w', encoding='utf-8').write(s)
    io.open('entregas-ghl/' + ghl, 'w', encoding='utf-8').write(bloque(s))
    print('escrito', D + nombre, 'y', 'entregas-ghl/' + ghl)
