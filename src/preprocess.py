from pathlib import Path
import duckdb,json
files=sorted(Path('202609-citibike-tripdata').glob('202609-citibike-tripdata_*.csv'))
assert len(files)==5
db=duckdb.connect()
q=db.execute
q("set threads=5")
q("set memory_limit='4GB'")
db.read_csv(list(map(str,files)),all_varchar=True,filename=True).create_view('raw')
q("""create table r as select *,try_cast(started_at as timestamp) s,try_cast(ended_at as timestamp) e,
try_cast(start_lng as double) x,try_cast(start_lat as double) y,try_cast(end_lng as double) u,try_cast(end_lat as double) v,
epoch(e-s)/60 m from raw""")
def rows(sql):return q(sql).fetchall()
def one(sql):return rows(sql)[0]
a={'bytes':sum(f.stat().st_size for f in files),'files':dict(rows('select filename,count(*) from r group by 1'))}
cols=[i[0] for i in q('select * from raw limit 0').description][:-1]
a['missing']=dict(zip(cols,one('select '+','.join('count(*)-count('+c+')' for c in cols)+' from r')))
a['raw'],unique,*a['range']=one("select count(*),count(distinct ride_id),min(s),max(s),min(e),max(e) from r")
a['duplicates']=a['raw']-unique-a['missing']['ride_id']
assert not a['duplicates']
q("""create macro valid(x,y) as coalesce(x between -74.3 and -73.65 and y between 40.45 and 41,false);
create macro sep(t) as (t>='2026-09-01' and t<'2026-10-01');
create macro wk(t) as (isodow(t)>5)::int""")
for cond in ['s is null or e is null','not sep(s)','m<0','m=0','m>1440','not valid(x,y)','not valid(u,v)','s::date<>e::date','not sep(e)']:
 a[cond]=one('select count(*) from r where '+cond)[0]
q("""create temp table aliases as with pts as
(select start_station_id id,start_station_name n,x,y from r union all select end_station_id,end_station_name,u,v from r),
st as (select id,mode(n) n,round(median(x),6) x,round(median(y),6) y,count(*) c from pts group by id)
select b.id from_id,a.id to_id,b.c from st a join st b using(n,x,y) where a.id=b.id||'0' and contains(b.id,'.')""")
a['alias_pairs'],a['recoded_events']=one('select count(*),sum(c) from aliases')
for col in ['start_station_id','end_station_id']:
 q(f'update r set {col}=to_id from aliases where {col}=from_id')
q("""create table t as select s,e,m,case when valid(x,y) then start_station_id end i,
case when valid(u,v) then end_station_id end j,x,y,u,v,start_station_name n,end_station_name l,
member_casual g,rideable_type b,wk(s) w,hour(s) h,isodow(s) d from r where sep(s) and m>0 and ride_id is not null""")
q('create table returns_sep as select end_station_id j,end_station_name l,u,v,e from r where valid(u,v) and sep(e) and m>0 and ride_id is not null')
q('drop table r')
a['kept'],a['origins'],a['destinations'],a['paired'],a['loops']=one("select count(*),count(i),count(j),count(*) filter(where i is not null and j is not null),sum(i=j) from t")
a['days']=rows("select d,count(distinct s::date),count(*) from t group by d order by d")
a['types']=rows("select g,b,w,count(*),median(m) from t group by all order by all")
print(a,flush=True)
q("""create view events as select i,n,x,y,s z,1 o from t where i is not null union all
select j,l,u,v,e,0 from returns_sep where j is not null and sep(e)""")
stations=rows("""select i,mode(n order by n),round(median(x),6),round(median(y),6),count(distinct n),round(max(x)-min(x),5),round(max(y)-min(y),5) from events group by i order by i""")
a['stations']=len(stations)
a['multiple_names']=sum(r[4]>1 for r in stations)
a['wide_span_deg_0.01']=sum(max(r[5:])>.01 for r in stations)
a['NJ_codes']=one("select count(*) from events where regexp_matches(i,'^(JC|HB)')")[0]
a['bbox']=one('select min(x),max(x),min(y),max(y) from events')
a['events']=one('select sum(o),sum(1-o) from events')
q("""create table od as select w,h,i,j,count(*) c from t where i is not null and j is not null group by all""")
for k in ['i','j']:
 assert not rows(f"""(select w,h,{k},count(*) from t where i is not null and j is not null group by all)
 except (select w,h,{k},sum(c) from od group by all)""")
data=dict(stations=stations,days=[r[1] for r in a['days']],hour=rows('select d,h,g,count(*) from t group by all order by all'),
events=rows('select wk(z),hour(z),i,sum(o),sum(1-o) from events group by all order by all'),
od=rows("""select w,h,i,j,c,sum(c) over(partition by w,h) from od where i<>j qualify row_number() over(partition by w,h order by c desc,i,j)<=20 order by w,h,c desc,i,j"""),
types=a['types'],cdf=rows("select g,least(61,ceil(m)),count(*) from t group by all order by all"))
assert sum(r[-1] for r in data['hour'])==a['kept']==sum(r[-1] for r in data['cdf'])
Path('outputs/data_audit.json').write_text(json.dumps(a,default=str,indent=2))
Path('data/processed/pulse.json').write_text(json.dumps(data,separators=(',',':')))
print(list(a.items())[-7:])
