# -*- coding: utf-8 -*-
def items(lst, **kw):  # (emoji, head, body[, color])
    out = []
    for it in lst:
        d = dict(kind="item", emoji=it[0], head=it[1], body=it[2]); 
        if len(it) > 3: d.update(it[3])
        d.update(kw); out.append(d)
    return out
def quiz(q, emo, ans_emo, ans, fact):
    return [dict(kind="quiz", q=q, emoji="❓"), dict(kind="reveal", emoji=ans_emo, head=ans, body=fact)]
NUM = [("🍎","Satu"),("🐶","Dua"),("🎈","Tiga"),("⭐","Empat"),("🐟","Lima"),("🌸","Enam"),("🍌","Tujuh"),("🚗","Delapan"),("🐥","Sembilan"),("🍓","Sepuluh")]
V = [
 dict(slug="01-belajar-angka", cat="BELAJAR ANGKA", c1="#f97316", c2="#ec4899", accent="#db2777", bpm=112, key=0, pat=0,
  title="Yuk, Belajar Angka 1 sampai 10!", sub="Hitung bersama Robo", emojis=["🔢","🍎","🎈"],
  slides=[dict(kind="item", big=str(i), count=i, emoji=e, head=w, body="", dur=2.8) for i,(e,w) in enumerate(NUM,1)],
  desc="Belajar berhitung 1 sampai 10 bersama Robo. Ada gambar lucu untuk dihitung bareng!", tags="#Shorts #BelajarAngka #LaguAnak #BelajarBerhitung #VideoAnak"),
 dict(slug="02-belajar-warna", cat="BELAJAR WARNA", c1="#8b5cf6", c2="#06b6d4", accent="#7c3aed", bpm=108, key=2, pat=1,
  title="Yuk, Belajar Warna!", sub="Ada warna apa saja, ya?", emojis=["🌈","🎨","🖍️"],
  slides=items([("🍎","Merah","Apel berwarna merah.",dict(color="#e11d48")),("🍌","Kuning","Pisang berwarna kuning.",dict(color="#ca8a04")),
     ("🐸","Hijau","Katak berwarna hijau.",dict(color="#16a34a")),("🐳","Biru","Paus berwarna biru.",dict(color="#2563eb")),
     ("🍊","Oranye","Jeruk berwarna oranye.",dict(color="#ea580c")),("🍇","Ungu","Anggur berwarna ungu.",dict(color="#7c3aed")),
     ("🌸","Merah Muda","Bunga ini berwarna merah muda.",dict(color="#db2777"))]),
  desc="Mengenal warna merah, kuning, hijau, biru, oranye, ungu, dan merah muda bersama Robo.", tags="#Shorts #BelajarWarna #VideoAnak #EdukasiAnak #BelajarSambilBermain"),
 dict(slug="03-tebak-hewan", cat="TEBAK HEWAN", c1="#22c55e", c2="#0ea5e9", accent="#15803d", bpm=116, key=5, pat=2,
  title="Tebak Hewan: Siapa Aku?", sub="Ayo tebak bareng Robo", emojis=["🐘","🦒","🐧"],
  slides=quiz("Aku punya belalai panjang dan badanku sangat besar. Siapa aku?","", "🐘","Gajah!","Gajah memakai belalainya untuk minum dan mengambil makanan.")
   +quiz("Leherku sangat panjang dan aku suka makan daun di pohon tinggi. Siapa aku?","", "🦒","Jerapah!","Jerapah adalah hewan darat yang paling tinggi.")
   +quiz("Aku suka melompat dan membawa anakku di kantong perutku. Siapa aku?","", "🦘","Kanguru!","Anak kanguru namanya joey.")
   +quiz("Aku berbulu hitam putih, tidak bisa terbang, tapi pandai berenang. Siapa aku?","", "🐧","Pinguin!","Banyak pinguin tinggal di tempat yang dingin."),
  desc="Tebak-tebakan hewan seru untuk anak: gajah, jerapah, kanguru, dan pinguin.", tags="#Shorts #TebakHewan #VideoAnak #EdukasiAnak #KuisAnak"),
 dict(slug="04-suara-hewan", cat="SUARA HEWAN", c1="#f59e0b", c2="#ef4444", accent="#c2410c", bpm=120, key=-2, pat=0,
  title="Suara Hewan, Yuk Tirukan!", sub="Ikuti suaranya, ya", emojis=["🐱","🐶","🐮"],
  slides=items([("🐱","Meong, meong!","Itu suara kucing."),("🐶","Guk, guk!","Itu suara anjing."),("🐮","Mooo!","Itu suara sapi."),
     ("🐔","Kukuruyuk!","Itu suara ayam jantan."),("🐑","Mbeeek!","Itu suara domba."),("🦆","Kwek, kwek!","Itu suara bebek."),("🐸","Kwok, kwok!","Itu suara katak.")]),
  desc="Mengenal suara hewan: kucing, anjing, sapi, ayam, domba, bebek, dan katak.", tags="#Shorts #SuaraHewan #VideoAnak #BelajarSambilBermain #LaguAnak"),
 dict(slug="05-cuci-tangan", cat="HIDUP SEHAT", c1="#06b6d4", c2="#3b82f6", accent="#0369a1", bpm=104, key=0, pat=1,
  title="Yuk, Cuci Tangan yang Benar!", sub="Ikuti 4 langkahnya", emojis=["🧼","🙌","💦"],
  slides=items([("🚰","Basahi Tangan","Basahi tangan dengan air bersih yang mengalir.",dict(label="Langkah 1")),
     ("🧼","Pakai Sabun","Ambil sabun, lalu busakan di kedua tangan.",dict(label="Langkah 2")),
     ("👏","Gosok Tangan","Gosok telapak, punggung tangan, dan sela jari selama 20 detik.",dict(label="Langkah 3")),
     ("💦","Bilas dan Keringkan","Bilas sampai bersih, lalu keringkan dengan handuk bersih.",dict(label="Langkah 4"))]),
  desc="4 langkah mencuci tangan yang benar untuk anak: basahi, sabun, gosok, bilas.", tags="#Shorts #CuciTangan #HidupSehat #VideoAnak #EdukasiAnak"),
 dict(slug="06-belajar-bentuk", cat="BELAJAR BENTUK", c1="#a855f7", c2="#ec4899", accent="#9333ea", bpm=110, key=4, pat=2,
  title="Yuk, Kenalan dengan Bentuk!", sub="Ada bentuk apa saja?", emojis=["🔴","🟦","🔺"],
  slides=items([("🔴","Lingkaran","Bentuknya bulat, seperti bola dan roda.",dict(color="#dc2626")),
     ("🟦","Persegi","Punya 4 sisi yang sama panjang.",dict(color="#2563eb")),
     ("🔺","Segitiga","Punya 3 sisi dan 3 sudut.",dict(color="#ea580c")),
     ("⭐","Bintang","Punya 5 ujung yang runcing.",dict(color="#ca8a04")),
     ("❤️","Hati","Bentuk hati melambangkan kasih sayang.",dict(color="#db2777"))]),
  desc="Mengenal bentuk lingkaran, persegi, segitiga, bintang, dan hati.", tags="#Shorts #BelajarBentuk #VideoAnak #EdukasiAnak #BelajarSambilBermain"),
 dict(slug="07-nama-hari", cat="NAMA HARI", c1="#14b8a6", c2="#65a30d", accent="#0f766e", bpm=114, key=-5, pat=0,
  title="7 Hari dalam Seminggu", sub="Nyanyikan bersama Robo", emojis=["📅","🌞","🌙"],
  slides=items([("🌞","Senin","Hari pertama. Ayo semangat!",dict(label="Hari 1")),("📚","Selasa","Rajin belajar, ya!",dict(label="Hari 2")),
     ("🎨","Rabu","Hari di tengah minggu.",dict(label="Hari 3")),("⚽","Kamis","Ayo bermain dan berolahraga!",dict(label="Hari 4")),
     ("🌈","Jumat","Sebentar lagi akhir pekan!",dict(label="Hari 5")),("🚲","Sabtu","Waktunya bermain bersama keluarga.",dict(label="Hari 6")),
     ("🏡","Minggu","Hari santai bersama keluarga.",dict(label="Hari 7"))]),
  desc="Belajar nama 7 hari dalam seminggu: Senin sampai Minggu.", tags="#Shorts #NamaHari #BelajarAnak #VideoAnak #EdukasiAnak"),
 dict(slug="08-anggota-tubuh", cat="ANGGOTA TUBUH", c1="#f43f5e", c2="#f97316", accent="#be123c", bpm=118, key=2, pat=1,
  title="Anggota Tubuh dan Gunanya", sub="Ayo kenali tubuhmu", emojis=["👀","👂","🖐️"],
  slides=items([("👀","Mata","Untuk melihat."),("👂","Telinga","Untuk mendengar."),("👃","Hidung","Untuk mencium bau."),
     ("👄","Mulut","Untuk makan, minum, dan berbicara."),("🖐️","Tangan","Untuk memegang dan menulis."),("🦶","Kaki","Untuk berjalan dan berlari.")]),
  desc="Mengenal anggota tubuh dan fungsinya: mata, telinga, hidung, mulut, tangan, dan kaki.", tags="#Shorts #AnggotaTubuh #VideoAnak #EdukasiAnak #BelajarAnak"),
 dict(slug="09-tebak-tebakan", cat="TEBAK-TEBAKAN", c1="#6366f1", c2="#d946ef", accent="#4f46e5", bpm=122, key=0, pat=2,
  title="Tebak-tebakan Lucu untuk Anak", sub="Bisa jawab semuanya?", emojis=["🤔","💡","🎉"],
  slides=quiz("Hewan apa yang suka bergelantungan di pohon dan makan pisang?","", "🐒","Monyet!","Monyet pandai memanjat pohon.")
   +quiz("Buah apa yang berwarna kuning dan bentuknya melengkung?","", "🍌","Pisang!","Pisang harus dikupas dulu sebelum dimakan.")
   +quiz("Apa yang punya jarum tapi tidak bisa menjahit?","", "⏰","Jam!","Jarum jam menunjukkan waktu.")
   +quiz("Hewan apa yang berjalan sambil membawa rumahnya?","", "🐌","Siput!","Siput membawa cangkang di punggungnya."),
  desc="Tebak-tebakan lucu untuk anak: monyet, pisang, jam, dan siput.", tags="#Shorts #TebakTebakan #KuisAnak #VideoAnak #EdukasiAnak"),
 dict(slug="10-kata-ajaib", cat="BUDI PEKERTI", c1="#3b82f6", c2="#22c55e", accent="#1d4ed8", bpm=106, key=-3, pat=1,
  title="4 Kata Ajaib untuk Anak Baik", sub="Yuk, biasakan ya", emojis=["🙏","😊","🤝"],
  slides=items([("🙏","Tolong","Ucapkan saat meminta bantuan."),("😊","Terima Kasih","Ucapkan saat ada yang membantumu."),
     ("🤝","Maaf","Ucapkan saat kamu berbuat salah."),("🚶","Permisi","Ucapkan saat lewat di depan orang lain.")]),
  desc="4 kata ajaib untuk anak: tolong, terima kasih, maaf, dan permisi.", tags="#Shorts #KataAjaib #BudiPekerti #VideoAnak #EdukasiAnak"),
]
