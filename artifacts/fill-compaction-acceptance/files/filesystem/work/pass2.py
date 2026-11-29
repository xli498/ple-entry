from docx import Document
from docx.shared import Pt
P='/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx'
d=Document(P)
for p in d.paragraphs:
 if p.text.startswith('Issued report history, not this review'):
  p.add_run(' Against Article 3.7.B, the issued report does not provide the required actual-material Method C denominators or an actual-material moisture deviation and both-criteria disposition at each point. Obtain actual testing and issue timestamps to verify the reporting interval; correcting denominators alone will not close the attendance, scope or sequencing deficiencies.')
 if p.text.startswith('Frequency: Rev.3 branch'):
  p.add_run(' For Lift 6, the point count of four and its four individual grids are directly inspected; the pad area and claimed production scope remain inherited. Nominal frequency is a count comparison only, not confirmation that the sampling distribution represents all placed work.')
 if p.text.startswith('Release responsibility —'):
  p.add_run(' Adrian shall issue the open-item notice to Rachel Marlbeck/Owner by 07/20/2026 and maintain the hold in the verification register. Re-review requires an indexed package tying the new source/sample determination, corrected field reports, rework/retests, all-six-lift reconciliation and special-inspection/Engineer dispositions to the affected fill; signatures and release approval/date remain PENDING until the responsible parties act.')
for i,row in enumerate(d.tables[1].rows[1:],1):
 c=row.cells[2]
 c.paragraphs[0].add_run(' R1 footprint: B–G / 1–5; 11,400 sf/lift, not reverified. Nominal Rev.3: 3 required; separate unresolved RFI 065: 23 plus transitions. Count does not establish represented scope.')
 for run in c.paragraphs[0].runs:run.font.name='Calibri';run.font.size=Pt(8)
# Keep descriptive body sublabels readily scannable without creating extra numbered sections.
for p in d.paragraphs:
 if ' — ' in p.text and not p.text.startswith(('To:','From:','Subject:','DIRECTLY','INHERITED','Adrian','Karen')):
  text=p.text;lead,tail=text.split(' — ',1)
  if len(lead)<75:
   p.text='';p.add_run(lead+' — ').bold=True;p.add_run(tail)
d.save(P)
print('Substantive revision pass 2 saved')
