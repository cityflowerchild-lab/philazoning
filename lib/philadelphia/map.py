#!/usr/bin/env python

import json
import os
from collections import defaultdict

from lib.fileutil import data_path, generated_path
from lib.calc import sq_ft

# Fixed hue order per the four zoning groups in Zoning_BaseDistricts.geojson.
GROUP_COLORS = {
    'Residential/Residential Mixed-Use': '#2a78d6',
    'Commercial/Commercial Mixed-Use': '#1baf7a',
    'Industrial/Industrial Mixed-Use': '#eda100',
    'Special Purpose': '#008300',
}
FALLBACK_COLOR = '#898781'

with open(data_path('philadelphia_zoning.geojson')) as f:
    obj = json.load(f)

group_area = defaultdict(float)
total_area = 0.0

for o in obj['features']:
    prop = o['properties']
    group = prop['zoninggroup']
    color = GROUP_COLORS.get(group, FALLBACK_COLOR)
    prop['fill'] = color

    area = sq_ft(o['geometry'])
    group_area[group] += area
    total_area += area

key = []
for group, area in sorted(group_area.items(), key=lambda kv: -kv[1]):
    key.append({
        'label': group,
        'percentage': 100.0 * area / total_area,
        'color': GROUP_COLORS.get(group, FALLBACK_COLOR),
    })

stats = {
    'city': 'Philadelphia',
    'center': [-75.1652, 39.9526],
    'zoom': 11,
    'key': key,
}

os.makedirs(generated_path('philadelphia'), exist_ok=True)

with open(generated_path('philadelphia/key_data.json'), 'w') as f:
    json.dump(stats, f)

with open(generated_path('philadelphia/density_map.geojson'), 'w') as f:
    json.dump(obj, f)
