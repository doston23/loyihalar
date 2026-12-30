import sys,os,time,concurrent.futures as cf,pyarrow as pa,pyarrow.fs as fs,pyarrow.parquet as pq,pyarrow.compute as pc
th,ty=sys.argv[1:3];X0,X1,Y0,Y1=69.112,69.535,41.148,41.432
px=os.environ.get('HTTPS_PROXY');ca='/root/.ccr/ca-bundle.crt'
S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=px,tls_ca_file_path=ca)
base=f'overturemaps-us-west-2/release/2026-12-16.0/theme={th}/type={ty}';F=[i.path for i in S.get_file_info(fs.FileSelector(base)) if i.size];print(ty,len(F),flush=True);t0=time.time()
def one(p):
    f=pq.ParquetFile(S.open_input_file(p));m=f.metadata;ix={m.schema.column(i).path:i for i in range(m.num_columns)};c=[ix['bbox.'+k] for k in('xmin','xmax','ymin','ymax')];g=[]
    for r in range(m.num_row_groups):
        a=[m.row_group(r).column(k).statistics for k in c]
        if a[0].min<=X1 and a[1].max>=X0 and a[2].min<=Y1 and a[3].max>=Y0:g.append(r)
    if not g:return None
    t=f.read_row_groups(g);b=t['bbox'].combine_chunks();q=lambda k:pc.struct_field(b,k)
    k=pc.and_(pc.and_(pc.less_equal(q('xmin'),X1),pc.greater_equal(q('xmax'),X0)),pc.and_(pc.less_equal(q('ymin'),Y1),pc.greater_equal(q('ymax'),Y0)));return t.filter(k)
with cf.ThreadPoolExecutor(24) as e:T=[t for t in e.map(one,F) if t is not None and t.num_rows]
T=pa.concat_tables(T,promote_options='default');pq.write_table(T,f'{ty}.parquet');print(ty,T.num_rows,round(time.time()-t0),'s')
