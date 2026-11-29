from docx import Document
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
P='/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx'
d=Document(P)
for p in d.paragraphs:
 if p.text.startswith('Required new determination —'):
  p.add_run(' The written sampling plan shall distinguish the actual stockpile-derived material and each affected lift or material change, including any buried material needing representative recovery; source identification, gradation, Atterberg limits and classification shall accompany the new determination. Rowan Bay shall provide the placement/source records, not treat the Block B log as evidence for Block A.')
 if p.text.startswith('Reconcile, investigate and re-review —'):
  p.add_run(' Rowan Bay shall identify affected zones and propose corrective access and sequencing; Vantree shall document the retests and their represented scope. Obtain the responsible Engineer/SEOR’s written disposition of the established non-conformance and inspection/sequence deficiencies before Karen’s acceptance recommendation and Adrian’s release decision.')
 if p.text.startswith('The adopted building code requires'):
  p.add_run(' Attendance for point testing is not documentation of continuous verification of proper materials, densities and lift thicknesses. Provide the special inspector’s contemporaneous placement/compaction reports and scope/attendance record, not merely additional density reports.')
# Restore readable house typography and robust table layout.
normal=d.styles['Normal'];normal.font.name='Calibri';normal.font.size=Pt(10)
normal.paragraph_format.space_after=Pt(5)
for i,t in enumerate(d.tables):
 t.autofit=False
 weights=([.76,.59,.5,1.0,.86,.86,1.12,1.06] if i==0 else [.86,1.08,1.8,1.13,1.88])
 widths=[6.75*x/sum(weights) for x in weights]
 for col,w in zip(t.columns,widths):col.width=Inches(w)
 pr=t._tbl.tblPr
 borders=OxmlElement('w:tblBorders')
 for edge in ['top','left','bottom','right','insideH','insideV']:
  e=OxmlElement('w:'+edge);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'B8C4CF');borders.append(e)
 pr.append(borders)
 for ri,row in enumerate(t.rows):
  trpr=row._tr.get_or_add_trPr();trpr.append(OxmlElement('w:cantSplit'))
  if ri==0:trpr.append(OxmlElement('w:tblHeader'))
  for c,w in zip(row.cells,widths):
   c.width=Inches(w)
   if ri==0:
    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'E7EDF2');c._tc.get_or_add_tcPr().append(sh)
   for par in c.paragraphs:
    par.paragraph_format.space_after=Pt(3);par.paragraph_format.space_before=Pt(3)
    for run in par.runs:run.font.name='Calibri';run.font.size=Pt(7 if i==0 else 8);run.bold=(ri==0)
d.core_properties.author='Adrian Vance — Thelbridge; materials / QA review: Karen Tarbray'
d.save(P)
print('Substantive revision pass 1 saved')
