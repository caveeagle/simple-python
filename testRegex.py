
import re

test_string = "https://www.free.formatter.com/regex/tes-ter.html"

pattern = r"\/\/([^/]+)"

match = re.search(pattern,test_string)

if(not match):
    print("Don't found matches")
else:
    sites_string = match.group(1)
    print(sites_string)
    


