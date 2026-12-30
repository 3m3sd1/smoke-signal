from pathlib import Path
M=Path(__file__).resolve().parents[1]
s=(M/'ink_clean.py').read_text(encoding='utf8')
i=s.index('STRAY = {'); j=s.index('runs = [')
s=s[:i]+"""STRAY = {(123, 569, 546), (126, 302, 421), (128, 391, 580), (131, 316, 449), (136, 443, 378), (136, 453, 371), (137, 420, 383), (150, 372, 443), (150, 376, 443),
         (150, 394, 579), (152, 352, 465), (155, 338, 462), (162, 496, 589), (164, 362, 460), (166, 487, 424), (169, 457, 350), (169, 454, 352), (169, 449, 353),
         (170, 458, 347), (171, 449, 349), (171, 445, 350), (173, 596, 479), (177, 347, 464), (179, 320, 443), (179, 612, 628), (181, 323, 418), (183, 344, 413),
         (184, 402, 552), (186, 308, 415)}
"""+s[j:]
s=s.replace('frames-6','frames-8').replace('ink-marks.json','ink-marks-8.json').replace('finish.py 6-ink','finish.py 8-ink').replace('work/ink_find.py','work/ink_find8.py').replace('rough 6','rough 8')
(M/'ink_clean_8.py').write_text(s,encoding='utf8')
