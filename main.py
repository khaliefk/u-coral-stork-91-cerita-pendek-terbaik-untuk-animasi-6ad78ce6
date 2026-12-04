import os

STORY = """Suara di Layar

Di dermaga Pak Sardi menjahit jaring. Tiap malam ia menyeduh dua kopi: satu diminumnya, satu dibiarkan dingin menghadap laut. Menuang gelas kedua, tangannya gemetar, kopi tumpah.

Jaringnya menangkap suara: tawa anak tenggelam, benang perak di simpulnya. Ia menggulungnya ke botol kaca, menulis nama di tutup.

Malam itu tersangkut suara istrinya: "Sardi, pulang," dari karam sepuluh tahun lalu. Ibu jarinya memutar tutupnya setengah putaran, berhenti, menekannya lagi. Sekali dibuka, suara itu jadi buih.

Subuh Rian, pengantin baru, berlayar; istrinya menunggu dengan selendang. Sardi mengurai benang perak isi botol istrinya, menjahitnya lagi huruf demi huruf: "Rian, pulang," di layar Rian. Badai naik, ombak setinggi tiang, lampu dermaga padam. Melenceng, layar bergetar memanggil; lurus, melembut.

Paginya Rian pulang menuruti suara itu. Pak Sardi menyeduh kopi, satu gelas saja. Tangannya tak gemetar. Di tutup botol ia menulis: sudah pulang lewat perahu orang lain.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(STORY)
