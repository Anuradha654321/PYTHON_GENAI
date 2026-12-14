# regular expression
# search
# substitute
# split
#               //regx operations
# in python  --> re module
# search----->re.search()  -->re.search('pattern_str','input_str',re,1)--->returns obj
            # -->re.findall('pattern_str','input_str',re,1) ---> returns list of all matches

import re
print(re.search('sales','101 ,raj,sales,pune'))

# regx chars
# 1.basic regular expression------single pattern
# $,*,[],^,?
# 2.extended regular expression------multiple patterns
# | () +{}


print(re.search('^sales','sales,101 ,raj,sales,pune'))
print(re.search('sales$','101 ,raj,$sales,pune,sales'))
print(re.search('sales$','101 ,raj,$sales,pune,sales,'))
print(re.search('$sales','101 ,raj,sales,pune,sales'))

print(re.findall('sales','101 ,raj,sales,pune,sales,sales,sales'))