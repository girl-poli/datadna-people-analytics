"""Aggregate planning baseline from official synthetic CSVs."""
from pathlib import Path
import json
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
def read(name): return pd.read_csv(ROOT/'data/raw'/f'{name}.csv')
def build():
 h=read('fact_headcount_monthly').merge(read('dim_employee')[['employee_id','termination_date','leaver_type']],on='employee_id',validate='many_to_one'); l=read('dim_location'); h['active']=h.headcount_flag.astype(str).str.upper().eq('TRUE'); h['pay']=h.base_salary_fte*h.fte; h['exit']=pd.to_datetime(h.termination_date).dt.to_period('M').eq(pd.to_datetime(h.month_end_date).dt.to_period('M')); h['vol']=h.exit & h.leaver_type.eq('Voluntary'); rows=[]
 for _,s in l.iterrows():
  a=h[h.location_id.eq(s.location_id)]; c=a[a.active & a.month_end_date.eq('2026-09-30')]; y=a[a.month_end_date.between('2025-10-01','2026-09-30')]; rows.append(dict(site=s.site_name,region=s.region,type=s.site_type,planned=int(s.planned_headcount),hc=len(c),fte=round(float(c.fte.sum()),4),pay=round(float(c.pay.sum()),2),months=int(y.active.sum()),exits=int(y.exit.sum()),vol=int(y.vol.sum())))
 d={'asof':'2026-09-30','period':'Oct 2025–Sep 2026','sites':rows}; text=json.dumps(d,ensure_ascii=False,allow_nan=False,separators=(',',':')); (ROOT/'data/processed/planning.json').write_text(text,encoding='utf-8'); (ROOT/'frontend/assets/js/planning-data.js').write_text('window.PLANNING_DATA='+text+';\n',encoding='utf-8'); return d
if __name__=='__main__': build()
