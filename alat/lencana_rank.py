"""Lencana rank F sampai BEYOND dari gambar pemilik aplikasi.
Pemakaian: python3 alat/lencana_rank.py FOLDER_GAMBAR
Folder berisi f.png, e.png, ... beyond.png (sekitar 1254 x 1254, latar gelap) dan siluet kasar f-s.png dan seterusnya dari rembg.
Hasil: img/rank/{k}.webp (lencana tanpa latar) dan img/rank/{k}-h.webp (hurufnya saja, untuk lapisan yang maju ke depan)."""
import sys, numpy as np, cv2
from PIL import Image
S = sys.argv[1]; U = 512
def cermin(P, x=627): return P + [(2 * x - a, b) for a, b in reversed(P)]
BADAN = {
 'd': [(627,30),(590,70),(540,105),(492,133),(500,142),(445,162),(448,150),(425,148),(350,183),(270,180),(205,215),(148,262),(157,330),(152,380),(188,410),(195,450),(183,480),(198,510),(175,570),(158,600),(160,635),(175,620),(195,678),(210,640),(222,605),(232,690),(228,728),(195,773),(230,820),(265,860),(285,890),(320,920),(300,1005),(330,1030),(345,1092),(358,1055),(355,970),(390,990),(450,1040),(520,1095),(620,1173),(715,1095),(790,1040),(850,990),(850,1030),(862,1083),(875,1040),(903,1010),(895,960),(905,915),(955,865),(1000,810),(1028,773),(1000,730),(1010,640),(1020,590),(1030,640),(1035,708),(1055,645),(1075,658),(1087,600),(1060,555),(1065,490),(1040,455),(1055,410),(1095,380),(1090,320),(1098,265),(1040,215),(975,180),(948,195),(900,185),(820,148),(800,152),(760,140),(762,130),(700,90),(655,60)],
 's': cermin([(627,18),(607,85),(578,125),(537,137),(562,152),(558,178),(520,183),(500,160),(497,130),(515,108),(487,128),(482,140),(497,165),(490,182),(455,185),(440,170),(440,152),(460,152),(430,125),(347,95),(385,128),(408,158),(418,190),(405,232),(370,248),(300,250),(245,235),(222,210),(207,182),(190,235),(130,287),(175,295),(205,350),(225,430),(232,520),(215,500),(180,458),(187,500),(210,545),(225,568),(230,590),(228,612),(200,605),(173,590),(192,625),(222,655),(228,690),(215,730),(170,777),(215,815),(232,828),(180,865),(125,900),(100,945),(65,1018),(100,975),(150,952),(200,948),(180,1030),(155,1085),(190,1045),(230,1030),(270,1050),(330,1120),(397,1170),(375,1110),(362,1040),(355,935),(370,935),(500,1040),(560,1090),(600,1130),(627,1195)]),
 'ss': cermin([(627,2),(607,75),(578,125),(538,152),(525,140),(510,125),(527,85),(500,115),(480,160),(455,158),(420,130),(335,114),(380,150),(405,190),(410,215),(350,240),(285,285),(252,298),(280,305),(290,330),(245,385),(232,400),(195,380),(150,345),(110,290),(88,210),(75,270),(75,340),(90,400),(110,435),(75,420),(37,375),(45,430),(75,490),(100,525),(65,520),(37,505),(55,555),(95,595),(140,620),(165,630),(130,632),(93,628),(130,665),(180,685),(205,700),(208,745),(195,760),(163,785),(200,805),(215,818),(180,845),(110,880),(80,930),(50,992),(90,965),(140,965),(165,975),(150,1020),(170,1060),(210,1110),(243,1155),(235,1090),(225,1040),(235,990),(270,1010),(320,1035),(380,1042),(440,1035),(480,1025),(495,1070),(512,1148),(518,1090),(527,1040),(560,1070),(600,1130),(627,1205)]),
 'beyond': cermin([(627,40),(612,120),(580,180),(538,198),(505,215),(478,195),(472,165),(478,128),(460,160),(442,195),(478,225),(480,255),(460,262),(440,235),(400,212),(330,196),(240,202),(310,215),(350,245),(375,285),(310,315),(250,365),(180,405),(72,430),(150,445),(185,480),(200,540),(205,620),(185,597),(172,640),(155,600),(110,555),(62,500),(68,560),(95,615),(135,650),(160,680),(110,670),(72,672),(105,700),(160,728),(205,740),(210,755),(180,752),(133,775),(190,778),(165,815),(160,845),(190,880),(225,905),(213,940),(235,975),(258,990),(258,1080),(280,1115),(300,1140),(306,1176),(310,1120),(303,1050),(348,1000),(348,955),(440,985),(530,1040),(580,1090),(627,1180)]),
}
# bentuk hurufnya: (tepi luar, lubang). C, S, SS, dan BEYOND memakai siluet dari model potong ({k}-h.png)
HURUF = {
 'f': ([(433,330),(455,312),(500,292),(550,278),(600,270),(616,270),(615,280),(805,270),(850,262),(867,265),(865,277),(915,272),(912,350),(890,430),(865,461),(850,445),(820,425),(760,427),(636,430),(636,503),(700,490),(735,488),(810,484),(819,497),(803,618),(795,626),(750,622),(690,626),(630,628),(629,700),(627,760),(590,768),(565,790),(555,782),(535,790),(500,800),(480,790),(403,805),(410,770),(425,740),(438,700),(441,650),(434,640),(437,605),(448,580),(450,562),(461,560),(460,510),(455,495),(458,430),(450,405),(433,388)], []),
 'e': ([(370,258),(400,238),(430,233),(470,230),(560,227),(590,219),(604,224),(700,212),(780,204),(888,196),(892,205),(872,300),(850,390),(842,396),(825,392),(800,372),(770,366),(690,368),(605,375),(600,400),(599,450),(740,440),(788,434),(799,468),(780,570),(768,592),(755,586),(730,580),(640,582),(586,586),(578,650),(576,666),(700,656),(790,656),(830,635),(885,620),(890,640),(885,700),(870,790),(855,818),(810,814),(600,816),(440,824),(400,826),(375,810),(343,800),(350,745),(372,730),(375,640),(372,625),(388,590),(385,480),(395,440),(378,430),(385,390),(400,370),(403,330),(388,290),(373,270)], []),
 'd': ([(350,262),(450,260),(480,255),(550,255),(700,262),(760,278),(820,320),(870,375),(895,395),(910,430),(908,500),(905,590),(880,650),(850,695),(790,740),(700,770),(440,770),(400,775),(343,775),(385,715),(405,650),(402,580),(395,565),(410,500),(410,410),(380,403),(388,360),(380,320)], [[(597,385),(650,390),(690,410),(715,445),(720,500),(718,560),(700,605),(660,633),(590,637),(592,500)]]),
 'b': ([(389,296),(700,296),(750,305),(790,330),(815,360),(822,395),(815,430),(795,460),(760,485),(742,496),(800,515),(840,550),(855,600),(850,650),(825,695),(780,730),(720,755),(660,759),(385,758),(383,753),(420,730),(440,700),(447,650),(447,400),(443,360),(425,325)], [[(592,339),(650,339),(684,356),(699,385),(699,415),(686,445),(662,470),(630,486),(592,487)], [(592,530),(645,530),(688,547),(712,582),(718,615),(712,650),(692,680),(660,702),(592,709)]]),
 'a': ([(630,268),(690,385),(760,520),(830,640),(870,695),(908,742),(690,742),(715,728),(730,705),(728,680),(682,585),(526,585),(485,680),(487,710),(505,728),(538,742),(347,742),(395,705),(440,640),(500,530),(560,410)], [[(603,394),(666,528),(542,528)]]),
}
# seberapa jauh cahaya di luar lencana ikut dibawa (piksel gambar asli)
CAHAYA = {'f': 0, 'e': 26, 'd': 26, 'c': 34, 'b': 34, 'a': 38, 's': 74, 'ss': 70, 'beyond': 62}
def isi(P, h, w): m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.array(P, np.int32)], 255, cv2.LINE_AA); return m
def badan(k, A):
    h, w = A.shape[:2]
    if k not in BADAN: m = np.array(Image.open(f'{S}/{k}-s.png').convert('L').resize((w, h))); return np.where(m > 127, 255, 0).astype(np.uint8)
    P = isi(BADAN[k], h, w); E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); g = np.full((h, w), cv2.GC_BGD, np.uint8); g[cv2.dilate(P, E(21)) > 0] = cv2.GC_PR_BGD; g[P > 127] = cv2.GC_PR_FGD; g[cv2.erode(P, E(17)) > 127] = cv2.GC_FGD
    B = A[..., ::-1].copy(); cv2.grabCut(B, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK); m = np.where((g == 1) | (g == 3), 255, 0).astype(np.uint8)
    n, L, T, _ = cv2.connectedComponentsWithStats(m); m = np.where(L == 1 + np.argmax(T[1:, 4]), 255, 0).astype(np.uint8); return cv2.morphologyEx(m, cv2.MORPH_CLOSE, E(7))
def huruf(k, h, w):
    if k in HURUF:
        m = isi(HURUF[k][0], h, w)
        for q in HURUF[k][1]: m = cv2.subtract(m, isi(q, h, w))
        return cv2.GaussianBlur(m, (0, 0), 1.6)
    E = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n)); m = np.where(np.array(Image.open(f'{S}/{k}-h.png').convert('L').resize((w, h))) > 127, 255, 0).astype(np.uint8); n, L, T, _ = cv2.connectedComponentsWithStats(m); m = np.isin(L, [i for i in range(1, n) if T[i, 4] > 9000]).astype(np.uint8) * 255
    if k == 'ss': m[752:, :300] = 0  # sayap kiri bukan bagian huruf
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, E({'c': 61, 'beyond': 41}.get(k, 21))); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, E(7)); return cv2.GaussianBlur(np.where(cv2.GaussianBlur(m, (0, 0), 5) > 118, 255, 0).astype(np.uint8), (0, 0), 1.6)
def pas(O, T, s):
    pre = np.dstack([O[..., :3] * O[..., 3:], O[..., 3]]).astype(np.float32); pre = cv2.GaussianBlur(pre, (0, 0), max(.3, s * .38)); Z = cv2.warpAffine(pre, T, (U, U), flags=cv2.INTER_CUBIC); z = np.clip(Z[..., 3:], 0, 1); return Image.fromarray((np.dstack([np.clip(np.where(z > 0, Z[..., :3] / np.maximum(z, 1e-3), 0), 0, 1), z]) * 255 + .5).astype(np.uint8), 'RGBA')
def main():
    for k in ['f', 'e', 'd', 'c', 'b', 'a', 's', 'ss', 'beyond']:
        A = np.array(Image.open(f'{S}/{k}.png').convert('RGB')); h, w = A.shape[:2]; M = badan(k, A); Image.fromarray(M).save(f'{S}/{k}-b.png')
        a = np.clip(cv2.GaussianBlur(cv2.erode(M, np.ones((3, 3))), (0, 0), 1.3).astype(np.float32) / 255, 0, 1); f = A.astype(np.float32) / 255; rgb = f.copy()
        if k == 'f':  # gelembung kaca: tengahnya tembus pandang, benda padatnya tetap padat
            t = cv2.GaussianBlur(f.max(2), (0, 0), 2); a *= np.clip(.5 + (t - .16) * 2.4, .5, 1)
        if CAHAYA[k]:
            jr = cv2.distanceTransform(255 - M, cv2.DIST_L2, 5); L = f.max(2); lantai = np.percentile(L[jr > 40], 55) if (jr > 40).any() else .1
            c = np.clip((L - lantai - .05) / (1 - lantai - .05), 0, 1) ** .85 * np.clip(1 - jr / CAHAYA[k], 0, 1) ** 1.3; tepi = np.minimum.reduce([np.tile(np.arange(w), (h, 1)), np.tile(np.arange(w)[::-1], (h, 1)), np.tile(np.arange(h)[:, None], (1, w)), np.tile(np.arange(h)[::-1][:, None], (1, w))]); c *= np.clip(tepi / 26, 0, 1)
            luar = c * (1 - a); at = a + luar; terang = np.clip(f / np.maximum(L, .05)[..., None], 0, 1); rgb = np.where(at[..., None] > 0, (f * a[..., None] + terang * luar[..., None]) / np.maximum(at, 1e-4)[..., None], f); a = at
        a[0, :] = a[-1, :] = 0; y, x = np.where(M > 127); cx, cy = (x.min() + x.max()) / 2, (y.min() + y.max()) / 2; r = max(x.max() - x.min(), y.max() - y.min()) / 2 * 1.06; T = np.float32([[U / (2 * r), 0, U / 2 - cx * U / (2 * r)], [0, U / (2 * r), U / 2 - cy * U / (2 * r)]])
        for nm, al, warna in [(k, a, rgb), (k + '-h', huruf(k, h, w).astype(np.float32) / 255, f)]:
            im = pas(np.dstack([warna, al]), T, 2 * r / U); im.save(f'{S}/{nm}-o.png'); im.save(f'img/rank/{nm}.webp', quality=86, alpha_quality=92, method=6)
        print(k)
# aura api di belakang lencana, dari bentuk lencananya sendiri: img/rank/{k}-a.webp. Bertiup ke atas, makin tinggi tier makin panjang lidahnya
AURA = {'c': ('#5AA0FF', '#BFE4FF', .55), 'b': ('#19C27A', '#FFE08A', .62), 'a': ('#FF3B2E', '#FFC04A', .8), 's': ('#8A3BFF', '#FFC45E', .95), 'ss': ('#FF9A1E', '#FFF3C4', 1.05), 'beyond': ('#7B5CFF', '#FFFFFF', 1.2)}
def derau(h, w, fx, fy, r):
    o = np.zeros((h, w), np.float32); a = 1.
    for _ in range(4):
        n = r.random((max(2, int(h * fy / 100)) + 2, max(2, int(w * fx / 100)) + 2)).astype(np.float32); o += a * cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC); fx *= 2; fy *= 2; a *= .5
    o -= o.min(); return o / o.max()
def aura():
    hx = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255; N = 320
    for q, (k, (w1, w2, g)) in enumerate(AURA.items()):
        r = np.random.default_rng(40 + q); a = np.array(Image.open(f'img/rank/{k}.webp').resize((190, 190), 3))[..., 3].astype(np.float32) / 255; M = np.zeros((N, N), np.float32); M[92:282, 65:255] = a; M = (M > .5).astype(np.uint8)
        n = derau(N, N, 5, 1.6, r); Y, X = np.mgrid[0:N, 0:N].astype(np.float32); geser = (n ** 1.5) * 78 * g * np.clip((300 - Y) / 240, .15, 1)
        goyang = (derau(N, N, 4, 3, r) - .5) * 16; L = np.zeros((N, N), np.float32)
        for t in np.linspace(0, 1, 26): L = np.maximum(L, cv2.remap(M.astype(np.float32), (X + goyang * float(t)).astype(np.float32), (Y + geser * float(t)).astype(np.float32), cv2.INTER_LINEAR) * (1 - t) ** .7)
        L = np.clip(cv2.GaussianBlur(L, (0, 0), 3.2) + .55 * cv2.GaussianBlur(L, (0, 0), 13), 0, 1); tepi = np.clip(np.minimum.reduce([X, N - 1 - X, Y, N - 1 - Y]) / 22, 0, 1); L *= tepi
        inti = np.clip(cv2.GaussianBlur(M.astype(np.float32), (0, 0), 9) * 1.1, 0, 1)[..., None]; C = hx(w1) * (1 - inti) + hx(w2) * inti; Image.fromarray((np.dstack([C, L * .95]) * 255 + .5).astype(np.uint8), 'RGBA').save(f'img/rank/{k}-a.webp', quality=78, method=6)
main(); aura()
