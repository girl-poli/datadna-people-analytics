import csv,zipfile,sys,json,datetime as d,calendar
from collections import defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
source=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'data/raw'
z=zipfile.ZipFile(source) if source.is_file() else None
out=ROOT/'data/processed'
out.mkdir(parents=True,exist_ok=True)
def read(name):
    if z is None:
        with (source/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            return list(csv.DictReader(f))
    with z.open(next(n for n in z.namelist() if n.endswith('/'+name+'.csv') or n==name+'.csv')) as f:
        return list(csv.DictReader((x.decode('utf-8-sig') for x in f)))
def idx(name,key): return {r[key]:r for r in read(name)}
loc=idx('dim_location','location_id'); job=idx('dim_job','job_id'); grade=idx('dim_grade','grade_id'); emp=idx('dim_employee','employee_id'); snaps=defaultdict(list)
for s in read('fact_headcount_monthly'): snaps[s['employee_id']].append(s)
for ss in snaps.values(): ss.sort(key=lambda s:s['month_end_date'])
def profile(j):
    g=int(j['grade_id']); m=j['is_manager']=='TRUE'
    return 'Strategic' if g>=7 else 'Management' if m and g>=4 else 'Supervision' if m else 'Specialists' if g>=3 else 'Operational'
def dims(j,l):
    j=job[j]; l=loc[l]; return [j['job_family'],j['job_title'],profile(j),l['region'],l['site_name'],l['site_type']]
def date(s): return d.date.fromisoformat(s)
end=date('2026-09-30')
def outcome(e,start,ss):
    t=date(e['termination_date']) if e['termination_date'] else None
    days=(t-start).days if t else None
    follow=(end-start).days
    ratings=[s['performance_rating'] for s in ss if start<=date(s['month_end_date'])<=start+d.timedelta(days=365) and s['performance_rating'] not in ('Not Yet Rated','')]
    return [start.isoformat(),days,follow,e['leaver_type'],e['leaver_reason'],ratings[-1] if ratings else '',e['contract_type'],ss[0]['manager_employee_id'] if ss else '']
coh=[]
for id,e in emp.items():
    if not '2024-01-01'<=e['hire_date']<='2026-09-30': continue
    ss=snaps[id]; s=ss[0] if ss else e
    coh.append([e['recruitment_source'],*dims(s['job_id'],s['location_id']),*outcome(e,date(e['hire_date']),ss)])
req=[]; internal=[]
for r in read('fact_recruitment'):
    id=r['hired_employee_id']; e=emp.get(id); ss=snaps.get(id,[]); match=[]
    if e and r['recruitment_source']=='Internal' and r['filled_date']:
        match=[s for i,s in enumerate(ss) if i>0 and s['month_end_date']>=r['filled_date'] and s['job_id']==r['job_id'] and s['location_id']==r['location_id'] and (ss[i-1]['job_id'],ss[i-1]['location_id'])!=(s['job_id'],s['location_id'])]
        if match and (date(match[0]['month_end_date'])-date(r['filled_date'])).days<=120:
            s=match[0]; start=date(s['month_end_date']); internal.append(['Internal',*dims(r['job_id'],r['location_id']),*outcome(e,start,[x for x in ss if x['month_end_date']>=s['month_end_date']])])
    manager=(match[0]['manager_employee_id'] if match else ss[0]['manager_employee_id'] if ss and r['recruitment_source']!='Internal' else '')
    req.append([r['recruitment_source'],*dims(r['job_id'],r['location_id']),r['opened_date'],r['status'],int(r['days_to_fill']) if r['days_to_fill'] else None,*[int(r[k]) for k in ['applications','screened','interviewed','offers','offers_accepted']],manager,e['contract_type'] if e else '',r['filled_date']])
last=defaultdict(int)
for ss in snaps.values():
    for s in ss:
        if s['month_end_date']=='2026-09-30' and s['headcount_flag']=='TRUE':last[s['location_id']]+=1
sites=[[l['site_name'],l['region'],l['site_type'],int(l['planned_headcount']),last[id]] for id,l in loc.items()]
data={'req':req,'coh':coh,'internal':internal,'sites':sites}
payload=json.dumps(data,separators=(',',':'),ensure_ascii=False)
(out/'recruitment.json').write_text(payload,encoding='utf8')
(ROOT/'frontend/assets/js/recruitment-data.js').write_text('window.PEOPLE_DATA='+payload.replace('</','<\\/')+';\n',encoding='utf8')
print(len(req),len(coh),len(internal),len(sites))
