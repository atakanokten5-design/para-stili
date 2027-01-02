"""Film klasörlerini veri dosyalarından üretir: KAYNAKLAR.md, SCRIPT.md, voice/satirlar.json, voice/ses.json.
Kullanım: python uretim/metin/gen.py <repo kökü> [--kuyruk]   (veriler: aynı klasördeki filmler_*.py)
"""
import json, re, shutil, sys, os, importlib.util

ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SN_KELIME = 0.45          # sakız satırlarından ölçüldü (kırpma dahil)
ARA_ANLATICI, ARA_SKEC, BOLUM_SURE, SON_PAY = 0.35, 0.45, 2.8, 1.2
LISTE = 'https://listelist.com/eglenceli-ilginc-bilgiler/'
PERDELER = [1.12, 0.9, 1.05, 0.85]
# Characters get their own library voices (Turkish, ElevenLabs), not the narrator pitch-shifted (user: "karakter sesleri kötü").
# The film data's `perde` is only a hint: > 1.05 a lighter / female voice, < .95 a deep one, between: a relaxed male voice.
SESLER = {'acik': [('Deniz', '2w5twzryiFg9VNnXphRP'), ('Bade', 'yLicw52DLpAN2Snhr13z'), ('Ayse', '3TVN4XRI2DCgooGeRXCC'), ('Efe', 'nhdKQlPtAiGaPMemdVVb')],
          'orta': [('Cem', 'XGmF8ef40uAmGiSNFK6y'), ('Efe', 'nhdKQlPtAiGaPMemdVVb'), ('Murat', 'exRx32NL158PW5v9XGp1')],
          'kalin': [('Murat', 'exRx32NL158PW5v9XGp1'), ('Mustafa', 'TjttUIReS7ilMpFyC37H'), ('Cem', 'XGmF8ef40uAmGiSNFK6y')]}
def ses_sec(kimler, perde):
    out, used = {}, set()
    for i, k in enumerate(kimler):
        p = perde.get(k, PERDELER[i % 4])
        havuz = SESLER['acik' if p > 1.05 else 'kalin' if p < .95 else 'orta']
        ad, vid = next(((a, v) for a, v in havuz if v not in used), havuz[0])
        used.add(vid)
        # the puppet follows this field (user, 2026-12-15: a male puppet spoke with a woman's voice)
        out[k] = {'voice_id': vid, 'ad': ad, 'cinsiyet': 'kadin' if ad in ('Deniz', 'Bade', 'Ayse') else 'erkek'}
    return out

def yukle():
    filmler = []
    for ad in sorted(os.listdir(HERE)):
        if ad.startswith('filmler_') and ad.endswith('.py'):
            spec = importlib.util.spec_from_file_location(ad[:-3], os.path.join(HERE, ad))
            m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
            filmler += m.FILMLER
    return filmler

BR = re.compile(r'\[([^|\]]+)\|([^\]]+)\]')
def ayir(t):
    soz = BR.sub(lambda m: m.group(1), t)
    alt = BR.sub(lambda m: m.group(2), t)
    return soz, (alt if alt != soz else None)

def is_shot(k): return re.match(r'^[a-z]\d\d$', k) is not None

def kur(f):
    lines, shots, t = [], [], 0.3
    n = {'L': 0, 'K': 0, 'D': 0}
    bolum_gecti = False
    bekleyen = None
    for e in f['akis']:
        k = e[0]
        if is_shot(k):
            bekleyen = (k, e[1]); continue
        if k == 'BOLUM':
            shots.append({'id': 'c00', 'desc': f"bölüm kartı: '1. BÖLÜM' / '{e[1]}'", 't0': round(t + .1, 1), 'lines': []})
            t += BOLUM_SURE; bolum_gecti = True; f['bolum'] = e[1]; continue
        kim, metin = k, e[1]
        soz, alt = ayir(metin)
        if bolum_gecti: p = 'D'
        elif kim == 'anlatici': p = 'L'
        else: p = 'K'
        n[p] += 1
        lid = f'{p}{n[p]:02d}'
        if bekleyen:
            shots.append({'id': bekleyen[0], 'desc': bekleyen[1], 't0': round(t, 1), 'lines': []}); bekleyen = None
        w = len(soz.split())
        row = {'id': lid, 'satir': lid, 'kim': kim, 'text': soz, 'plan': round(t, 1)}
        if alt: row['altyazi'] = alt
        lines.append(row)
        shots[-1]['lines'].append(lid)
        t += SN_KELIME * w + (ARA_ANLATICI if kim == 'anlatici' else ARA_SKEC)
    shots[0]['t0'] = 0.0
    for i, s in enumerate(shots):
        s['t1'] = shots[i + 1]['t0'] if i + 1 < len(shots) else round(t + SON_PAY, 1)
    return lines, shots, round(t + SON_PAY, 1)

def yaz(f):
    d = os.path.join(ROOT, 'stories', f['klasor'])
    if not os.path.exists(d):
        shutil.copytree(os.path.join(ROOT, 'stories', '_sablon'), d)
        shutil.rmtree(os.path.join(d, 'out'), ignore_errors=True)
    lines, shots, dur = kur(f)
    kelime = sum(len(l['text'].split()) for l in lines)
    # satirlar.json
    with open(os.path.join(d, 'voice', 'satirlar.json'), 'w', encoding='utf-8') as fh:
        fh.write('[\n' + ',\n'.join(' ' + json.dumps(l, ensure_ascii=False) for l in lines) + '\n]\n')
    # ses.json
    kimler = []
    for l in lines:
        if l['kim'] != 'anlatici' and l['kim'] not in kimler: kimler.append(l['kim'])
    if kimler:
        json.dump({'ayri_sesler': True, 'sesler': ses_sec(kimler, f.get('perde') or {}),
                   'not': 'Her karakter kendi kütüphane sesiyle üretilir (creative_generate_speech, voice_id); perde kaydırılmaz.'},
                  open(os.path.join(d, 'voice', 'ses.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # SCRIPT.md
    s = [f"# {f['baslik']} — çekim planı (taslak)", '',
         f"~{dur:.0f} sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · {kelime} kelime · döngü: son plan açılış sahnesine döner ve kararır; film "
         f"{shots[0]['id']} ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları "
         "`plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.", '',
         f"**Karar:** {f['karar']}", '', f"**Kanca:** {f['kanca']}", '', f"**Para açısı:** {f['para']}", '']
    if f.get('saygi'): s += [f"**Saygı / dikkat:** {f['saygi']}", '']
    s += ["**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; "
          "harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi "
          "harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.", '']
    if f.get('setler'): s += [f"**Set notu:** {f['setler']}", '']
    s += ['## Planlar', '', '| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |', '|---|---|---|---|---|']
    for sh in shots:
        s.append(f"| {sh['id']} | {sh['desc']} | {', '.join(sh['lines']) or '—'} | {sh['t0']:.1f} | {sh['t1']:.1f} |")
    s += ['', '## Metin', '', '| Satır | Kim | Plan (sn) | Metin | Altyazı |', '|---|---|---|---|---|']
    for l in lines:
        s.append(f"| {l['id']} | {l['kim']} | {l['plan']:.1f} | {l['text']} | {l.get('altyazi', '')} |")
    if kimler:
        s += ['', f"Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi)."]
    s += ['', '## Kartlar ve müzik', '',
          '- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).',
          f"- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif {f.get('motif', 'filme özgü dört nota')}.",
          '- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.']
    open(os.path.join(d, 'SCRIPT.md'), 'w', encoding='utf-8').write('\n'.join(s) + '\n')
    # KAYNAKLAR.md
    k = [f"# {f['baslik']} — kaynaklar", '',
         f"Konu kaynağı: listelist.com, \"35 eğlenceli bilgi\", madde {f['madde']} (\"{f['iddia']}\"). {f['karar']}", '',
         '| Olgu | Satır | Kaynak | Not |', '|---|---|---|---|']
    for o in f['olgular']:
        k.append('| ' + ' | '.join(o) + ' |')
    k += ['', '## Bağlantılar', ''] + [f'- {u}' for u in f['linkler']] + ['', f'- {LISTE}']
    k += ['', 'Not: olgular Aralık 2026 web aramalarındaki alıntılarla kontrol edildi. "kontrol" notlu satırlar yayından '
          'önce kaynağın kendisinden bir kez daha doğrulanmalı. Ekrandaki yazılar (kart, tabela, etiket) temsilidir.']
    open(os.path.join(d, 'KAYNAKLAR.md'), 'w', encoding='utf-8').write('\n'.join(k) + '\n')
    return dur, kelime, len(lines)

def kuyruk(filmler):
    p = os.path.join(ROOT, 'uretim', 'kuyruk.json')
    q = json.load(open(p, encoding='utf-8'))
    by = {f['madde']: f for f in filmler}
    for x in q['filmler']:
        f = by.get(x['madde'])
        if f and x['durum'] == 'bekliyor':
            x['klasor'] = f['klasor']; x['durum'] = 'metin'
            x['not'] = f['kisa'] + ' Metin, kaynaklar ve çekim planı hazır; setler yok (SCRIPT.md).'
    json.dump(q, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(p, 'a').write('\n')

if __name__ == '__main__':
    fl = yukle()
    for f in fl:
        dur, kel, n = yaz(f)
        print(f"{f['madde']:>2} {f['klasor']:<22} {n:>2} satır {kel:>3} kelime ~{dur:5.1f} sn  bölüm {next(s for s in kur(f)[1] if s['id']=='c00')['t0']}")
    if '--kuyruk' in sys.argv: kuyruk(fl)
