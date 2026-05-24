import json
import os

classes = []
imgpath = 'VOCdevkit/JPEGImages'
jsonpath = 'VOCdevkit/Annotations_json'
txtpath = 'VOCdevkit/txt'

os.makedirs(txtpath, exist_ok=True)

for fname in os.listdir(jsonpath):
    if not fname.endswith('.json'):
        continue
    with open(os.path.join(jsonpath, fname), 'r', encoding='utf-8') as f:
        data = json.load(f)
    h, w = data['imageHeight'], data['imageWidth']
    lines = []
    for shape in data['shapes']:
        if shape['shape_type'] != 'rectangle':
            continue
        label = shape['label']
        if label not in classes:
            classes.append(label)
        cls_id = classes.index(label)
        pts = shape['points']
        x1, y1 = pts[0]
        x2, y2 = pts[1]
        xmin = min(x1, x2)
        xmax = max(x1, x2)
        ymin = min(y1, y2)
        ymax = max(y1, y2)
        xc = ((xmin + xmax) / 2) / w
        yc = ((ymin + ymax) / 2) / h
        bw = (xmax - xmin) / w
        bh = (ymax - ymin) / h
        lines.append(f'{cls_id} {xc:.6f} {yc:.6f} {bw:.6f} {bh:.6f}')
    base = os.path.splitext(fname)[0]
    with open(os.path.join(txtpath, base + '.txt'), 'w') as f:
        f.write('\n'.join(lines))
    print(f'{fname} -> {base}.txt')

print(f'Classes: {classes}')
