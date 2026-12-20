import re,glob,os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=glob.glob(i+'/*.in')[0]
open(o+'/'+f[len(i)+1:-3]+'.out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(f).read())))))
