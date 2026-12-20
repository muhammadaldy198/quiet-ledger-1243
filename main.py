import os
import re
i, = os.listdir('/input')
print(sum(map(int, re.findall('took=(\d+)ms', open('/input/'+i).read()))), file = open('/output/'+i[:-2]+'out', 'w'))
