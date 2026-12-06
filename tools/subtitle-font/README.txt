Confirmed local subtitle replacement prototype. See SUBTITLE-HANDOFF-0.4.txt.
Build with Python,Pillow,numpy. Supply your own512x128 PCSX2 font dump and a TTF via command-line arguments. Output is a4x DDS atlas; original geometry and GS-range alpha retained.
Noto Sans is an alternate font tested in-engine; its upstream font/license are included. I used local Arial; no Arial TTF is bundled. T/t still requires review. Do not claim a complete0.4 runtime release.
