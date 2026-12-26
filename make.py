"""Draws the icons and makes the sounds of this skin: uv run --no-project --with pillow --with resvg-py --with numpy python make.py"""
import json, wave, numpy as np, resvg_py
K = '#2b2b33'; W = '#fff4e6'
def eyes(y=52, d=13, r=5, c=K): return f'<circle cx="{50-d}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{50+d}" cy="{y}" r="{r}" fill="{c}"/>'
def el(x, y, a, b, c, t=''): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{c}" {t}/>'
def pa(d, c, t=''): return f'<path d="{d}" fill="{c}" {t}/>'
LINE = 'stroke-linecap="round" stroke-width="2.6"'
def smile(y, c=K, w=6): return f'<path d="M{50-w} {y}q{w} {w} {2*w} 0" fill="none" stroke="{c}" {LINE}/>'
ICONS = {
 'cat': ('#ff8a5c', pa('M27 24l5 26 14-13zM73 24l-5 26-14-13z', W) + el(50, 56, 25, 25, W) + eyes() + pa('M46.500 61h7l-3.500 4z', '#e8475a')),
 'fox': ('#3aa7a3', pa('M22 24l8 30 20-17zM78 24l-8 30-20-17z', '#f07a2b') + pa('M22 46q28-18 56 0-4 22-28 36-24-14-28-36z', '#f07a2b') + pa('M23 52q16 0 27 30Q28 72 23 52zM77 52q-16 0-27 30 22-10 27-30z', W) + eyes(54, 14, 4.5) + el(50, 78, 5, 4, K)),
 'bear': ('#ffcb4d', el(30, 34, 10, 10, '#8a5a3b') + el(70, 34, 10, 10, '#8a5a3b') + el(50, 55, 27, 25, '#8a5a3b') + el(50, 64, 13, 10, '#e8c9a0') + eyes(50) + el(50, 60, 4.5, 3.2, K) + smile(66, w=4)),
 'panda': ('#7cc576', el(30, 34, 10, 10, K) + el(70, 34, 10, 10, K) + el(50, 55, 27, 25, '#ffffff') + el(38, 53, 7.5, 9, K, 'transform="rotate(25 38 53)"') + el(62, 53, 7.5, 9, K, 'transform="rotate(-25 62 53)"') + eyes(52, 11.5, 2.8, '#ffffff') + el(50, 63, 4, 3, K) + smile(68, w=4)),
 'bunny': ('#f49ac1', el(39, 30, 7.5, 19, '#ffffff', 'transform="rotate(-8 39 30)"') + el(61, 30, 7.5, 19, '#ffffff', 'transform="rotate(8 61 30)"') + el(39, 31, 3.5, 13, '#f7bcd4', 'transform="rotate(-8 39 31)"') + el(61, 31, 3.5, 13, '#f7bcd4', 'transform="rotate(8 61 31)"') + el(50, 61, 23, 21, '#ffffff') + eyes(58, 11, 4.2) + pa('M47 65h6l-3 3.500z', '#e8475a') + smile(71, w=4)),
 'frog': ('#8c7ae6', el(34, 38, 11, 11, '#5cb85c') + el(66, 38, 11, 11, '#5cb85c') + el(50, 58, 29, 22, '#5cb85c') + el(34, 37, 6.5, 6.5, '#ffffff') + el(66, 37, 6.5, 6.5, '#ffffff') + eyes(38, 15, 3.6) + smile(60, w=14)),
 'penguin': ('#6ec6f2', el(50, 54, 27, 29, '#2f3b52') + el(41, 55, 13, 15, '#ffffff') + el(59, 55, 13, 15, '#ffffff') + el(50, 67, 18, 13, '#ffffff') + eyes(52, 10, 4) + pa('M43 60h14l-7 8z', '#ffa62b')),
 'robot': ('#5b6b8c', f'<path d="M50 30v-10" stroke="#dfe6ee" stroke-width="4"/>' + el(50, 19, 5, 5, '#ff5a5f') + '<rect x="19" y="48" width="62" height="14" rx="5" fill="#9fb0c3"/><rect x="25" y="30" width="50" height="48" rx="11" fill="#dfe6ee"/><rect x="32" y="40" width="36" height="17" rx="8" fill="#2b2b33"/>' + eyes(48.5, 9, 4, '#5df2d6') + '<path d="M40 67h20" stroke="#7d8da1" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 6"/>'),
 'alien': ('#3b2f63', pa('M50 24c19 0 29 12 27 27-2 16-16 30-27 30S25 67 23 51c-2-15 8-27 27-27z', '#a5e65a') + el(38, 53, 6.5, 10, K, 'transform="rotate(-28 38 53)"') + el(62, 53, 6.5, 10, K, 'transform="rotate(28 62 53)"') + el(36.5, 49, 2, 2.6, '#ffffff') + el(60.500, 49, 2, 2.6, '#ffffff') + smile(70, w=4)),
}
for n, (back, face) in ICONS.items():
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320" viewBox="0 0 100 100"><circle cx="50" cy="50" r="49.500" fill="{back}"/>{face}</svg>'
    open(n + '.png', 'wb').write(bytes(resvg_py.svg_to_bytes(svg_string=svg)))

R = 44100
def save(f, s, peak=.9):
    s = s / np.abs(s).max() * peak; s[-60:] *= np.linspace(1, 0, 60)
    with wave.open(f, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((s * 32767).astype('<i2').tobytes())
def tone(f, long, fade, drop=0.): t = np.arange(int(R * long)) / R; return np.sin(2 * np.pi * (f * t + drop * fade * (1 - np.exp(-t / fade)))) * np.exp(-t / fade) * np.minimum(t / .0006, 1)
def tick(f, long=.05, fade=.006, noise=.25):
    s = tone(f, long, fade, f * .5) + .4 * tone(f * 2.4, long, fade * .5); n = np.random.default_rng(3).standard_normal(len(s)); return s + noise * np.diff(n, prepend=0) * np.exp(-np.arange(len(s)) / R / .0015)
SOUNDS = {'A snap': (1500, .006, .3), 'B soft': (820, .010, .08), 'C bubble': (1050, .016, 0)}
f, fade, noise = SOUNDS['A snap']
save('forward.wav', tick(f, fade=fade, noise=noise)); save('back.wav', tick(f * .88, fade=fade, noise=noise))
a, b = tone(740, .32, .05), tone(1110, .32, .09); o = a.copy(); k = int(R * .07); o[k:] += b[:-k]; save('open.wav', o, .7)

s = json.load(open('skin.json'))
faces = [n + '.png' for n in ICONS]
for d in s['decorations'] + s['dark']['decorations']:
    if d.get('image') == 'cat.png': d['choices'] = faces
s['sounds'] = {'forward': 'forward.wav', 'back': 'back.wav', 'open': 'open.wav'}
s['credits'] = {'Creator': 'hertn', 'Icons and sounds': 'hertn'}
json.dump(s, open('skin.json', 'w'), indent=2)

if __import__('sys').argv[1:]:   # python make.py <folder>: every click sound, five in a row, to choose from
    for n, (f, fade, noise) in SOUNDS.items(): x = tick(f, .19, fade, noise); y = tick(f * .88, .19, fade, noise); save(f'{__import__("sys").argv[1]}/{n}.wav', np.concatenate([x, x, x, x, y, y]))
