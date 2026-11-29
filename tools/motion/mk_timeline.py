#!/usr/bin/env python3
"""Silent timeline: mk_timeline.py <id> '<hidden script>' -> work/voice/<id>.json + silent <id>.mp3
Words are NOT spoken: they only drive scene timing (same engine as the voiced reels)."""
import sys, json, subprocess, re
vid, text = sys.argv[1], sys.argv[2]
rate = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
V = '/home/claude/work/voice/'
t = 0.3; out = []
for w in text.split():
    clean = re.sub(r'[^\wàèéìòù]', '', w)
    d = (0.22 + 0.05 * len(clean)) * rate
    out.append((clean, round(t, 3), round(t + d, 3))); t += d + 0.04
    if w[-1] in '.?!': t += 0.45 * rate
    elif w[-1] == ',': t += 0.25 * rate
json.dump(out, open(V + vid + '.json', 'w'), ensure_ascii=False)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', f'{t+1.0:.2f}', '-q:a', '9', V + vid + '.mp3'], check=True)
print(vid, len(out), 'words', round(t, 1), 's')
