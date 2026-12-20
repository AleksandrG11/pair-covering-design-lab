import zipfile,itertools,hashlib,json,pathlib
P=pathlib.Path(__file__).resolve().parent
raw=(P/'irsi_public_source.zip').read_bytes();assert hashlib.sha256(raw).hexdigest()=='baba879c2874f0572ef7eae95f06ba9959c99a289706da0333d69563d781ca25'
z=zipfile.ZipFile(P/'irsi_public_source.zip');b=z.read('irsi-certificates-2026-09-25/covering-designs/C_41_7_2_42.txt')
blocks=[tuple(sorted(map(int,l.split()))) for l in b.decode().splitlines() if l.strip()]
assert len(blocks)==len(set(blocks))==42 and all(len(x)==len(set(x))==7 and all(1<=y<=41 for y in x) for x in blocks)
pairs={t for x in blocks for t in itertools.combinations(x,2)};assert pairs==set(itertools.combinations(range(1,42),2))
r=dict(status='passed',source='https://irsi.ai/records/irsi-certificates-2026-09-25.zip',source_sha256=hashlib.sha256(raw).hexdigest(),witness_path='irsi-certificates-2026-09-25/covering-designs/C_41_7_2_42.txt',witness_sha256=hashlib.sha256(b).hexdigest(),blocks=len(blocks),pairs_covered=len(pairs),credit='IRSI, public construction September 2026. Independent standard-library recheck; no third-party checker executed. Upper bound is not claimed as ours.')
(P/'c41_third_party_upper_recomputed.json').write_text(json.dumps(r,indent=2));print(json.dumps(r))
