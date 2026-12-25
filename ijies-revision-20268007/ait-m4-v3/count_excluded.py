"""Post hoc descriptive count: attack-annotated windows removed by the
unparseable-request rule. Reads the archives only; nothing is rescored."""
import sys, zipfile, requests
sys.dont_write_bytecode = True  # keep the frozen repo folder clean
sys.path.insert(0, '/content/ER-CyRIS/ijies-revision-20268007/ait-m4-v3')
import run_m4 as m

rec = requests.get('https://zenodo.org/api/records/19483937', timeout=90).json()
md5 = {f['key']: f['checksum'][4:] for f in rec['files']}
for sim in ('harrison', 'wilson'):
    m.C[sim] = None
    with zipfile.ZipFile(m.obtain(sim, md5[sim + '_no-pcaps.zip'])) as z:
        a = m.scan(z, None)
    bad = set(a['menit_terdampak'])
    pos = [v for v in a['jendela'] if v['acuan_ada_baris_berlabel']]
    out = [v for v in pos if v['menit_utc'] in bad]
    print(sim,
          '| annotated windows excluded:', len(out), 'of', len(pos),
          '| annotated lines excluded:', sum(v['jumlah_baris_berlabel'] for v in out),
          'of', sum(v['jumlah_baris_berlabel'] for v in pos),
          '| annotated lines not parsed:', a['baris_berlabel_tidak_terpetakan'])
