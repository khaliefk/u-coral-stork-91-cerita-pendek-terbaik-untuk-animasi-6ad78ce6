import os

STORY = """Suara di Layar

Di dermaga Pak Sardi menjahit jaring. Tiap malam ia menyeduh dua kopi: satu diminumnya, satu dibiarkan dingin menghadap laut. Menuang gelas kedua, tangannya gemetar, kopi tumpah.

Jaringnya menangkap suara: tawa anak tenggelam, benang perak di simpulnya. Ia menggulungnya ke botol kaca, menulis nama di tutup.

Malam itu tersangkut suara istrinya: "Sardi, pulang," dari karam sepuluh tahun lalu. Ibu jarinya memutar tutupnya setengah putaran, berhenti, menekannya lagi. Sekali dibuka, suara itu jadi buih.

Jelang subuh Rian, pengantin baru, hendak berlayar; istrinya menunggu, selendang di tangan. Sardi mengurai simpul nama benang itu, menjahitnya lagi huruf demi huruf: "Rian, pulang," di layar Rian. Di laut badai naik, ombak setinggi tiang, lampu dermaga padam. Layar terus memanggilnya pulang.

Paginya Rian pulang, dituntun suara layarnya. Pak Sardi menyeduh kopi, satu gelas saja. Tangannya tak gemetar. Di tutup botol ia menulis: sudah pulang lewat perahu orang lain.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(STORY)
