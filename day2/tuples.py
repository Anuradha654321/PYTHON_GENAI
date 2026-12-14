# tuple is immutable

rec=('101,raj,sales,vzg,1000','102,tom,hr,bglore,2000','103,leo,prod,mumbai,3000','104,shan,sales,hyd,4000','105,bibu,prod,chennai,5000')
t=0
for i in rec:
   eid,ename,edept,eloc,ecost = i.split(',')
   print(f'emp name:{ename.title()}\t city :{eloc.upper()}')
   t=t+int(ecost)
else:
   print('-'*45)
   print(f'sum of emp cost:{t}')

# import <module>    tuple to list,do some operations,convert to tuple again
con=('/etc/f1','/etc/f2', '/etc/f3')

l=list(con)
l.pop()
l.append('f1.cong')
l.insert(0,'etc/hosts')
con=tuple(l)
print(con)



infra1=['Linux','bash','root','home']
infra2=['ol5','ksh','usera','bobram','13']
infra=list(infra1)

print(infra)


# list of tuples
t=([],[])
t[0].append('item1')
t[1].append('item2')

print(t) 








