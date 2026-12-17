from PIL import Image
p = r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_shot_full.png'
im = Image.open(p)
print(im.size)
W, H = im.size
segs = [(0,0,W,2300),(0,2300,W,4600),(0,4600,W,6900),(0,6900,W,H)]
for i, box in enumerate(segs):
    im.crop(box).resize((int((box[2]-box[0])*0.75), int((box[3]-box[1])*0.75))).save(r'D:/PS_wb/.workbuddy/workbuddy-backup/deliverables/trading-agent/_seg%d.png' % i)
print('done')