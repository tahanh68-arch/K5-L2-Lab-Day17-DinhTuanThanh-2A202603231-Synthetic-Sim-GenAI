"""Kiểm tra file nộp, XML và tính nhất quán nhãn CARLA; không chấm chất lượng thị giác."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.cvat import parse_xml  # noqa: E402
from simkit.labels import ROAD  # noqa: E402


def main():
    folder = ROOT / 'ai_images'
    images = sorted(p for p in folder.iterdir() if p.suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp'})
    if not 20 <= len(images) <= 30:
        raise ValueError('Cần 20–30 ảnh AI')
    groups = Counter()
    sizes = {}
    hashes = set()
    for path in images:
        match = re.fullmatch(r'g([1-5])_\d+\.(png|jpe?g|webp)', path.name)
        if not match:
            raise ValueError(f'Tên ảnh không theo nhóm: {path.name}')
        groups[match[1]] += 1
        with Image.open(path) as im:
            im.load()
            sizes[path.name] = im.size
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest in hashes:
            raise ValueError(f'Ảnh trùng nội dung: {path.name}')
        hashes.add(digest)
    if any(groups[str(g)] < 4 for g in range(1, 6)):
        raise ValueError('Mỗi nhóm cần ít nhất 4 ảnh')
    found = parse_xml(folder / 'boxes.xml', 'Day17-ai-images', sizes, ROAD)
    counts = Counter()
    small = []
    for name, boxes in found.items():
        if not boxes:
            raise ValueError(f'Ảnh chưa có box: {name}')
        for box in boxes:
            counts[box['label']] += 1
            x, y, r, b = box['bounds']
            if min(r-x, b-y) < 20:
                small.append(name)
    if small:
        raise ValueError(f'Box dưới 20 px cần rà lại: {small}')
    prompts = json.loads((folder / 'prompts.json').read_text(encoding='utf-8'))
    records = prompts['images']
    if len(records) != len(sizes) or {r['file'] for r in records} != sizes.keys():
        raise ValueError('Prompt và danh sách ảnh không khớp')
    if not all(row['prompt'].strip() for row in records):
        raise ValueError('Thiếu prompt')
    review_path = ROOT / 'report/carla_review.md'
    review = review_path.read_text(encoding='utf-8')
    names = re.findall(r'^## \d+\. (\w+\.png)', review, re.M)
    if len(names) != 30 or len(set(names)) != 30:
        raise ValueError('Review phải có đúng 30 ảnh khác nhau')
    for heading in ('Hiện trạng', 'Nhận xét nhãn', 'Cần cải thiện kịch bản'):
        if len(re.findall(rf'^- {heading}:\s*\S.*$', review, re.M)) != 30:
            raise ValueError(f'Thiếu nhận xét: {heading}')
    for link in re.findall(r'!\[[^\]]*\]\(([^)]+)\)', review):
        if not (review_path.parent / link).is_file():
            raise ValueError(f'Ảnh review không tồn tại: {link}')
    objects = json.loads((ROOT / 'labels_carla/objects.json').read_text(encoding='utf-8'))
    for name in names:
        instance = np.array(Image.open(ROOT / 'labels_carla/instance' / name))
        semantic = np.array(Image.open(ROOT / 'labels_carla/class' / name))
        with Image.open(ROOT / 'data/class_pack/road/qc/rgb' / name) as rgb:
            if instance.shape != (rgb.height, rgb.width) or semantic.shape != instance.shape:
                raise ValueError(f'Kích thước mask/RGB sai: {name}')
        for obj in objects[name]:
            y, x = np.nonzero(instance == obj['instance_id'])
            box = [int(x.min()), int(y.min()), int(x.max()-x.min()+1), int(y.max()-y.min()+1)] if x.size else None
            if box != obj['bbox_xywh'] or x.size != obj['visible_pixels']:
                raise ValueError(f'Box/pixel và mask lệch: {name}/{obj["instance_id"]}')
            if x.size and not np.all(semantic[y, x] == ROAD.index(obj['class']) + 1):
                raise ValueError(f'Lớp mask sai: {name}/{obj["instance_id"]}')
    ai_report = (ROOT / 'report/ai_images.md').read_text(encoding='utf-8')
    if len(ai_report.strip()) < 500:
        raise ValueError('Báo cáo AI chưa hoàn thiện')
    print(f'PASS: {len(images)} unique AI images; groups {dict(sorted(groups.items()))}')
    print(f'PASS: {sum(counts.values())} XML boxes; classes {dict(sorted(counts.items()))}; native image sizes match')
    print('PASS: prompts cover every image; 30 CARLA reviews and 60 image links present')
    print('PASS: all 30 CARLA masks agree with boxes, visible pixels and semantic classes')
    print('Visual quality and label completeness require visual review; these checks do not replace it.')


if __name__ == '__main__':
    main()
