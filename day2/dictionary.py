# dict-collection of items-key:value
# not index based
# mutable
# dict key must be unique,value can duplicate
# {}
# dict={'key1':'value1','key2':'value2'}
# used in os environment,web scrapping,web form data,system property data,json object,metadata

dict={'anu':1,'bob':2}
print(dict)

# modify the data
# dic[oldkey]=updatevalue
dict['anu']=10
print(dict)


# dict[newkey]=value------adding new data
dict['vani']=3
print(dict)


# to delete nth record
dict.pop('vani')
print(dict)

# to check key is existing or not
# key in dictionary--->bool
print('anu' in dict)
print('vani' in dict)

# to get all keys
print(dict.keys())

# to get all values
print(dict.values())

e1={'eid':[101,102,103],  'ename':['a','b','c'], 'edept':['cse','ece','mech'],
    'eplace':{'p1':'bang','p2':'chennai'}}

print(e1['eid'][0])


# list of dic
dic=[{'os':'windows','vm.conf':'1','ipaddress':'192.168.1.1','port':'8080'}]
dic.append({'os':'linux','vm.conf':'2','ipaddress':'192.168.1.2','port':'9090'})
print(dic)


# get method in dictionary
# dict.get(key,defaultvalue)
print(dict.get('anu'))
print(dict.get('vani','not found'))










