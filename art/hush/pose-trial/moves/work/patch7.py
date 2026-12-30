from pathlib import Path
M=Path(__file__).resolve().parents[1]
s=(M/'ink_clean.py').read_text(encoding='utf8')
i=s.index('STRAY = {'); j=s.index('runs = [')
s=s[:i]+"STRAY = {(120, 568, 546), (123, 310, 435), (135, 426, 387), (140, 433, 384), (150, 373, 423), (150, 396, 560)}\n"+s[j:]
s=s.replace('frames-6','frames-7').replace('ink-marks.json','ink-marks-7.json').replace('finish.py 6-ink','finish.py 7-ink').replace('work/ink_find.py','work/ink_find7.py').replace('Landed rough 6','the frames of Landed rough 7 that differ from rough 6')
(M/'ink_clean_7.py').write_text(s,encoding='utf8')
