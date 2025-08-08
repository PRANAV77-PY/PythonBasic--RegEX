#Define a regularisation expression
import re

#check if the string starts with "the" and ends with 'Spain'

txt = "The rain in Spain"

x = re.search("^The.*Spain$",txt)

if x:
    print("YES! we have a match")
else:
    print("No match")

#practice

import re

txt = 'The rain in Spain'

x = re.search('^The.*Spain$',txt)

if x:
    print('Yes we have match')
else:
    print('no match')
