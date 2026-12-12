"""Rebuild assets/ from the two source files. Usage:
python3 tools/build-assets.py <film.mp4> <case-study.pptx>   (needs ffmpeg + Pillow)"""
import sys, subprocess, zipfile, io, os
from PIL import Image

film, deck = sys.argv[1], sys.argv[2]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
z = zipfile.ZipFile(deck)

def frame(t):
    png = subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',film,'-frames:v','1','-f','image2pipe','-c:v','png','-'],
                         check=True, capture_output=True).stdout
    return Image.open(io.BytesIO(png)).convert('RGB')

def media(name):
    return Image.open(io.BytesIO(z.read('ppt/media/' + name))).convert('RGB')

def crop(im, box):          # box = fractions (left, top, right, bottom)
    w, h = im.size
    return im.crop((round(box[0]*w), round(box[1]*h), round(box[2]*w), round(box[3]*h)))

def save(name, im, widths):
    for w in widths:
        w = min(w, im.width)
        r = im.resize((w, round(im.height*w/im.width)), Image.LANCZOS)
        r.save(f'{root}/img/{name}-{w}.webp', quality=82, method=6)
    print(name, im.size, [min(w, im.width) for w in widths])

# name: (source image, output widths). Crops only remove burned-in captions / logo bugs.
save('night',    frame(0.0),  [800, 1280, 1920])
save('house',    crop(frame(3.4), (0, 0, 1, 1)), [640, 1100, 1920])
save('family',   frame(13.15), [800, 1280, 1920])
save('window',   frame(14.0), [640, 1100, 1920])
save('question', crop(frame(25.4), (0, 0, 1, .77)), [640, 1100, 1920])
save('reveal',   crop(frame(39.3), (0, 0, 1, .79)), [800, 1280, 1920])
save('panels',   crop(frame(45.4), (.20, .21, 1, .775)), [640, 1100, 1536])
save('inverter', crop(media('image5.jpg'), (.32, .02, .65, .76)), [360, 549])
save('battery',  crop(media('image5.jpg'), (.55, .40, .91, .93)), [360, 599])
save('endcard',  media('image6.png'), [640, 1100])

# character-continuity plates: same two characters in three different shots
save('boy-a', crop(frame(13.15), (.16, .45, .30, .70)), [269])
save('boy-b', crop(frame(14.0), (.61, .18, .87, .65)), [420])
save('boy-c', crop(frame(39.3), (.17, .40, .33, .70)), [307])
save('dad-a', crop(frame(7.6),  (.42, .22, .58, .52)), [307])
save('dad-b', crop(frame(13.15), (.40, .17, .57, .48)), [326])
save('dad-c', crop(frame(39.3), (.40, .12, .57, .43)), [326])

frame(60.0).save(f'{root}/img/poster.jpg', quality=84)
frame(0.0).resize((1200, 675), Image.LANCZOS).crop((0, 22, 1200, 652)).save(f'{root}/img/og.jpg', quality=84)
# stream copy only: moves the index to the front, does not re-encode
subprocess.run(['ffmpeg','-v','error','-y','-i',film,'-c','copy','-movflags','+faststart',f'{root}/video/esam-residential-solar.mp4'], check=True)
