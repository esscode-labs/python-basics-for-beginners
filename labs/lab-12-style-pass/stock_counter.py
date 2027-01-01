# stock counter
s={}
def f(l):
  p=l.split()
  if len(p)==0:return []
  c=p[0].lower()
  if c=="add":
    if len(p)!=3:return ["Error: usage: add <name> <quantity>"]
    n=p[1].lower()
    if not p[2].isdigit() or int(p[2])<1:return ["Error: quantity must be a whole number above zero"]
    q=int(p[2]);s[n]=s.get(n,0)+q;return ["Added "+str(q)+" "+n+". Now "+str(s[n])+"."]
  elif c=="remove":
    if len(p)!=3:return ["Error: usage: remove <name> <quantity>"]
    n=p[1].lower()
    if not p[2].isdigit() or int(p[2])<1:return ["Error: quantity must be a whole number above zero"]
    q=int(p[2])
    if n not in s:return ["Error: unknown item "+n]
    if s[n]<q:return ["Error: not enough "+n+" (have "+str(s[n])+", asked "+str(q)+")"]
    s[n]=s[n]-q;x=s[n]
    if x==0:del s[n]
    return ["Removed "+str(q)+" "+n+". Now "+str(x)+"."]
  elif c=="report":
    if not s:return ["Stock is empty."]
    r=[]
    for k in sorted(s):r.append(k+": "+str(s[k]))
    r.append("Total: "+str(sum(s.values())));return r
  else:return ['Error: unknown command "'+p[0]+'"']
while True:
  try:l=input()
  except EOFError:break
  if l.strip().lower()=="quit":
    print("Bye.");break
  for t in f(l):print(t)
