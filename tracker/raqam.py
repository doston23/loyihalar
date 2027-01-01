import re
s=open('../qor/raqam.py').read();i=s.index("    x=470");j=s.index("    q.text((1960,330)")
s=s[:i]+"    q.text((1135,H/2+6),'DOSTON',font=f(350),fill=c,anchor='mm')\n"+s[j:];s=s.replace("sys.argv[1].split('|')","('01','','','')")
exec(s)
