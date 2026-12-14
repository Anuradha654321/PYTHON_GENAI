def connect(args):
  class Connection:
    def __init__(self,args):
      self.args = args
    def method1(self):
      return "Query-1"
    def method2(self):
      return self.args,"STDOUT"
  obj = Connection(args)
  return obj

import sqlite3
conn = sqlite3.connect('emp.db')
if not (conn):
  print('DB connection is failed')
  exit()
sth = conn.cursor()
sth.execute("create table emp(eid INT,ename TEXT,edept TEXT,eplace TEXT,ecost INT)")