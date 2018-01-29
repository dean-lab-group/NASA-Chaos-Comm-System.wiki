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

# New file
fh = open(filename.replace('.md', '_new.md'), 'w')

cnt = 1
for line in lines:
    my_search = re.search('data:image.+base64,(.+)', line)
    if my_search:
        # Grab b64 of binary image.
        image = my_search.group(1)
        # Make sure we matched the right stuff.
        #print(image[0:80])

        # Create image path where we want to save images.
        image_path = 'img/image_%d.jpg' % cnt

        # Create filehandle and write binary data to file.
        with open(image_path, 'wb') as fh:
            fh.write(base64.b64decode(image))

        # Fix Markdown doc by inserting path to image.
        line = line.replace('![](data:image/*;base64,'+image, '![image_%d.jpg](%s)' % (cnt, image_path))
        cnt += 1
    # Write fixed MD line back to a file.
    fh.write(line)

fh.close()

