// Meringkas model: koordinat motif hanya disimpan di kain yang bisa bermotif, lalu angkanya dipadatkan. node alat/ringkas.mjs masuk.glb keluar.glb
import {NodeIO} from '@gltf-transform/core'; import {ALL_EXTENSIONS} from '@gltf-transform/extensions'; import {weld, quantize, prune, dedup} from '@gltf-transform/functions';
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS), d = await io.read(process.argv[2]), M = new Set(['kain', 'aksen']);
for (const m of d.getRoot().listMeshes()) for (const p of m.listPrimitives()) { const n = (p.getMaterial()?.getName() || '').split('.')[0]; if (!M.has(n)) p.setAttribute('TEXCOORD_0', null); p.setMaterial(null); }
await d.transform(prune({keepAttributes: true, keepLeaves: true, keepExtras: true}), dedup(), weld(), quantize({quantizePosition: 12, quantizeNormal: 8, quantizeColor: 8, pattern: /^(POSITION|NORMAL|COLOR_0)$/})); await io.write(process.argv[3], d);
