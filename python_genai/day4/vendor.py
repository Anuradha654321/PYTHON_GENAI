# Task
# -------
import time

class product_test:
  def __init__(self,vName,vGST):
    self.vName = vName
    self.vGST = vGST
    print(f'Vendor - {self.vName} Enrollment is Done')
  def billing(self,pName,pCost=0.0,pQty=0):
    self.pName = pName
    self.pCost = pCost
    self.pQty = pQty
    self.total = self.pCost * self.pQty
    self.tax = self.total * 0.18
    self.gs = self.total + self.tax
    with open('product_info.log','a') as wobj:
      wobj.write(f'Vendor:{self.vName}\t GST:{self.vGST}\t')
      wobj.write(f'Product:{self.pName}\t BillingCost(include GST):{self.gs}\t')
      wobj.write(f'Billing date:{time.ctime()}\n')