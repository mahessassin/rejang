# Bangun ~/alih-aksara-rejang/dokumen/index.html dari halaman Dokumen Kawi
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Rejang: Tulis dalam Latin, Jadi Aksara Rejang (Kaganga), Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Rejang (Kaganga) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan tanda vokal, tanda akhir, dan virama. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#e8efeb" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#131a19" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/NotoSansRejang-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Rejang';src:url('../fonts/NotoSansRejang-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+A930-A95F}")
# Palet hijau rimba dan kuning bambu dari halaman alih aksara Rejang
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#e8efeb,#131a19);--g1:light-dark(#a9c3b8,#46615a);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#1d6a72,#8fd0d6);--aksen-ink:light-dark(#ffffff,#0d1a1c);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f6f9f7,#101615);--card:light-dark(#fdfefd,#182120);--ink:light-dark(#1d2a27,#e6efeb);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#5f7069,#a3b5ae);--line:light-dark(#dbe6e1,#2c3a37);--hover:light-dark(#edf4f1,#1f2b29);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#1d2a27,#eef5f2);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#e1e9e5,#0a100f);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#1d2a27').replace('#c98a66', '#5fa3a8').replace('#d9bba8', '#b9d3cf').replace('#f6ede6', '#edf4f1').replace('#55443a', '#44564f')
# Glif Noto Sans Rejang pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">ꤰ</span><h1>Dokumen aksara Rejang</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (tanda e)" aria-label="Sisipkan é">é</button>'
       '<button type="button" data-h="§" class="tanda" title="Tanda bagian, untuk awal dan akhir paragraf" aria-label="Sisipkan tanda bagian">§ bagian</button></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat"><b>e</b> pepet ditulis tanpa tanda, <b>é</b> memakai tanda e. <b>ai au eu ea</b> menjadi tanda diftong; ketik <b>§</b> untuk tanda bagian. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Taneak Jang"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Rejang di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Bunyi ng, n, r, dan h di akhir suku kata memakai tanda akhir; konsonan akhir lain diberi <b>virama</b> otomatis: <i>Curup</i> → <span class="aks" data-aks="Curup"></span>.</li>
      <li><b>e</b> pepet ditulis tanpa tanda, sama seperti a: <i>Bengkulu</i> → <span class="aks" data-aks="Bengkulu"></span>. <b>é</b> memakai tanda e; pakai tombol <b>é</b> atau ketik .e atau è.</li>
      <li><b>ai, au, eu, ea</b> menjadi tanda diftong: <i>taneak</i> → <span class="aks" data-aks="taneak"></span>. Beri petik bila dua vokal itu terpisah, misalnya <i>ma'in</i>.</li>
      <li><b>mb, nd, ngg, nj</b> di depan vokal menjadi huruf ngimbang: <i>mandi</i> → <span class="aks" data-aks="mandi"></span>. Ketik <b>§</b> untuk tanda bagian <span class="aks" data-aks="§"></span>. Angka tetap 0–9.</li>
      <li>Bawaannya ditulis <b>berspasi</b> agar mudah dibaca. Pilih <b>Tanpa spasi</b> di atas kolom Tulis bila ingin kata disambung seperti naskah lama.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dalam aksara Rejang (Unicode). Agar tanda vokalnya tersusun benar di Word, pakai font aksara Rejang seperti <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Rejang" target="_blank" rel="noopener">Noto Sans Rejang</a>. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa (1, 2, 3) karena aksara Rejang tidak punya angka.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraRejang;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // tanpa memisahkan konsonan bervirama dari suku kata di depannya
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Lo}(?!\\uA953))/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Taneak Jang' },
      { id: idBaru(), jenis: 'paragraf', teks: '§ Pat Petulai §' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Rejang. Tulis dengan huruf Latin, aksaranya langsung muncul.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Rejang agar tampil benar.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraRejang;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'rej-Rjng';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Rejang','Noto Sans Rejang'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Rejang')
s = s.replace('Alih aksara Kawi', 'Alih aksara Rejang').replace('aksara Kawi', 'aksara Rejang').replace('Aksara Kawi', 'Aksara Rejang')
s = s.replace('/kawi/', '/rejang/').replace('aksara-kawi', 'aksara-rejang').replace('dokumen-kawi', 'dokumen-rejang')
s = s.replace('kaw-Kawi', 'rej-Rjng').replace('kaw-Latn', 'rej-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "rej"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
