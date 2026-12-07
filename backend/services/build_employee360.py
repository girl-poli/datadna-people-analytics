from pathlib import Path
import pandas as pd, json
ROOT=Path(__file__).resolve().parents[2]
def build():
 def read(n): return pd.read_csv(ROOT/'data/raw'/f'{n}.csv').fillna('')
 e=read('dim_employee'); h=read('fact_headcount_monthly'); j=read('dim_job'); g=read('dim_grade'); l=read('dim_location')
 jobs={str(r.job_id):[r.job_title,r.job_family,str(r.grade_id)] for r in j.itertuples()}; grades={str(r.grade_id):[r.grade_code,r.level_name,*[int(getattr(r,f'band_{b}_{y}')) for y in ['2023_24','2024_25','2025_26','2026_27'] for b in ['min','max']]] for r in g.itertuples()}; sites={str(r.location_id):[r.site_name,r.site_type,r.region] for r in l.itertuples()}
 def ident(x): return str(int(x)) if x!='' else ''
 histories={}
 for r in h.sort_values('month_end_date').itertuples():
  histories.setdefault(str(r.employee_id),[]).append([r.month_end_date,ident(r.job_id),ident(r.location_id),ident(r.manager_employee_id),r.base_salary_fte,r.fte,r.contracted_hours_per_week,r.performance_rating,str(r.headcount_flag).lower()=='true',r.shift])
 employees={str(r.employee_id):[r.hire_date,r.termination_date,r.leaver_type,r.leaver_reason,r.recruitment_source,r.contract_type,histories.get(str(r.employee_id),[])] for r in e.itertuples()}
 out={'employees':employees,'jobs':jobs,'grades':grades,'sites':sites,'asof':'2026-09-30'}
 s=json.dumps(out,separators=(',',':'),ensure_ascii=True,allow_nan=False)
 (ROOT/'data/processed/employee360.json').write_text(s,encoding='utf-8'); (ROOT/'frontend/assets/js/employee360-data.js').write_text('window.EMPLOYEE360_DATA='+s+';',encoding='utf-8')
 return out
if __name__=='__main__': build()
