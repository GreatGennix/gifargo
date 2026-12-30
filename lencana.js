// LENCANA: sembilan rank dari F sampai BEYOND. Yang kecil cukup gambarnya. Yang besar berlapis: badan tebal, huruf yang maju ke depan, lalu aura di belakangnya.
// Gambar dan lapisannya dibuat alat/lencana_rank.py. Makin tinggi tiernya, makin dalam hurufnya dan makin ramai auranya.
const LCN = ['f', 'e', 'd', 'c', 'b', 'a', 's', 'ss', 'beyond'], WR = ['#C9BDB4', '#E9A661', '#EE8A5C', '#86B6FF', '#4FD99A', '#FF8270', '#BF90FF', '#FFC95A', '#CDBDFF'], WR2 = ['#8E8580', '#FFB25A', '#FF7A3A', '#BFE4FF', '#FFE08A', '#FFC04A', '#FFC45E', '#FFF3C4', '#FFFFFF'];
const lambang = (i, k = '') => `<img class="lbg ${k}" src="img/rank/${LCN[i]}.webp" alt="" width="512" height="512" loading="lazy" draggable="false">`;
const lencana3 = (i, k = '') => {
  const u = `img/rank/${LCN[i]}`, im = (c, h, x = '') => `<img class="${c}" src="${u}${h}.webp" alt="" width="512" height="512" draggable="false" ${x}>`, ul = (n, f) => Array.from({length: n}, (_, j) => f(j)).join(''), tebal = i ? 2 + (i >> 1) : 0, bara = [0, 0, 4, 5, 6, 9, 12, 14, 18][i], acak = (j, a) => Math.abs(Math.sin(j * 12.99 + a * 78.23 + i * 3.7) * 43758.55) % 1;
  return `<span class="lc3 lr${i} ${k}" data-k="lc3-${i}" style="--t:${i};--w:${WR[i]};--v:${WR2[i]};--u:url(${u}.webp)" aria-hidden="true"><i class="lcG"></i>${i > 4 ? '<i class="lcS"></i>' : ''}${i > 6 ? '<i class="lcS lcS2"></i>' : ''}${i > 7 ? '<i class="lcW"></i><i class="lcW lcW2"></i>' : ''}${ul(i > 2 ? (i > 5 ? 3 : 2) : 0, (j) => im('lcF', '-a', `style="--j:${j}"`))}${i > 5 ? '<i class="lcO"></i><i class="lcO dpn"></i>' : ''}${i > 6 ? '<i class="lcO lcO2"></i><i class="lcO lcO2 dpn"></i>' : ''}
  <span class="lcT"><span class="lcI">${ul(tebal, (j) => im('lcB', '', `style="--j:${tebal - j}"`))}${im('lcA', '')}${ul(3, (j) => im(`lcH${j === 2 ? ' dpn' : ''}`, '-h', `style="--j:${j + 1}"`))}<i class="lcK"></i></span></span>
  ${ul(bara, (j) => `<i class="lcP" style="--x:${(8 + acak(j, 1) * 84).toFixed(0)}%;--y:${(38 + acak(j, 2) * 50).toFixed(0)}%;--d:${(-acak(j, 3) * 4).toFixed(2)}s;--l:${(2.4 + acak(j, 4) * 2).toFixed(2)}s;--s:${(1 + acak(j, 5) * (1 + i * .22)).toFixed(2)}"></i>`)}</span>`;
};
// tangga rank: semua tier berjajar, ketuk satu untuk melihatnya dari dekat
const tanggaRank = (i, L = RANK_U, j = 'u') => geserK(j === 'b' ? `tgr-${S.sifatKini}` : 'tgr', L.map((r, k) => `<button type="button" class="tgR${k === i ? ' on' : ''}${k > i && !bolehJelajah() ? ' blm' : ''}" style="--w:${WR[k]}" data-a="lencana" data-n="${k}" data-j="${j}" data-m="${i}" ${k === i ? 'aria-current="true"' : ''} aria-label="Rank ${r.k}, ${r.n}${k > i && !bolehJelajah() ? ', belum terbuka' : ''}">${lambang(k)}<b>${r.k}</b><small>${r.n}</small></button>`).join(''), 'tgrG', 'data-ke=".on"');
// satu lencana memenuhi layar. Yang belum diraih tampil gelap, dan kemampuannya tetap rahasia
function dlgLencana(D) {
  const B = D.l === 'b', L = B ? RANK_B : RANK_U, i = +D.i, R = L[i], ada = i <= D.m || bolehJelajah(), pil = B ? S.sifat in BIDANG ? S.sifat : D.p : '';
  return dlgG(`Rank ${R.k}`, `dlk${ada ? '' : ' dkGl'}`, `${tbl(B ? 'tutup' : 'lencanaUang', ik('tutup'), 'aria-label="Tutup"', 'bl')}<div class="dkL">${lencana3(i, ada ? '' : 'kunci')}</div><div class="dkN">${tbl('lencanaGeser', ik('kiri'), `data-n="-1" aria-label="Rank sebelumnya" ${i ? '' : 'disabled'}`, 'bl')}<div><small>Rank ${R.k}</small><h2>${R.n}</h2></div>${tbl('lencanaGeser', ik('kanan'), `data-n="1" aria-label="Rank berikutnya" ${i < 8 ? '' : 'disabled'}`, 'bl')}</div>
  <p class="dkP">${ada ? B ? MAMPU[pil][TAHAP_B[i]] : R.d : rahasia()}</p><p class="ket">${i === D.m ? 'Rankmu sekarang' : i < D.m ? 'Sudah kamu lewati' : B ? `Mulai dari ${angka(R.m)} poin` : `Mulai dari skor ${angka(R.m)}`}</p>`, `style="--w:${WR[i]};--v:${WR2[i]}"`);
}
// kalimat yang belum terbuka: hurufnya diacak dan dikaburkan, jadi isinya memang tidak ada di layar
const rahasia = (n = 5) => `<span class="rhs" role="img" aria-label="Masih rahasia"><span aria-hidden="true" translate="no">${['Vamexo', 'ruland', 'tesimra', 'okanel', 'pidura', 'sembal', 'natoki', 'duresan'].slice(0, n).join(' ')}</span></span>`;
Object.assign(AKSI, {
  lencana: (d) => { S.dlg = {j: 'lencana', i: +d.n, l: d.j, m: +d.m, p: d.p || S.sifatKini || 'tubuh'}; BUNYI.main(+d.n > 5 && (+d.n <= +d.m || bolehJelajah()) ? 'rank' : 'jeli', +d.n, true); getar(+d.n > 5 ? [12, 40, 20] : 10); gambar(); },
  lencanaUang: () => AKSI.uang({tab: 'rank'}),
  lencanaGeser: (d) => { const D = S.dlg, i = Math.max(0, Math.min(8, D.i + +d.n)); if (i === D.i) return; AKSI.lencana({n: i, j: D.l, m: D.m, p: D.p}); }
});
// lencana mengikuti jari atau tetikus, seperti benda yang dipegang
document.addEventListener('pointermove', (ev) => { const l = ev.target.closest && ev.target.closest('.dkL, .jnL, .ugLc'); if (!l) return; const b = l.getBoundingClientRect(), I = l.querySelector('.lcI'); if (!I) return; I.style.setProperty('--ry', `${((ev.clientX - b.left) / b.width - .5) * 46}deg`); I.style.setProperty('--rx', `${-((ev.clientY - b.top) / b.height - .5) * 34}deg`); clearTimeout(l._j); l._j = setTimeout(() => { I.style.removeProperty('--ry'); I.style.removeProperty('--rx'); }, 900); }, {passive: true});
