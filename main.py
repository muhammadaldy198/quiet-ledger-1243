
import os
import re
T, = os.listdir('/input');
print(sum(map(int, re.findall('took=(\d+)ms', open('/input/'+T).read()))), file = open('/output/'+T[: -2]+'out','w'))