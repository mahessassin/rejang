/*!
 * Alih aksara Rejang: mesin alih aksara Latin ⇄ aksara Rejang (Kaganga)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/rejang
 */
// Alih aksara Latin ⇄ aksara Rejang (Unicode blok Rejang, U+A930–U+A95F).
// Mengikuti proposal Unicode N3096 (Everson 2006, dari Jaspan 1964):
// huruf dasar berbunyi a (juga dibaca ə), tanpa pasangan; suku kata = konsonan + tanda vokal + tanda akhir/virama.
// Tanda akhir ng, n, r, h punya tanda sendiri; konsonan akhir lain dimatikan dengan virama.
// e = pepet (ditulis tanpa tanda, seperti a), é = tanda e; ai, au, eu, ea = tanda diftong.
// mb, nd, ngg, nj di depan vokal = huruf mba, nda, ngga, nyja. Vokal di awal suku kata memakai huruf a + tanda vokal.
// Aksara Rejang tidak punya angka: angka tetap 0–9. § = tanda bagian (awal dan akhir paragraf).
(function (root) {
  const KONS = {
    k: 'ꤰ', g: 'ꤱ', ng: 'ꤲ', t: 'ꤳ', d: 'ꤴ', n: 'ꤵ', p: 'ꤶ', b: 'ꤷ', m: 'ꤸ',
    c: 'ꤹ', j: 'ꤺ', ny: 'ꤻ', s: 'ꤼ', r: 'ꤽ', l: 'ꤾ', y: 'ꤿ', w: 'ꥀ', h: 'ꥁ',
    mb: 'ꥂ', ngg: 'ꥃ', nd: 'ꥄ', nj: 'ꥅ'
  };
  const A = 'ꥆ';
  const VOKAL = { i: 'ꥇ', u: 'ꥈ', 'é': 'ꥉ', ai: 'ꥊ', o: 'ꥋ', au: 'ꥌ', eu: 'ꥍ', ea: 'ꥎ', a: '', e: '' };
  const AKHIR = { ng: 'ꥏ', n: 'ꥐ', r: 'ꥑ', h: 'ꥒ' };
  const VIRAMA = '꥓', BAGIAN = '꥟';
  const NAMA_VOKAL = { i: 'tanda i (kaluan)', u: 'tanda u (kamitan)', 'é': 'tanda é (kamica)', ai: 'tanda ai (katiling)', o: 'tanda o', au: 'tanda au (katulung)', eu: 'tanda eu', ea: 'tanda ea (kajina)', e: 'pepet, tanpa tanda' };
  const NAMA_AKHIR = { ng: 'tanda ng (katulang)', n: 'tanda n (duo deatas)', r: 'tanda r (kajunjung)', h: 'tanda h' };
  const NAMA_KONS = { ng: 'nga', ny: 'nya', mb: 'mba', ngg: 'ngga', nd: 'nda', nj: 'nyja' };
  const namaKons = x => NAMA_KONS[x] || x + 'a';

  const TOKEN = /\^|ngg|ng|ny|mb|nd|nj|ai|au|eu|ea|[aiueéo]|[bcdfghjklmnpqrstvwxyz]|[0-9]+|§|[\s\S]/g;
  const PRENASAL = new Set(['mb', 'nd', 'ngg', 'nj']);
  const DIFTONG = new Set(['ai', 'au', 'eu', 'ea']);
  const isV = x => x in VOKAL;
  const isK = x => x in KONS;

  function siapkan(teks) {
    return teks.normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'é')   // .e = é (taling), pintasan untuk keyboard tanpa é
      .replace(/[èêē]/g, 'é').replace(/[ëĕə]/g, 'e').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u')
      .replace(/x/g, 'ks').replace(/q/g, 'k').replace(/f/g, 'p').replace(/v/g, 'b').replace(/z/g, 'j');
  }
  const latinRapi = t => t.replace(/\^/g, '').replace(/§/g, '');

  // Rapikan token: gabungan prenasal hanya di depan vokal; diftong hanya bila tidak diikuti vokal (bukan "ma-in", "sa-at")
  function rapikan(t) {
    const out = [];
    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (PRENASAL.has(x) && !isV(lanjut)) {
        if (x === 'ngg') out.push('ng', 'g'); else if (x === 'nj') out.push('n', 'j'); else out.push(x[0], x[1]);
      } else if (DIFTONG.has(x) && isV(lanjut)) {
        out.push(x[0], x[1]);
      } else out.push(x);
    }
    return out;
  }

  // Memecah teks menjadi suku kata aksara: [{a: aksara, l: bacaan Latin, k: keterangan}]
  // Gaya naskah: setiap paragraf (baris yang berisi) dibuka dan ditutup tanda bagian §
  function bungkusBagian(teks) {
    return String(teks).split('\n').map(b => {
      const isi = b.trim().replace(/^§\s*/, '').replace(/\s*§$/, '');
      return isi ? '§ ' + isi + ' §' : b;
    }).join('\n');
  }

  function analisisInti(teks, { spasi = true, bagian = false } = {}) {
    if (bagian) teks = bungkusBagian(teks);
    let t = rapikan(siapkan(teks).match(TOKEN) || []);
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === ' ' || x === '-'));
    const seg = [];
    let cur = null, mati = false, sesudahVokal = false;
    const baru = (a, l, k) => { cur = { a, l, k: [k] }; seg.push(cur); };
    const tambah = (a, l, k) => { cur.a += a; cur.l += l; if (k) cur.k.push(k); };
    const tutup = () => { if (mati) { tambah(VIRAMA, '', 'virama'); mati = false; } };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];
      if (x === '^') continue;

      if (isV(x)) {
        if (mati) {                                                         // konsonan + vokal
          tambah(VOKAL[x], x, VOKAL[x] || x === 'e' ? NAMA_VOKAL[x] : '');
          mati = false;
        } else {                                                            // vokal di awal suku kata: huruf a + tanda vokal
          baru(A, x, x === 'a' ? 'huruf a' : `huruf a + ${NAMA_VOKAL[x]}`);
          cur.a += VOKAL[x];
        }
        sesudahVokal = true;
        continue;
      }

      if (isK(x)) {
        const lanjutVokal = isV(lanjut);
        if (sesudahVokal && cur && !lanjutVokal) {                         // penutup suku kata
          if (x in AKHIR) tambah(AKHIR[x], x, NAMA_AKHIR[x]);
          else { tambah(KONS[x], x, `${namaKons(x)} mati`); tambah(VIRAMA, '', 'virama'); }
          sesudahVokal = false;
          continue;
        }
        if (mati) tutup();
        baru(KONS[x], x, namaKons(x));
        mati = true; sesudahVokal = false;
        continue;
      }

      // Bukan huruf
      tutup();
      sesudahVokal = false;
      if (x === '§') seg.push({ a: BAGIAN, l: '§', k: ['tanda bagian'] });
      else if (x !== "'") seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? ['angka (aksara Rejang tidak punya angka sendiri)'] : [] });
      cur = null;
    }
    tutup();
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + ') }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      .replace(/([iīIĪ])(?=[aeouéèêĕāōAEOUÉÈÊĔĀŌ])/gu, '$1y')
      .replace(/([éèÉÈ])(?=[aouāōAOU])/gu, '$1y')
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara Rejang → Latin. Urutan penyimpanan: konsonan, tanda vokal, tanda akhir atau virama.
  // Konsonan sesudah suku kata bervokal ditunda sampai jelas apakah ia penutup (diikuti virama) atau awal suku kata baru.
  const BALIK_K = Object.fromEntries(Object.entries(KONS).map(([l, a]) => [a, l]));
  const BALIK_V = Object.fromEntries(Object.entries(VOKAL).filter(([, a]) => a).map(([l, a]) => [a, l]));
  const BALIK_A = Object.fromEntries(Object.entries(AKHIR).map(([l, a]) => [a, l]));
  function balik(teks) {
    let out = '', suku = null;
    const tutup = () => { if (suku) { out += suku.c + suku.v + suku.f; suku = null; } };
    const lepasTunda = () => {
      if (!suku || !suku.tunda) return;
      const c = suku.tunda; delete suku.tunda; tutup(); suku = { c, v: 'a', f: '' };
    };
    for (const c of teks.normalize('NFC')) {
      if (c in BALIK_K) {
        lepasTunda();
        if (suku && suku.v && !suku.f) { suku.tunda = BALIK_K[c]; continue; }
        tutup(); suku = { c: BALIK_K[c], v: 'a', f: '' };
      } else if (c === A) {
        lepasTunda(); tutup(); suku = { c: '', v: 'a', f: '' };
      } else if (c in BALIK_V && suku) {
        lepasTunda(); suku.v = BALIK_V[c];
      } else if (c === VIRAMA && suku) {
        if (suku.tunda) { suku.f += suku.tunda; delete suku.tunda; } else suku.v = '';
      } else if (c in BALIK_A && suku) {
        lepasTunda(); suku.f += BALIK_A[c];
      } else if (c === BAGIAN) {
        lepasTunda(); tutup(); out += '§';
      } else {
        lepasTunda(); tutup(); out += c;
      }
    }
    lepasTunda(); tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Rejang',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/rejang',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraRejang = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, bungkusBagian, balik, siapkan, latinRapi, KONS, VOKAL, AKHIR, A, VIRAMA, BAGIAN, NAMA_VOKAL, NAMA_AKHIR, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraRejang;
})(typeof window !== 'undefined' ? window : globalThis);
