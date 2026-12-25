# Menu art: icon.png from the box cover, banner.cgfx (a spinning 3D title logo) from the game's title screen.
#   make.py <title.ppm: 400x240 of the title screen> <cover.jpg> <pycgfx dir> <out dir>
import sys, math, json, os
import numpy as np, cv2, mapbox_earcut
from PIL import Image, ImageFilter
title, cover, pycgfx, out = sys.argv[1:5]

# icon: the cover's logo and gates, 48x48
im = Image.open(cover).convert('RGB').crop((14, 2, 202, 190))
im.resize((48, 48), Image.LANCZOS).filter(ImageFilter.UnsharpMask(0.8, 70, 1)).save(f'{out}/icon.png')

# the logo's shape: its colours (the stone is dull), closed, plus part of its black rim
X0, Y0, X1, Y1 = 105, 48, 296, 210
a = np.asarray(Image.open(title).convert('RGB')).astype(int)[Y0:Y1, X0:X1]
r, g, b = a[..., 0], a[..., 1], a[..., 2]
m = ((b > r + 30) | (r - b > 110) | (a.min(-1) > 205)).astype(np.uint8)
m[:14, 186 - 2:] = 0                                   # the small TM
S = 4
m = cv2.resize(m * 255, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
m = (cv2.GaussianBlur(m, (0, 0), 3) > 110).astype(np.uint8)
el = lambda k: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, el(41))
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
m = (lab == 1 + st[1:, 4].argmax()).astype(np.uint8)
m = cv2.dilate(m, el(17))
m |= m[:, ::-1]                                         # the same outline from both sides
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
c = max(cs, key=cv2.contourArea)
cv2.drawContours(m, [c], -1, 1, -1)                    # no holes
poly = cv2.approxPolyDP(c, 2.5, True)[:, 0].astype(float) / S
print('outline', len(poly))

# texture 256x256: the logo, black outside the outline
W, H = X1 - X0, Y1 - Y0
rgb = Image.fromarray(a.astype(np.uint8)).resize((256, 256), Image.LANCZOS)
keep = Image.fromarray(cv2.resize(m * 255, (256, 256), interpolation=cv2.INTER_AREA))
tex = Image.composite(rgb, Image.new('RGB', (256, 256)), keep)
tex.save(f'{out}/logo.png')

# mesh: front and back faces with the logo (readable from both sides), a bevelled blue edge
scale = 16.0 / H; D = 1.5
P2 = np.stack([(poly[:, 0] - W / 2) * scale, (H / 2 - poly[:, 1]) * scale], 1)
uv = np.stack([poly[:, 0] / W, poly[:, 1] / H], 1)
if ((P2[:, 0] * np.roll(P2[:, 1], -1) - np.roll(P2[:, 0], -1) * P2[:, 1]).sum()) < 0: P2, uv = P2[::-1], uv[::-1]
tri = mapbox_earcut.triangulate_float64(P2, np.array([len(P2)], np.uint32)).reshape(-1, 3).astype(int)
N = len(P2); one = np.ones((N, 1))
P = np.concatenate([np.hstack([P2, one * D]), np.hstack([P2, -one * D])])
NN = np.concatenate([np.tile([0, 0, 1.], (N, 1)), np.tile([0, 0, -1.], (N, 1))])
UV = np.concatenate([uv, np.stack([1 - uv[:, 0], uv[:, 1]], 1)])
F = np.concatenate([tri, tri[:, ::-1] + N])
def orient(P, NN, F):
    fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    bad = (fn * NN[F].mean(1)).sum(1) < 0; F[bad] = F[bad][:, ::-1]; return F
F = orient(P, NN, F)
SP, SN, SF = [], [], []
for i in range(N):
    p, q = P2[i], P2[(i + 1) % N]; d = q - p; nrm = np.array([d[1], -d[0], 0]) / np.hypot(*d); k = len(SP)
    SP += [[*p, D], [*q, D], [*q, -D], [*p, -D]]; SN += [nrm] * 4; SF += [[k, k + 1, k + 2], [k, k + 2, k + 3]]
SP, SN = np.array(SP), np.array(SN); SF = orient(SP, SN, np.array(SF))

bin_, views, accs = bytearray(), [], []
def add(d, comp, typ, target=None, mm=False):
    d = np.ascontiguousarray(d)
    while len(bin_) % 4: bin_.append(0)
    views.append({'buffer': 0, 'byteOffset': len(bin_), 'byteLength': d.nbytes, **({'target': target} if target else {})}); bin_.extend(d.tobytes())
    e = {'bufferView': len(views) - 1, 'componentType': comp, 'type': typ, 'count': d.size if typ == 'SCALAR' else len(d)}
    if mm: e['min'], e['max'] = np.atleast_1d(d.min(0)).tolist(), np.atleast_1d(d.max(0)).tolist()
    accs.append(e); return len(accs) - 1
f4 = np.float32
prims = [{'attributes': {'POSITION': add(P.astype(f4), 5126, 'VEC3', 34962, True), 'NORMAL': add(NN.astype(f4), 5126, 'VEC3', 34962),
                         'TEXCOORD_0': add(UV.astype(f4), 5126, 'VEC2', 34962)}, 'indices': add(F.astype(np.uint16).ravel(), 5123, 'SCALAR', 34963), 'material': 0},
         {'attributes': {'POSITION': add(SP.astype(f4), 5126, 'VEC3', 34962, True), 'NORMAL': add(SN.astype(f4), 5126, 'VEC3', 34962)},
          'indices': add(SF.astype(np.uint16).ravel(), 5123, 'SCALAR', 34963), 'material': 1}]
K = 12; period = 6.0
ta = add(np.array([period * i / K for i in range(K + 1)], f4), 5126, 'SCALAR', None, True)
qa = add(np.array([[0, math.sin(math.pi * i / K), 0, math.cos(math.pi * i / K)] for i in range(K + 1)], f4), 5126, 'VEC4')
json.dump({'asset': {'version': '2.0'}, 'scene': 0, 'scenes': [{'nodes': [0]}],
  'nodes': [{'name': 'tilt', 'translation': [0, 1.0, 0], 'children': [1]}, {'name': 'spin', 'mesh': 0}],
  'meshes': [{'name': 'model', 'primitives': prims}],
  'materials': [{'name': 'Logo', 'pbrMetallicRoughness': {'baseColorTexture': {'index': 0}, 'metallicFactor': 0.0, 'roughnessFactor': 0.6}},
                {'name': 'Edge', 'pbrMetallicRoughness': {'baseColorFactor': [0.16, 0.25, 0.8, 1], 'metallicFactor': 0.0, 'roughnessFactor': 0.3}}],
  'textures': [{'source': 0, 'sampler': 0}], 'images': [{'uri': 'logo.png'}], 'samplers': [{'magFilter': 9729, 'minFilter': 9729, 'wrapS': 33071, 'wrapT': 33071}],
  'animations': [{'name': 'spin', 'channels': [{'sampler': 0, 'target': {'node': 1, 'path': 'rotation'}}], 'samplers': [{'input': ta, 'output': qa, 'interpolation': 'LINEAR'}]}],
  'accessors': accs, 'bufferViews': views, 'buffers': [{'uri': 'logo.bin', 'byteLength': len(bin_)}]}, open(f'{out}/logo.gltf', 'w'))
open(f'{out}/logo.bin', 'wb').write(bin_)
np.savez(f'{out}/mesh.npz', P=P, UV=UV, F=F, SP=SP, SN=SN, SF=SF)

# glTF -> CGFX; the spin bone gets a plain linear turn 0..2pi (as in Blast Corps 3DS's convert.py)
sys.path.insert(0, pycgfx); os.chdir(out)
import gltflib, main as pc
from cgfx.canm import StepLinear64Key, CANMBoneTransform
_rs = CANMBoneTransform.refresh_struct
def _rs2(self): _rs(self); self.flags |= 0x400000
CANMBoneTransform.refresh_struct = _rs2
cg = pc.convert_gltf(gltflib.GLTF.load('logo.gltf', load_file_resources=True))
bone = cg.data.skeletal_animations['COMMON'].member_animations_data['spin']
seg = bone.rot_y.segments[0]; n = len(seg.keys)
seg.keys = [StepLinear64Key(seg.end_frame * i / (n - 1), 2 * math.pi * i / (n - 1)) for i in range(n)]
bone.rot_x = bone.rot_z = 0.0
data = pc.write(cg); open('banner.cgfx', 'wb').write(data); print('banner.cgfx', len(data), 'bytes, tris', len(F) + len(SF))
