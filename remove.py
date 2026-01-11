from bs4 import BeautifulSoup
import re
import argparse

with open("{}.html".format("app1"), "r", encoding="utf-8") as file:
    html_content = file.read()


soup = BeautifulSoup(html_content, "html.parser")

# unique tags
uniq=[]
for tag in soup.find_all():
    if tag.name not in uniq:
        uniq.append(tag.name)

print(uniq)
[
# 'p',
# 'a',
# 'h2',
'ul',
'li',
'img',
'code',
'pre',
'table',
'thead',
'tr',
'th',
'tbody',
'td',
# 'h3',
'br',
'b',
]

# CLEAN UP

'''
remove b i  
'''
for pre_tag in soup.find_all():
    # print(p)
    for tag in pre_tag.find_all(["b", "strong", "i",]):
        tag.unwrap()
    # print(p)

# FIND

'''
find h1 h2 h3 h4 h5 h6 
'''
# for tag in soup.find_all(["h1","h2","h3","h4","h5","h6"]):
#     print(tag)


'''
find p 
'''
for p in soup.find_all("p"):
    for tag in p.find_all(["code"]):
        tag.unwrap()
    # print(p)

'''
find a
'''
for a in soup.find_all(["a"],href=True):
        # tag.unwrap()
        # print(a.text)
        # print(a['href'])
        pass


'''
find ul,li,ol
'''
for a in soup.find_all(["ul","li","ol"]):
        # tag.unwrap()
        print(a)

