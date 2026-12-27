# Bangun ~/alih-aksara-rejang/index.html dari halaman Jawa
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def rejang(*teks, spasi=True):
    js = 'const B=require(%s);console.log(JSON.stringify(%s.map(t=>B.alihAksara(t,{spasi:%s}))))' % (
        json.dumps(MESIN), json.dumps(list(teks)), 'true' if spasi else 'false')
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(KAGANGA, JUDUL, TERIMA, SEMBOYAN, HURUF_A, TANDA_A, NGIMBANG_A, AKHIR_A, BAGIAN_A, TANYA_A, GAMBAR_A) = rejang(
    'Kaganga', 'Aksara Rejang', 'Terima kasih', 'Semboyan', 'Huruf', 'Tanda vokal', 'Ngimbang', 'Tanda akhir', 'Tanda bagian', 'Tanya jawab', 'Gambar')
C_TIP, C_BENGKULU, C_KEU, C_TANEAK, C_MANDI, C_IA, C_CURUP = rejang('tip', 'Bengkulu', 'keu', 'taneak', 'mandi', 'ia', 'Curup')
KA = 'ꤰ'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Rejang (Kaganga) secara langsung, lengkap dengan tanda vokal, tanda akhir, virama, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Rejang · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Rejang Online: Latin ke Aksara Rejang (Kaganga) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Rejang: Latin ⇄ aksara Kaganga')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/rejang')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/rejang'")
s = s.replace('aksara-jawa.png', 'aksara-rejang.png')
rep('content="#efe5d6" media', 'content="#e8efeb" media')
rep('content="#1e1712" media', 'content="#131a19" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', f'content="Alih aksara Rejang: tulisan {JUDUL} dan gelumpai bambu"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/NotoSansRejang-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Rejang (Kaganga, Ka Ga Nga) dari Bengkulu dan sebaliknya, dengan tanda vokal, tanda akhir ng, n, r, h, virama, huruf ngimbang mba, nda, ngga, nyja, uraian tiap suku kata, editor gambar untuk meletakkan aksara di atas foto, serta kata dan semboyan Rejang. Tampilannya berwarna hijau rimba dan kuning bambu, dengan gelumpai (bilah bambu bertulis) yang bergoyang dan berkilau mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Rejang';src:url('fonts/NotoSansRejang-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+A930-A95F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Rejang','Noto Sans Rejang'")
s = s.replace('"Aksara Jawa"', '"Aksara Rejang"')

# Palet hijau rimba dan kuning bambu
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#e8efeb,#131a19);--g1:light-dark(#a9c3b8,#46615a);--g2:light-dark(#c0d4cb,#38504a);--g3:light-dark(#d3e1da,#2b3d39);--g4:light-dark(#e1ebe6,#1f2c29);\n'
       ' --aksen:light-dark(#1d6a72,#8fd0d6);\n'
       ' --lempeng-garis:light-dark(#1f2a22,#e0e6c8);--lempeng-isi:light-dark(#ecdca8,#3a3624);--kilau:light-dark(#ffffff,#f2ecd0);--bulan:light-dark(#f1f5f2,#1b2423);--aksen-ink:light-dark(#ffffff,#0d1a1c);\n'
       ' --kayu:light-dark(#b39a4e,#7d6c36);--tali:light-dark(#9b3b26,#e08a6d);\n'
       ' --bg:light-dark(#f6f9f7,#101615);--card:light-dark(#fdfefd,#182120);--ink:light-dark(#1d2a27,#e6efeb);\n'
       ' --soft:light-dark(#5f7069,#a3b5ae);--line:light-dark(#dbe6e1,#2c3a37);--hover:light-dark(#edf4f1,#1f2b29);\n'
       ' --aks:light-dark(#1d2a27,#eef5f2);')
for a, b in [('#3a2717', '#1d2a27'), ('%233a2717', '%231d2a27'), ('#8b5a2b', '#1d6a72'), ('#e0b787', '#8fd0d6'),
             ('#6e4520', '#1f2a22'), ('#f8f1e6', '#f2f7f4')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "bambu: ['#ecdfb4', '#d2bf80']")
rep("sogan: ['#5a3518', '#26140a']", "rimba: ['#1f4a44', '#0b1f1c']")
s = s.replace("['#1d6a72', 'soga']", "['#1d6a72', 'hijau rimba']").replace("['#1d2a27', 'cokelat sogan']", "['#1d2a27', 'tinta gelap']")

# ---------------- Hero: gelumpai (bilah bambu bertulis) ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 640px}\n'
    '.lempeng-svg text{font-family:\'Aksara Rejang\',\'Noto Sans Rejang\',sans-serif;fill:var(--lempeng-garis)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan di bilah bambu (dibaca dengan bilah dimiringkan ke kanan)
BARIS = rejang('Allah subhanahu wa taala', 'Mahesa Muhammad Elba', 'Taneak Jang', 'Ka Ga Nga', spasi=False)
BILAH_X = [176, 230, 284, 338]
def bambu(k, x):
    miring = (-5, -1.5, 1.5, 5)[k]
    ruas = ''.join(f'<path d="M{x-22},{y} L{x+22},{y}" stroke="var(--lempeng-garis)" stroke-width="2.2" opacity=".55"/><path d="M{x-22},{y+5} L{x+22},{y+5}" stroke="var(--lempeng-garis)" stroke-width="1" opacity=".35"/>' for y in (180, 560))
    return (f'<g transform="rotate({miring} 262 640)">'
            f'<rect x="{x-22}" y="80" width="44" height="600" rx="16" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.6"/>'
            f'<path d="M{x+12},96 L{x+12},664" stroke="var(--kayu)" stroke-width="5" opacity=".35" stroke-linecap="round"/>'
            f'{ruas}<text transform="translate({x-8} 200) rotate(90)" font-size="21">{BARIS[k]}</text></g>')
GELUMPAI = ''.join(bambu(k, x) for k, x in enumerate(BILAH_X))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="370" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
      <path d="M300,560 C360,546 410,574 470,560 S560,548 600,558"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Gelumpai: bilah bambu bertulis aksara Rejang, diikat tali di bagian bawah.
           Tulisan: nama Allah Subhanahu wa Ta'ala, nama pembuat "Mahesa Muhammad Elba", "Taneak Jang" (tanah Rejang), dan "Ka Ga Nga". -->
      <g id="lempeng" role="presentation">
        {GELUMPAI}
        <rect x="140" y="80" width="244" height="600" fill="url(#kilau)" opacity=".9"/>
        <!-- Tali pengikat -->
        <path d="M138,612 C200,622 324,622 386,612" fill="none" stroke="var(--tali)" stroke-width="5" stroke-linecap="round"/>
        <path d="M140,626 C202,636 322,636 384,626" fill="none" stroke="var(--tali)" stroke-width="5" stroke-linecap="round"/>
        <path d="M384,620 C404,640 404,680 392,712" fill="none" stroke="var(--tali)" stroke-width="4" stroke-linecap="round"/>
        <circle cx="391" cy="718" r="6" fill="var(--tali)"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: gelumpai memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik gelumpai: kilau menyapu bilah bambu")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 620;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Rejang';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../batak/" title="Alih aksara Batak">Surat Batak</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Rejang</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#semboyan">Semboyan</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="rej-Rjng">{KAGANGA}</span> Ka Ga Nga</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Rejang</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#semboyan">Semboyan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a href="belajar/">Belajar</a><a class="ganti-basa" href="../batak/">Surat Batak</a>')
rep('<li class="teks"><a href="dokumen/">Dokumen</a></li>', '<li class="teks"><a href="dokumen/">Dokumen</a></li><li class="teks"><a href="belajar/">Belajar</a></li>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Ketik dalam huruf Latin, aksara Rejang (Kaganga) langsung muncul, lengkap dengan tanda vokal, tanda akhir, dan virama. Bisa juga sebaliknya, dari aksara ke Latin.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const B=require(%s);console.log(JSON.stringify(B.analisis("Aksara Rejang").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Rejang di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Selamat datang di Taneak Jang.
Aksara Rejang disebut juga Ka Ga Nga.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Semboyan acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Rejang di sini. Huruf tanpa tanda vokal dibaca a; bila sebenarnya pepet (e), betulkan sendiri hasil Latinnya.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Aksara Rejang tidak memakai pasangan: bunyi <b>ng, n, r, h</b> di akhir suku kata punya tanda sendiri, konsonan akhir lain dimatikan dengan <b>virama</b> <span class="aks">꥓</span>: <b>tip</b> → <span class="aks">{C_TIP}</span>. '
       f'<b>e</b> pepet ditulis tanpa tanda, sama seperti a (<b>Bengkulu</b> → <span class="aks">{C_BENGKULU}</span>); <b>é</b> memakai tanda e. '
       f'<b>ai au eu ea</b> menjadi tanda diftong: <b>keu</b> → <span class="aks">{C_KEU}</span>, <b>taneak</b> → <span class="aks">{C_TANEAK}</span>; beri petik untuk memisahkan, misalnya <b>ma\'in</b>. '
       f'<b>mb nd ngg nj</b> menjadi huruf ngimbang: <b>mandi</b> → <span class="aks">{C_MANDI}</span>. Ketik <b>§</b> untuk tanda bagian <span class="aks">꥟</span>. Angka tetap 0–9.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Rejang</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', '<div id="hasil" class="aks" lang="rej-Rjng" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Rejang di aplikasi lain?</b> Pasang font aksara Rejang, misalnya Noto Sans Rejang, agar tanda vokalnya tersusun seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Rejang">Font Noto</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Seperti naskah lama: kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi agar mudah dibaca"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Rejang','Noto Sans Rejang',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, VOKAL, AKHIR, A, VIRAMA, BAGIAN, NAMA_VOKAL, NAMA_AKHIR } = window.AksaraRejang;")
s = s.replace("'aksj-'", "'aksrj-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Rejang')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Rejang';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Rejang' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'rej-Rjng' : 'rej';\n    latin.lang = a === 'maju' ? 'rej' : 'rej-Rjng';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Kaganga', 'Bengkulu', 'Curup', 'Lebong', 'Kepahiang', 'Argamakmur', 'Rafflesia', 'Taneak Jang', 'Pat Petulai'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const NAMA_K = { ng: 'nga', ny: 'nya', mb: 'mba', ngg: 'ngga', nd: 'nda', nj: 'nyja' };
  const DASAR = ['k', 'g', 'ng', 't', 'd', 'n', 'p', 'b', 'm', 'c', 'j', 'ny', 's', 'r', 'l', 'y', 'w', 'h'];
  $('g-wyanjana').innerHTML = DASAR.map(l => tile(KONS[l], NAMA_K[l] || l + 'a')).join('') + tile(A, 'a', 'huruf vokal');
  $('g-ngimbang').innerHTML = ['mb', 'nd', 'ngg', 'nj'].map(l => tile(KONS[l], NAMA_K[l], `${l} di depan vokal`)).join('');
  $('g-sandhangan').innerHTML = ['i', 'u', 'é', 'o', 'ai', 'au', 'eu', 'ea'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/^tanda \S+ ?/, '').replace(/[()]/g, '') || 'tanda ' + v))
    .join('') + tile(KONS.k, 'ke', 'pepet: tanpa tanda');
  $('g-akhir').innerHTML = ['ng', 'n', 'r', 'h'].map(f => tile(KONS.k + AKHIR[f], 'ka' + f, NAMA_AKHIR[f].replace(/^tanda \S+ ?/, '').replace(/[()]/g, '') || 'tanda ' + f))
    .join('') + tile(KONS.k + VIRAMA, 'k', 'virama');
  $('g-pada').innerHTML = tile(BAGIAN, '§', 'tanda bagian');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Rejang agar tampil rapi, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Semboyan (pengganti paribasan) ----------------
SEMBOYAN_DATA = [
    {'l': 'Pat Petulai', 'a': 'Empat petulai, yaitu empat kelompok asal-usul suku Rejang. Dipakai sebagai semboyan Kabupaten Rejang Lebong.',
     's': 'Semboyan Kabupaten Rejang Lebong'},
    {'l': 'Taneak Jang', 'a': 'Tanah Rejang: sebutan untuk wilayah asal orang Rejang di dataran tinggi Bengkulu.',
     's': 'Bahasa Rejang'},
    {'l': 'Tun Jang', 'a': 'Orang Rejang.',
     's': 'Bahasa Rejang'},
    {'l': 'Kutei', 'a': 'Persekutuan masyarakat adat Rejang, setingkat desa, yang dipimpin para tetua adat.',
     's': 'Adat Rejang'},
    {'l': 'Ka Ga Nga', 'a': 'Nama aksara Rejang, diambil dari tiga huruf pertamanya: ka, ga, nga.',
     's': 'Nama aksara'},
    {'l': 'Bumi Rafflesia', 'a': 'Julukan Provinsi Bengkulu, tempat tumbuhnya bunga Rafflesia arnoldii.',
     's': 'Julukan Bengkulu'},
]
for k in SEMBOYAN_DATA:
    k['x'] = rejang(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="rej-Rjng">{html.escape(k['x'])}</p><p class="l" lang="rej">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(SEMBOYAN_DATA))
SEMBOYAN_HTML = f'''<section class="kt" id="semboyan"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{SEMBOYAN}</span> Tanah Rejang</p>
    <h2>Kata dan semboyan Rejang</h2>
    <p class="isi">Kata dan semboyan yang akrab di tanah Rejang dan Bengkulu, ditulis dalam aksara Rejang. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', SEMBOYAN_HTML)

SEMBOYAN_CSS = '''
/* Kata dan semboyan Rejang */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.8;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', SEMBOYAN_CSS + '\n/* Arah & uraian */')

SEMBOYAN_JS = '''<script>
{
  // Kata dan semboyan Rejang: tulis ke alat atau jadikan gambar
  const { alihAksara } = window.AksaraRejang;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => { f.querySelector('.aks').textContent = alihAksara(DATA[f.dataset.i], { spasi }); });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Semboyan acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in SEMBOYAN_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', SEMBOYAN_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda Kaganga</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Ingin belajar dari dasar? Ikuti <a href="belajar/">5 pelajaran aksara Rejang</a>, lengkap dengan latihan.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>18 huruf dasar yang berbunyi a, ditambah huruf a untuk vokal di awal suku kata</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf ngimbang <span class="aks" aria-hidden="true">{NGIMBANG_A}</span><small>bunyi sengau berpasangan: mb, nd, ngg, nj di depan vokal</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Tanda vokal <span class="aks" aria-hidden="true">{TANDA_A}</span><small>mengubah bunyi a; nama lama dari catatan Marsden (1783)</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Tanda akhir dan virama <span class="aks" aria-hidden="true">{AKHIR_A}</span><small>ng, n, r, h di akhir suku kata; konsonan lain dimatikan dengan virama</small></h3>
  <div class="grid" id="g-akhir"></div>
  <h3>Tanda bagian <span class="aks" aria-hidden="true">{BAGIAN_A}</span><small>dipakai di awal dan akhir paragraf; ketik §</small></h3>
  <div class="grid" id="g-pada"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
FAQ = [
    ('Apa itu aksara Rejang?',
     'Aksara Rejang, disebut juga Kaganga atau Ka Ga Nga dari tiga huruf pertamanya, adalah aksara untuk bahasa Rejang di Bengkulu (Rejang Lebong, Lebong, Kepahiang, Bengkulu Utara) dan daerah Rawas di Sumatera Selatan. Aksara ini termasuk keluarga aksara Brahmi, berkerabat dengan aksara Batak, Bugis, dan Kerinci, dan sudah dipakai sebelum Islam masuk ke daerah Rejang; naskah tertua yang diketahui berasal dari pertengahan abad ke-18. Dulu ditulis pada bilah bambu, tanduk kerbau, dan kulit kayu. Aksara Rejang masuk Unicode pada versi 5.1 tahun 2008.',
     'Aksara Rejang, disebut juga <b>Kaganga</b> atau <b>Ka Ga Nga</b> dari tiga huruf pertamanya, adalah aksara untuk bahasa Rejang di Bengkulu (Rejang Lebong, Lebong, Kepahiang, Bengkulu Utara) dan daerah Rawas di Sumatera Selatan. Aksara ini termasuk keluarga aksara Brahmi, berkerabat dengan aksara <a href="../batak/">Batak</a>, Bugis, dan Kerinci, dan sudah dipakai sebelum Islam masuk ke daerah Rejang; naskah tertua yang diketahui berasal dari pertengahan abad ke-18. Dulu ditulis pada bilah bambu, tanduk kerbau, dan kulit kayu. Aksara Rejang masuk Unicode pada versi 5.1 tahun 2008.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Rejang?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Rejang langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya rup pada Curup = ra + tanda u + pa mati + virama. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Rejang langsung muncul di sebelahnya. Sorot atau sentuh suku kata untuk melihat uraiannya, misalnya <i>rup</i> pada <i>Curup</i> <span class="aks" lang="rej-Rjng">{C_CURUP}</span> = ra + tanda u + pa mati + virama. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Bagaimana menulis e pepet, é, dan diftong?',
     'Setiap huruf Rejang berbunyi a, dan juga dibaca e pepet, sehingga pepet ditulis tanpa tanda: Bengkulu ditulis ba + ng, ku, lu. Bunyi é memakai tanda e. Gabungan ai, au, eu, dan ea memakai tanda diftong sendiri, misalnya keu dan taneak. Bila dua vokal itu sebenarnya terpisah, beri petik di antaranya, misalnya ma\'in. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal, misalnya ia.',
     f'Setiap huruf Rejang berbunyi a, dan juga dibaca e pepet, sehingga <b>pepet ditulis tanpa tanda</b>: <i>Bengkulu</i> <span class="aks" lang="rej-Rjng">{C_BENGKULU}</span>. Bunyi <b>é</b> memakai tanda e. Gabungan <b>ai, au, eu, ea</b> memakai tanda diftong sendiri: <i>keu</i> <span class="aks" lang="rej-Rjng">{C_KEU}</span>, <i>taneak</i> <span class="aks" lang="rej-Rjng">{C_TANEAK}</span>. Bila dua vokal itu sebenarnya terpisah, beri petik di antaranya, misalnya <i>ma\'in</i>. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal: <i>ia</i> <span class="aks" lang="rej-Rjng">{C_IA}</span>.'),
    ('Apa itu tanda akhir, virama, dan huruf ngimbang?',
     'Aksara Rejang tidak memakai pasangan. Bunyi ng, n, r, dan h di akhir suku kata ditulis dengan tanda di atas atau di samping huruf. Konsonan akhir lainnya ditulis dengan hurufnya lalu diberi virama, misalnya tip. Bunyi sengau mb, nd, ngg, dan nj di depan vokal punya huruf sendiri yang disebut huruf ngimbang, misalnya mandi.',
     f'Aksara Rejang tidak memakai pasangan. Bunyi <b>ng, n, r, h</b> di akhir suku kata ditulis dengan tanda di atas atau di samping huruf. Konsonan akhir lainnya ditulis dengan hurufnya lalu diberi <b>virama</b>: <i>tip</i> <span class="aks" lang="rej-Rjng">{C_TIP}</span>. Bunyi sengau <b>mb, nd, ngg, nj</b> di depan vokal punya huruf sendiri yang disebut <b>huruf ngimbang</b>: <i>mandi</i> <span class="aks" lang="rej-Rjng">{C_MANDI}</span>.'),
    ('Apakah aksara Rejang punya angka dan tanda baca?',
     'Angka khusus Rejang tidak dikenal; naskah dan surat Rejang memakai angka biasa, jadi angka di alat ini tetap 0–9. Koma, titik, dan titik dua juga ditulis seperti biasa. Ada satu tanda khas, yaitu tanda bagian, yang di naskah lama biasa dipakai di awal dan akhir bagian. Tanda ini tidak wajib; ketik § untuk menulisnya, atau nyalakan pilihan Tanda bagian agar dipasang otomatis di setiap paragraf.',
     'Angka khusus Rejang tidak dikenal; naskah dan surat Rejang memakai angka biasa, jadi angka di alat ini tetap 0–9. Koma, titik, dan titik dua juga ditulis seperti biasa. Ada satu tanda khas, yaitu <b>tanda bagian</b> <span class="aks" lang="rej-Rjng">꥟</span>, yang di naskah lama biasa dipakai di awal dan akhir bagian. Tanda ini tidak wajib; ketik <b>§</b> untuk menulisnya, atau nyalakan pilihan <b>Tanda bagian</b> agar dipasang otomatis di setiap paragraf.'),
    ('Kenapa aksara Rejang tampil kotak-kotak?',
     'Perangkatmu belum punya font aksara Rejang. Pasang font Noto Sans Rejang. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar.',
     'Perangkatmu belum punya font aksara Rejang. Pasang font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Rejang">Noto Sans Rejang</a>. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>.'),
    ('Apakah alih aksara Rejang ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Rejang ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, dan Batak, serta font Sunda Pasangan.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    daftar.append(f'''    <details{' open' if i == 0 else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, dan <a href="../batak/">Batak</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Rejang</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/rejang/'; node['image'] = 'https://aksara.terus.in/rejang/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/rejang/#aplikasi'; node['name'] = 'Alih Aksara Rejang'
        node['url'] = 'https://aksara.terus.in/rejang/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/rejang/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Rejang (Kaganga)', 'Alih aksara aksara Rejang ke Latin', 'Tanda vokal, tanda akhir, dan virama',
                               'Huruf ngimbang mba, nda, ngga, nyja', 'Uraian tiap suku kata', 'Editor gambar aksara Rejang', 'Kata dan semboyan Rejang']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/rejang/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="rej-Rjng">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Rejang di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Rejang">Noto Sans Rejang</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../lontara/">Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Noto Sans Rejang © The Noto Project Authors, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Rejang%20(Kaganga)')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Frejang%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraRejang')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Teks yang disalin ke WhatsApp atau Instagram sering tampil kotak-kotak karena fontnya tidak ada.')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraRejang.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Kaganga', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Taneak Jang',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Taneak Jang\\nPat Petulai', jenis: 'dua', ukuran: 96, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = 'ꤰꤱꤲꤳꤴꤵꤶꤷꤸꤹꤺꤻꤼꤽꤾꤿꥀꥁꥆ';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Rejang di aksara.terus.in/rejang';")
rep("document.fonts.load('400 100px \"Aksara Rejang\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Rejang\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Rejang\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Rejang\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Rejang').replace('alih aksara Jawa ini', 'alih aksara Rejang ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/rejang')
s = s.replace('aksara Jawa', 'aksara Rejang').replace('Aksara Jawa', 'Aksara Rejang')
s = s.replace('aksara <a href="../jawa/">Rejang</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', 'lang="rej-Rjng"')

# Pemenggalan baris di editor: konsonan bervirama menempel ke suku kata sebelumnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uA953/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian semboyan */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
# Motif khas Rejang dan Bengkulu untuk pola editor dan latar bagian Huruf
import motif
# Di layar sempit keterangan judul tabel turun ke baris sendiri
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
# Pilihan "꥟ otomatis": bungkus setiap paragraf dengan tanda bagian (gaya naskah); bawaannya mati
rep(""".lbl .seg button{min-height:32px;padding:0 12px;font-size:13px}""",
    """.lbl .seg button{min-height:32px;padding:0 12px;font-size:13px}
.lbl .atur-kanan{display:flex;flex-wrap:wrap;gap:6px;justify-content:flex-end}
.lbl .pil-bagian{min-height:38px;padding:0 12px;font-size:13px;border:1px solid var(--line);border-radius:999px}
.lbl .pil-bagian .aks{font-size:15px;margin-left:2px}
.lbl .pil-bagian[aria-pressed=true]{background:var(--hover);color:var(--aksen);font-weight:600;border-color:var(--aksen)}""")
rep("""        <div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">""",
    """        <div class="atur-kanan hanya-maju"><div class="seg" role="group" aria-label="Spasi antarkata">""")
rep("""          <button type="button" id="m-spasi" aria-pressed="false" title="Kata dipisah spasi agar mudah dibaca">Berspasi</button>
        </div></div>""",
    """          <button type="button" id="m-spasi" aria-pressed="false" title="Kata dipisah spasi agar mudah dibaca">Berspasi</button>
        </div><button type="button" class="pil-bagian" id="m-bagian" aria-pressed="false" title="Gaya naskah: pasang tanda bagian di awal dan akhir setiap paragraf (pilihan, tidak wajib)">Tanda bagian <span class="aks" aria-hidden="true">꥟</span></button></div></div>""")
rep("const pasangan = true; let spasi = false, arah = 'maju';", "const pasangan = true; let spasi = false, bagian = false, arah = 'maju';")
rep("analisis(latin.value, { pasangan, spasi })", "analisis(latin.value, { pasangan, spasi, bagian })")
rep("alihAksara(latin.value, { pasangan, spasi })", "alihAksara(latin.value, { pasangan, spasi, bagian })")
rep("alihAksara(CONTOH[b.dataset.i], { pasangan, spasi })", "alihAksara(CONTOH[b.dataset.i], { pasangan, spasi, bagian })")
rep("window.editorAksara?.muat(arah === 'maju' ? latin.value : balik(latin.value), { pasangan, spasi });",
    "const sumber = arah === 'maju' ? latin.value : balik(latin.value);\n    window.editorAksara?.muat(bagian ? window.AksaraRejang.bungkusBagian(sumber) : sumber, { pasangan, spasi });")
rep("  $('m-spasi').addEventListener('click', () => setSpasi(true));",
    """  $('m-spasi').addEventListener('click', () => setSpasi(true));
  const setBagian = p => { bagian = p; $('m-bagian').setAttribute('aria-pressed', p); simpan('bagian', p ? 'ya' : 'tidak'); tulis(); };
  $('m-bagian').addEventListener('click', () => setBagian(!bagian));""")
rep("setSpasi(ambil('spasi') !== 'tidak');", "setSpasi(ambil('spasi') !== 'tidak'); bagian = ambil('bagian') === 'ya'; $('m-bagian').setAttribute('aria-pressed', bagian); tulis();")
rep("Ketik <b>§</b> untuk tanda bagian <span class=\"aks\">꥟</span>. Angka tetap 0–9.</p>",
    "Ketik <b>§</b> untuk tanda bagian <span class=\"aks\">꥟</span>, atau nyalakan <b>Tanda bagian</b> agar setiap paragraf dibuka dan ditutup otomatis seperti naskah lama (tidak wajib). Angka tetap 0–9.</p>")

s = motif.pasang(s, 'rejang', '#1d2a27')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))
