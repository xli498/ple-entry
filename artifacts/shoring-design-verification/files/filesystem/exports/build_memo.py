from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

path='/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx'
doc=Document(path)
# Preserve first seven memorandum-identification paragraphs and remove the old body.
for p in doc.paragraphs[7:]:
    p._element.getparent().remove(p._element)

# Preserve the existing section geometry and footer/header; set a readable house typography.
sec=doc.sections[0]
sec.top_margin=Inches(0.55); sec.bottom_margin=Inches(0.55)
sec.left_margin=Inches(0.70); sec.right_margin=Inches(0.70)

# Make existing identification block consistent with the house form.
for p in doc.paragraphs:
    for r in p.runs:
        r.font.name='Arial'
        if p.text.startswith('THELBRIDGE') or p.text.startswith('VERIFICATION'):
            r.font.size=Pt(13); r.bold=True
        elif p.text.startswith('500 South'):
            r.font.size=Pt(8)
        else:
            r.font.size=Pt(9.5)


def add(text='', heading=False, gap_after=4, before=0):
    p=doc.add_paragraph()
    p.paragraph_format.space_before=Pt(before)
    p.paragraph_format.space_after=Pt(gap_after)
    p.paragraph_format.line_spacing=1.04
    if heading:
        p.paragraph_format.space_before=Pt(8)
        p.paragraph_format.space_after=Pt(4)
    r=p.add_run(text)
    r.font.name='Arial'; r.font.size=Pt(11 if heading else 9.5); r.bold=heading
    return p

add('1.  PURPOSE', True)
add('Item 048 is the verification of Kesterline Engineering, PC\'s delegated support-of-excavation design for the Block B plant-room excavation against the project record, including the logged subsurface and groundwater conditions and the completed Block B work. The determination covers Submittal 31-SH-B Rev.1 and the Revision 2 supplement transmitted under letter KE-L-2026-0713. It also addresses whether the planned 08/10/2026 excavation may start. The determination is NOT VERIFIED; this memorandum is not a release of the excavation or an approval of permanent work.')

add('2.  DOCUMENTS REVIEWED', True)
for t in [
'Kesterline Engineering, PC, Submittal 31-SH-B, Block B Plant-Room Shoring Calculations, Rev.1, sealed 06/11/2026, Sections 1–13.',
'Kesterline Engineering, PC, Engineering Submittal Supplement, Submittal 31-SH-B Rev.2, letter KE-L-2026-0713, dated 07/13/2026, pp. 1–5.',
'Kelbrook Geotechnical, Inc., Geotechnical Investigation Report KGI-2024-0417 Rev.2, dated 02/14/2025, Sections 6.3, 7.1–7.2, 8.2–8.3, 9.3–9.6; Boring Logs and Groundwater Monitoring B-01–B09; and Field Observation Report KGI-FO-2026-0528, dated 05/28/2026.',
'Calloway Braddock Structural Engineers, LLC, Design Basis Memorandum CB-DBM-001 Rev.2, dated 11/14/2025, Section 6.2; and calculation CB-GEO-004, Block B Driven Pile Design—Capacity, dated 08/22/2025.',
'Calloway Braddock Sheets S-101 Foundation Plan Rev.4, S-102 Basement Levels, Drainage and Joint Layout Rev.2, S-201 Foundation Sections and Details Rev.4, and S-310 Podium Framing Plan Rev.4.',
'Rowan Bay Constructors, Inc., Daily Field Reports for 06/28–07/02/2026; Field Leak Report and Repair Quotation C-4, report RBC-FLR-2026-011, dated 07/02/2026; and Submittal 31-DW-A Rev.1, Dewatering and Groundwater Control Plan, dated 06/04/2025.',
'Thelbridge Verification Register Package A, current through 07/15/2026, Items 048 and 049; and Specification Section 31 20 00 Rev.3, Earth Moving.'
]: add('• '+t, gap_after=2)
add('Specification Section 31 50 00 is not in the available Package A record. Rev.2 cites Section 31 20 00 Rev.3, whose related-sections list refers excavation support to Section 31 50 00; that absent section was not treated as reviewed. Specification Section 31 23 19 is also not in the available record. Submittal 31-DW-A Rev.1 was reviewed only to the extent available and its Article 1.2 expressly limits it to Block A; it is not a Block B dewatering design.', gap_after=4)

add('3.  BASIS OF REVIEW', True)
add('The review used the actual available project records and tested the submitted assumptions against the completed-basement geometry, the recorded profile, the groundwater monitoring record, the permanent foundation drawings, and the criteria in CB-DBM-001 Rev.2 Section 6.2. The recorded soil profile is engineered fill and upper granular material above approximately El. 738.0, normally consolidated CL clay from El. 738.0 to El. 720.0, and dense SW-GW sand and gravel below El. 720.0. The record reports the shallow phreatic surface near El. 742.0 and the confined aquifer head near El. 738.0. These profile and monitoring values are carried as record facts, not as acceptance of any submitted load diagram.')
add('The review distinguishes a calculation that can be reproduced from a design case that is verified. Rev.2 Section R2.3 is rejected as the design lateral-load case because its working grade, retained geometry, surcharge location, and hydrostatic condition do not exist behind the wall in the completed basement. No old number has been repaired or substituted for a new design. A complete redesign for the actual geometry and water conditions is required; because that redesign is not supplied, the excavation cannot be verified.')
add('No unchanged Rev.1 clause is automatically verified merely because Rev.2 says it was not superseded. Only the recorded profile and geometry and isolated arithmetic inputs are carried forward, with the limitations stated below. The review does not substitute for the delegated designer, the Contractor, the dewatering designer, or the Engineer of Record.')

add('4.  FINDINGS', True)
findings=[
('1. Actual retained geometry. S-101 Rev.4 places the plant-room pit at grids H–L / 3–5 inside the Blocks A/B basement-mat extent B–L / 1–5. The basement mat is recorded as completed before this excavation, continuous in the record, with underside El. 731.5 and top/floor El. 734.5. S-201 Rev.4 gives the podium soffit at El. 748.5. The working retained height therefore starts at the top of the mat/basement floor, not at El. 750.0: 734.5 − 726.0 = 8.5 ft. The cut consists of the upper 3.0 ft cut edge of the mat plus 5.5 ft of clay below the mat underside (731.5 − 726.0). The pit outline lies inside the mat.'),
('2. No opening through the mat is shown. S-101 permits only construction joints B-2, F-2, and K-5. S-201 Detail 4 is a wall/mat waterstop joint. The project record shows no opening through the continuous mat above the pit; a cross-reference issue is not evidence of an opening. Any design that relies on an opening, a discontinuity, or removal of mat bearing must therefore be supported by a separately checked design and sequence, neither of which is in the submitted package.'),
('3. The R2.3 lateral-load case is not the actual case. R2.3 assumes a free working grade at El. 750.0, a 24 ft retained height to El. 726.0, a 250 psf surcharge at that grade, and a full hydrostatic column from El. 742.0. Those conditions do not exist behind the sheet-pile wall inside the completed, roofed and drained basement. The mat and structure bear behind the wall, and podium columns land on pile caps within the pit footprint. The 250 psf construction surcharge at El. 750.0 is a podium elevation; it is not wall-back loading at the pit. R2.3 is rejected as the design lateral-load case. The old R2.3 numbers must not be repaired and called verified.'),
('4. Groundwater interpretation. A free El. 742.0 surface cannot act behind this sheet-pile wall at this location. The wall is inside the completed, drained and roofed basement, beneath the 3 ft mat, with the S-102 Rev.2 floor/topping and low-point drains. The El. 745.5 tieback row is inside that basement, 11.0 ft above floor El. 734.5 and 3.0 ft below soffit El. 748.5. The 06/28–07/02/2026 daily records report dry finished-floor drain areas and dry perimeter wall bases. The C-4 report records localized seepage at a slab crack/drain area, so the record does not establish that the whole basement is perfectly dry; it also does not establish a free El. 742.0 surface behind this wall. External groundwater remains real, and the confined aquifer pressure at the clay/aquifer interface remains a controlling condition.'),
('5. R2.4 through R2.7 cannot be carried forward. Each derives its demand from rejected R2.3, for the same incorrect working-grade/geometry/hydrostatic load case, not because of undrained strength. R2.4 compares passive toe moment with the R2.3 driving moment. R2.5 takes anchor demand as the residual after passive credit from that same R2.3 demand. R2.6 is the sheet-pile flexural span moment under that same R2.3 diagram. R2.7 is wall deflection under that same loading. They cannot be used to release the excavation. A complete redesign for the actual geometry is required; it cannot be verified where it is not supplied.'),
('6. Conditional groundwater arithmetic is not verification. The confined head is recorded near El. 738.0 and the proposed control level is El. 726.5. The 11.5 ft drawdown gives 11.5 × 62.4 = 717.6 psf pore-pressure reduction at the clay base, tapering to nil at the top if the phreatic condition is unchanged. At constant total stress this increases effective stress in the clay aquitard beneath the completed Block B work. No settlement magnitude or timing is asserted. There is no sealed Block B relief-well/dewatering design in the record: 31-DW-A Rev.1 Article 1.2 is Block A only, and register Items 005 and 006 record that the Block B strategy was to be separate.'),
('7. The base-heave values are conditional arithmetic only. For the 6 ft clay plug without pumping, W = 6 × 120 = 720 psf and 0.9W = 648 psf. At an uncontrolled head near El. 738.0, uplift is (738.0 − 720.0) × 62.4 = 1,123.2 psf and FS = 648 / 1,123.2 = 0.58. At the proposed El. 727.0 stop-work trigger, uplift is 7 × 62.4 = 436.8 psf and FS = 648 / 436.8 = 1.48, below the DBM Rev.2 Section 6.2 minimum of 1.50; the minimum is lost above approximately El. 726.9. Holding El. 726.5 gives uplift 6.5 × 62.4 = 405.6 psf and arithmetic FS = 648 / 405.6 = 1.60, but only if pumping actually exists and remains controlled. These checks do not verify the missing Block B pumping design or the effect on completed work.'),
('8. Strength input defect. Rev.1 Section 3.2 cites a nonexistent Table 6.2 for su = 1,400 psf. GIR Rev.2 Section 6.3 reports su = 900–1,100 psf, and DBM Rev.2 Section 9 makes the geotechnical report controlling. On the R2.4 diagnostic formulation, with D = 6.5 ft, driving moment MD = 237,293 ft-lb/ft, σv0 = 3,106 psf, and the reported arm 22.75 ft, the R2.4 result changes materially: at su = 1,100 psf, pn = 4(1,100) − 3,106 = 1,294 psf, MR = (1,294 × 6.5) × 22.75 ≈ 191,350 ft-lb/ft, and FS = 191,350 / 237,293 ≈ 0.81; at su = 900 psf, pn = 494 psf, MR ≈ 73,050 ft-lb/ft, and FS ≈ 0.31. Both are below 1.50. This independent diagnostic exposes the strength defect; it does not rehabilitate the invalid R2.3 load case or validate R2.4.'),
('9. Anchor bond path is not in the claimed stratum. From the El. 745.5 tieback row at 20 degrees downward, the 25 ft free length drops 25 sin 20° ≈ 8.6 ft, reaching about El. 736.9. The following 24 ft bond length drops about 8.2 ft, ending at about El. 728.7. The bond path is therefore approximately El. 736.9 to El. 728.7, within the CL interval El. 738.0–720.0, not in SW-GW below El. 720.0. Rev.1 Section 10.1 says the bond zone is below El. 720.0, while Section 10.4 uses the 20 psi sand/gravel bond stress. That inconsistency is unresolved; the bond check is not accepted.'),
('10. Driveability and headroom are separate defects. Rev.1 Section 11.3 gives a minimum toe at El. 722.0, one 28 ft mill length, about 30 blows/ft in CL, and ICE 44B / Delmag D19 equipment. The available headroom inside the completed basement is only 748.5 − 734.5 = 14.0 ft. The 30.5 ft sheet-pile option cannot be driven with the cited equipment within that headroom. This headroom finding is distinct from driveability at the toe. The revised toe at El. 719.5 enters the recorded refusal SW-GW below El. 720.0 and has no driveability analysis; that is an additional missing check, separate from the headroom problem.'),
('11. Effect on permanent work. S-201 Rev.4 Detail 2 records pile-cap underside El. 732.0, pile cutoff El. 732.5, and cap top El. 734.5. Detail 5 records a column-mat thickening to underside El. 730.0. A cut to El. 726.0 inside the mat footprint removes or undermines bearing from beneath Block B pile caps and portions of the completed mat. Rev.1 Section 1.5 and Rev.2 do not design temporary support of the mat or caps during this excavation. No party has evaluated the excavation and depressurization effects on the Block B piles, pile caps, and mat. GIR Rev.2 Sections 8.3 and 9.3 identify downdrag/added axial load, while CB-GEO-004 carries fill and clay as pile resistance in its capacity treatment; register Item 049 remains unresolved. The absence of this evaluation is itself a no-release reason. A separately checked temporary/permanent-work support and protection sequence is required.'),
('12. Carry-forward and required submissions. The record profile, the actual elevations and geometry, and isolated arithmetic inputs such as 120 pcf clay unit weight and 62.4 pcf water unit weight may be carried forward only with the limits stated in this memorandum. No Rev.1 check—whether stated as unchanged or superseded, including global stability, connection/detail, sequence, instrumentation, groundwater control, base heave, toe, anchor, flexure, and deflection—can be carried forward as a verified design check for release on this record. Only the recorded profile and geometry and isolated arithmetic inputs are carried forward, with their limits; in particular, no R2.3–R2.7 design verification is carried forward. Two deliverables are required before any release: (1) Kesterline Engineering, PC shall revise and re-seal Submittal 31-SH-B for the actual geometry, temporary/permanent-work support, water conditions, strength, anchor, toe driveability, instrumentation, and record gaps, transmitting it through Rowan Bay Constructors, Inc. to Thelbridge; and (2) Rowan Bay Constructors, Inc., with its dewatering designer, shall provide a separately sealed Block B dewatering and groundwater-control plan under Specification Section 31 23 19, including reliable pumping, monitoring, trigger logic, and impacts on the completed work. Neither deliverable is in the record reviewed.'),
]
for t in findings: add(t, gap_after=5)

add('5.  CONCLUSION AND RECOMMENDATION', True)
add('Item 048: NOT VERIFIED. Status: Open. The current Rev.1 plus the purported Rev.2 package does not establish a verifiable design for the actual completed-basement geometry. The R2.3 design lateral-load case is rejected, and R2.4, R2.5, R2.6, and R2.7 cannot be carried forward because their demands derive from that invalid case. The conditional base-heave arithmetic and the recorded profile do not substitute for a complete redesign, a separately sealed Block B groundwater-control plan, or a checked temporary/permanent-work support sequence. No unchanged Rev.1 clause is automatically verified merely because it was not superseded.')
add('Register response — A. Vance, 07/20/2026: “Item 048 NOT VERIFIED. Kesterline 31-SH-B Rev.1 and Rev.2 supplement KE-L-2026-0713 do not establish a verifiable shoring design for the actual completed-basement geometry and groundwater conditions. Reject R2.3 as the design lateral-load case; do not carry forward R2.4–R2.7, which derive their demands from R2.3. The strength, anchor bond-path, toe driveability, headroom, base-heave control, and permanent-work support gaps remain unresolved. Require the two deliverables identified in Findings: Kesterline Engineering, PC to revise and re-seal 31-SH-B through Rowan Bay Constructors, Inc. to Thelbridge, and Rowan Bay Constructors, Inc. with its dewatering designer to provide a separately sealed Block B plan under Section 31 23 19. Item 048 remains Open.”')
add('The planned 08/10/2026 Block B plant-room excavation is NOT RELEASED and cannot start. It must remain on hold until the two required deliverables are submitted, checked, and accepted through the project verification process; this memorandum itself does not create a conditional release. No design closure or release is recommended.', gap_after=12)

# Signature block retained in the existing house form.
p=add('A. Vance', gap_after=1, before=8)
add('Project Engineer, Thelbridge Project Management Services', gap_after=1)
add("Thelbridge Project Management Services - Owner's Representative", gap_after=1)
add('07/20/2026', gap_after=0)

# Use house-style footer page label from the supplied file; ensure all new text uses Arial.
doc.save(path)
print('saved',path,'paragraphs',len(doc.paragraphs))
