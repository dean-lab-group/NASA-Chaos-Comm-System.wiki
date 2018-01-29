# coding=utf-8
import base64
import re
import sys

images = list()

try:
    filename = sys.argv[1]
except IndexError:
    filename = 'Hardware-Setup.md'

with open(filename) as fh:
    lines = fh.readlines()

fh = open(filename.replace('.md', 'new.md'), 'w')

cnt = 1
for line in lines:
    my_search = re.search('data:image.+base64,(.+)', line)
    if my_search:
        image = my_search.group(1)
        #images.append(image)
        #print(image[0:80])
        image_path = 'img/image_%d.jpg' % cnt
        #with open(image_path, 'wb') as fh:
        #    fh.write(base64.b64decode(image))
        line = line.replace('![](data:image/*;base64,'+image, '![image_%d.jpg](%s)' % (cnt, image_path))
        #print(replacement)
        cnt += 1
    fh.write(line)

fh.close()

