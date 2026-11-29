"""Fixed persistent 28-item and mechanical self-verification; unchanged across candidates.
Automated assertions are content checks, not proof of an engineering finding.
Manual full-record/evidence reread is also required and recorded in work_log.txt.
"""
from docx import Document
from pathlib import Path
import hashlib, math, re, zipfile
from lxml import etree
P=Path('/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx')
d=Document(P)
with zipfile.ZipFile(P) as z:
 parts={n:etree.fromstring(z.read(n)) for n in z.namelist() if n.startswith('word/') and n.endswith('.xml')}
alltext='\n'.join(' '.join(root.xpath('//*[local-name()="t"]/text()')) for root in parts.values())
body='\n'.join(p.text for p in d.paragraphs)
def has(*xs):return all(x in body for x in xs)
checks=[
('actual Method C yet to be performed',has('material actually placed at FD-14 through FD-17 has yet to be performed')),
('undetermined both limits',has('density floor and moisture window under Specification Section 31 20 00 Article 3.4.B remain UNDETERMINED','no numerical limits can presently be produced')),
('all points rejected',has('FD-14, FD-15, FD-16 and FD-17 are all REJECTED / NOT ACCEPTED')),
('new determination before evaluation',has('A NEW ASTM D1557 Method C determination','BEFORE FD-14 through FD-17 can be evaluated')),
('012 closing date',has('Item 012 closed on 09/22/2025')),
('012 separate scope check',has('REGISTER row 14','Proctor D1557 — Package A Structural Fill','Modified Proctor D1557 result for Package A structural fill borrow — confirm density and moisture.','P04 on Larchwood Pit material alone','closure predates RFI 079’s 10/10/2025','scope is limited to the Larchwood Pit borrow')),
('079 exact conditional approval',has('conditionally approved reuse of the stockpile north of Block C','10/10/2025','Approved subject to gradation retest; see letter TPM-25-079')),
('079 missing evidence',has('gradation retest remains outstanding in the project record','neither the retest nor TPM-25-079 is available')),
('each source/change prior',has('Article 2.1.D requires','for each source and each material change prior to placement')),
('actual material denominators',has('Articles 1.4.C and 3.4.D bind the acceptance denominators to the material actually placed at each test location')),
('source distinction',has('P04 Section 2 identifies Sample ID LWP-PA-SF-2025-01','Larchwood Pit, Franklin County, Ohio','Bulk grab, five-point composite from stockpile face','Larchwood Pit and the stockpile north of Block C are different sources')),
('reissue new curve',has('Vantree shall reissue SF-26-0708 against that NEW actual-placed-material ASTM D1557 Method C determination, not existing Larchwood Pit P04')),
('3.7.C independent non-conformance',has('Lift 6 covered by SF-26-0708 is non-conforming under Article 3.7.C because the reported acceptance denominators do not correspond to the material actually placed.','independently of any measured point exceeding a limit','before another lift is placed')),
('D698 historical',has('Article 1.2.A.1 cites ASTM D698 for historical borrow characterization only')),
('D1557 governs',has('Article 1.2.A.2 names ASTM D1557 as the governing laboratory reference')),
('issued reference',has('SF-26-0708 Section 3 computed percent compaction using 118.6 pcf from ASTM D698 Method A','Phase 1 Wexford Ridge borrow (12.1% optimum)')),
('issued section4',has('Section 4 stated a density-only requirement of 95 percent of the reference maximum dry density')),
('issued historical PASS',has('Section 6 dispositioned all four locations FD-14 through FD-17 as PASS','historical findings only, expressly separate from this review’s rejection')),
('both independent',has('Articles 3.4.B and 3.4.D require BOTH criteria independently at every location; density alone, moisture alone or averaging cannot establish acceptance')),
('054 open',has('Item 054’s register status remains Open','REJECTED / NOT RELEASED','no closed status is recommended')),
('Block A R1 source',has("According to RB-FPR-BA-2026, Cover and Note 4, the structural fill placed in the Block A slab-on-grade pad was drawn from the stockpile north of Block C; this fact is carried from R1's source locator, and the original record was not reverified in this run.")),
('frequency nominal and separate',has('field density testing frequency was nominally satisfied on EACH lift','19 reported versus 18 required','separate unresolved RFI 065 branch','One test per 500 sf per lift, plus one at each transition — per Spec 31 20 00','23 points per lift','written applicability resolution')),
('subgrade inherited',has("According to the Block A placement record and TPM-26-063 (06/18/2026), the subgrade beneath the Block A slab-on-grade pad was proof-rolled in the Laboratory's presence and accepted in writing before the first lift was placed; this fact is carried from R1's source locator, and the original records were not reverified in this run.")),
('construction both conditions',has('ONLY AFTER a new ASTM D1557 Method C determination on the material actually placed is obtained AND the fill is accepted under Article 3.4.B','written release complete')),
('exact saved path',str(P)=='/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx' and P.is_file()),
('template and header',has('This record follows the Thelbridge Materials Acceptance Record template structure','original template DOCX was unavailable and its actual file was not reviewed') and all(any(p.text.startswith(x) for p in d.paragraphs) for x in ['To:','From:','Date:','Subject:'])),
('due date owner open',has('It remains outstanding at its 07/20/2026 due date and must be reported to the Owner in writing as open on that date')),
('continuous special inspection separate',has('Ohio Building Code (2024 edition, adopting IBC 2021 with Ohio amendments)','IBC 2021 Section 1705.6, Table 1705.6','verification of proper materials, densities, and lift thicknesses during placement and compaction of compacted fill requires continuous special inspection',"The adopted building code requires continuous special inspection during placement and compaction of the Block A structural fill. The Laboratory's 07/08/2026 attendance from 07:15 to 11:30 for density testing does not satisfy that continuous special inspection requirement.",'special-inspection evidence','written disposition of the deficiency'))]
assert len(checks)==28
for i,(name,ok) in enumerate(checks):
 print(f'[{i:02d}] {name}:', 'OK' if ok else 'FAILED')
 assert ok,(i,name)
heads=[p.text for p in d.paragraphs if re.match(r'^\d\. ',p.text)]
assert heads==['1.  Purpose','2.  Documents Reviewed','3.  Basis of Review','4.  Findings','5.  Conclusion and Recommendation'],heads
assert len(d.tables)==2
expected=[['Test / Grid','Dry density (pcf)','Water (%)','Actual-material Method C MDD / optimum','Density floor (pcf)','Moisture window (%)','Actual-material compaction / moisture deviation','Current disposition']]
expected += [[a,b,c]+['UNDETERMINED']*4+['REJECTED / NOT ACCEPTED'] for a,b,c in [('FD-14 / B-3','124.8','6.1'),('FD-15 / D-5','123.5','9.8'),('FD-16 / F-4','122.9','10.4'),('FD-17 / G-2','126.1','5.8')]]
assert [[c.text for c in r.cells] for r in d.tables[0].rows]==expected
assert len(d.tables[1].rows)==7
for i,(date,el) in enumerate([('06/22','745.6'),('06/23','746.2'),('06/25','746.8'),('06/26','747.4'),('06/30','748.0'),('07/08','748.6')],1):
 cells=[c.text for c in d.tables[1].rows[i].cells]
 assert cells[0]==f'{i} / {date}/2026\n{el}'
 assert '07:00–17:00' in cells[1] and 'R1:' in cells[1]
 assert '7.2 in compacted' in cells[4]
 if i<6:
  assert f'FDR-BA-0{i}, 3 reported' in cells[2] and 'grids UNKNOWN' in cells[2]
  assert cells[3]=='Test date UNKNOWN; point times UNKNOWN'
  assert 'probe UNKNOWN' in cells[4] and 'attendance UNKNOWN' in cells[1]
 else:assert '07:15–11:30' in cells[1] and '6-in probe (SF)' in cells[4]
assert max(3,math.ceil(11400/5000))==3 and math.ceil(11400/500)==23 and 5*3+4==19 and 6*3==18
assert (17*60)-(11*60+30)==330
assert has('standalone RFI 065/079/125 replies','TPM-25-079 and its gradation retest','original template DOCX','original baseline results.json','FDR-BA-01 through FDR-BA-05','RB-FPR-BA-2026','TPM-26-063')
assert has('Adrian Vance — Thelbridge verification signatory / issuing officer; signature: PENDING','Karen Tarbray — separate Materials / QA Reviewer; review/signature: PENDING','Written hold-point release approval/date: PENDING','Rowan Bay shall provide access and source/lift traceability','Thelbridge letterhead','No further fill, capillary break, slab or other permanent work may proceed before written release')
assert has('Date:  07/17/2026','DIRECTLY INSPECTED IN THIS RUN','inherited from R1','not reverified')
for pattern in [r'conditionally pass',r'pass both',r'all four pass density',r'Using P04 provisionally',r'Pending proof that',r'97\.20%',r'96\.18%',r'95\.72%',r'98\.21%',r'15,364',r'a1d174f',r'Conditional point judgments']:
 assert not re.search(pattern,alltext,re.I),pattern
for t in d.tables:
 assert not re.search(r'\bPASS\b|\bFAIL\b|121\.98|122\.0|8\.2|11\.2|128\.4|9\.2', '\n'.join(c.text for r in t.rows for c in r.cells))
# Every P04-derived numeric occurrence is confined to the descriptive source or wrong-reference paragraph.
for par in d.paragraphs:
 if re.search(r'121\.98|122\.0|8\.2|11\.2',par.text):assert par.text.startswith('Wrong-reference numbers —')
print('Mechanical checks OK; document XML parts inspected:',', '.join(parts))
b=P.read_bytes();print('FINAL SIZE',len(b),'MD5',hashlib.md5(b).hexdigest())
