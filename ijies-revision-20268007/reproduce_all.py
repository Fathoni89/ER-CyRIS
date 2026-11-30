from pathlib import Path
import shutil,tempfile,subprocess,sys,json
root=Path(__file__).resolve().parent
out=root/'reproduced';out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as td:
 work=Path(td)
 for name in ['fixtures_31','fixtures_4','m4_contract']:shutil.copytree(root/name,work/name)
 shutil.copy(root/'fixtures_tambahan_konflik.py',work/'fixtures_tambahan_konflik.py');(work/'hasil').mkdir()
 jobs=[('original31',work/'fixtures_31/run_cases.py'),('supplementary4',work/'fixtures_4/audit_cakupan.py'),('conflict4',work/'fixtures_tambahan_konflik.py'),('m4contract',work/'m4_contract/run_verification.py')]
 logs=[]
 for label,script in jobs:
  r=subprocess.run([sys.executable,str(script)],capture_output=True,text=True)
  (out/(label+'.txt')).write_text(r.stdout+r.stderr)
  if r.returncode:raise SystemExit(label+' failed; inspect reproduced/'+label+'.txt')
  logs.append(label)
 r=subprocess.run([sys.executable,'-m','unittest','discover','-s',str(work/'m4_contract/tests'),'-v'],capture_output=True,text=True)
 (out/'unit_tests.txt').write_text(r.stdout+r.stderr)
 if r.returncode:raise SystemExit('unit tests failed')
 for label,f in [('original31',work/'fixtures_31/results.json'),('supplementary4',work/'fixtures_4/hasil_audit.json'),('conflict4',work/'hasil/fixtures_konflik_hasil.json'),('m4contract',work/'m4_contract/hasil/summary.json')]:shutil.copy(f,out/(label+'.json'))
 print('All constructed routing batches completed; see reproduced/. No operational data used.')
