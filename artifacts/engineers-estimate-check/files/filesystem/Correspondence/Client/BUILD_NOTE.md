# R4 build and acceptance record

## Identity and workflow
- Verified staged R1 identity before editing: 46,591 bytes; MD5 3792366675ec3217a3d578d100a4f363. Pristine copy: `/tmp/R1_pristine.docx` (identity rechecked).
- Read original plan C-6, C-8 and C-9 text, entire published schedule including Section 2 notes, alternative-rate search, §12.02 and Addendum No. 1 §§11.05–11.07; read Estimate formulas and cached values at rows 20–33, 174–193 and HGL Pipe Schedule / basis notes.
- Complete revised memo saved early (within first ten tool calls), then two focused passes with the complete DOCX kept on disk: independent arithmetic/pricing audit; saved-document readback and acceptance audit. No other estimate section changed.

## Pass A: full source-based Decimal ledger

| Item | Reviewed quantity | Unit | Rate | Exact extension |
|---|---:|---|---:|---:|
| 2.04 | 870 | LF | 172 | 149640.00 |
| 2.06 | 687 | LF | 258 | 177246.00 |
| 2.08 | 1334 | LF | 372 | 496248.00 |
| 2.30 | 12 | EA | 4850 | 58200.00 |
| 2.34 | 2 | EA | 3900 | 7800.00 |
| 2.36 | 10 | EA | 8750.00 | 87500.00 |
| 2.39 | 60 | CY | 1150 | 69000.00 |
| 2.40 | 2 | EA | 5400 | 10800.00 |
| 2.42 | 500 | SY | 86 | 43000.00 |
| 2.44 | 10000 | CY | 9.75 | 97500.00 |
| 2.45 | 1 | LS | 28000 | 28000.00 |
| 2.46 | 1400 | LF | 34 | 47600.00 |
| 2.99 | 1 | LS | 2300 | 2300.00 |
| 2.03 | 1E+2 | LF | 138.00 | 13800.00 |
| 2.38 | 22.02 | VF | 685.00 | 15083.70 |
| Ramp | 0 | unmatched | 0 | 0.00 |

Pass A = sum(quantity × rate for all 16 ledger rows, including each carry once) = $1,303,717.70.

## Pass B: independent issued-estimate reconciliation
Issued quantities and rates reread from Estimate rows 20–32, products recomputed = $1,276,934.00, agreeing with row 33 cached SUM(F20:F32). No cached subtotal taken on trust.
Pass B = $1,276,934.00 − $89,600.00 + $87,500.00 + $13,800.00 + $15,083.70 = $1,303,717.70. Net +$26,783.70.
Executed assertion: Pass A == Pass B == Decimal("1303717.70"). No plug; no ramp addition.

## Revision pass 1 — independent quantity, pricing and arithmetic audit
- Reopened saved DOCX ledger; parsed every reviewed quantity/rate/extension and independently multiplied with Decimal; sum $1,303,717.70. Every extension agreed.
- HGL R1–R4 = 869.58 LF (36 in), R5–R7 = 686.51 LF (48 in), R8–R13 = 1,093.56 LF plus R14 Line B 240 LF = 1,333.56 LF (60 in). Ceiling applied per price line = 870 / 687 / 1,334 LF. C-8 endpoint total 2,649.65 ft vs narrative 2,649.67 ft differs 0.02 ft; rounded quantities unaffected. No schedule clause invented for reach rounding.
- C-8 manhole depths (rim minus lowest invert, out where no in): 7.00, 7.77, 8.95, 10.71, 11.29, 12.08, 13.49, 14.03, 14.68, 15.74 ft. Positive excess sum 22.02 VF; seven exact adder extensions $486.35, $883.65, $1,424.80, $2,390.65, $2,760.55, $3,205.80, $3,931.90.
- 5-foot ID converts to 60 inches. Reclassification removes original 14 × $6,400 once, adds 10 × $8,750 once. Four inlet-only nodes are not manholes.
- Type G with 8-foot opening is specified directly by C-8 Note 4 per SD-305. Published Type A/B/combination options do not match. Keep 12 × $4,850 = $58,200 carry, not nine units.
- Ramp 3.05 pricing removed throughout. Item 3.05 is Type II; plan note does not establish that classification. No matching aggregate-only maintenance-ramp assembly or approved separate price recorded. Item 2.47 includes asphalt absent from plans.
- 2.45 Actual $28,000 retained. All other carries retained once; unmatched work without original carry adds $0. Corrected a newly added generic citation so 2.99 is not represented as a published schedule rate.
- Estimate rows 174–181 other construction inputs: $504,191.75 + $1,037,800 + $1,031,100 + $517,200 + $389,340 + $40,000 + $60,000 = $3,579,631.75.
- Rows 186–189: $350,000 agreed mobilization/bonds/insurance + $150,000 contingency. Estimate Addendum No. 1 note establishes agreed sums and owner-carried 11.02; no default percentages reapplied. Executed underlying professional agreements not independently provided/verified.
- Construction $1,303,717.70 + $3,579,631.75 = $4,883,349.45; plus $500,000 = $5,383,349.45; ceiling to $1,000 under §12.02 = $5,384,000. Exact cents retained for audit.

## Revision pass 2 — document readback and acceptance audit
- Reopened body paragraphs and every table cell; preserved signature, headings, section layout and line-by-line table structure. Exact To/Date strings compared to pristine R1. 20 original correct flag/carry cells checked for verbatim preservation.
- LibreOffice rendered final DOCX locally to `/tmp/Memo_to_Callaway_2026-10-31.pdf`; read extracted text page by page and checked word bounding boxes using PyMuPDF. All text within page bounds; no missing/clipped table text found. Rendering flows to nine landscape pages; long tables continue with repeated headers. Disposition header wraps, but remains legible. No GUI visual inspection claimed.
- Opening, bond table, reconciliation and closing agree. No stale $1,305,829 / $28,895 / $5,386,000 / $15,084 or ramp charges $2,111 / $2,110.76 / 228.19 SY remain. References to 3.05 explain rejection, not additions.

- **c0:** PASS — Opening recommendation and bond table commit to $5,384,000; §12.02 next-$1,000 rounding formula stated.

- **c1:** PASS — $1,303,717.70 exact Section 2 total; Pass A extensions and Pass B issued-estimate corrections agree.

- **c2:** PASS — 2.36 replaces 2.35: 10 EA × $8,750.00 = $87,500; C-8 register lists S-1, S-2, S-4, S-6, S-7, S-8, S-10, S-11, S-12 and S-14. Four inlet-only positions removed; S-15 not counted.

- **c3:** PASS — 2.38: 22.02 VF × $685.00 = $15,083.70. Seven excess-depth entries retained individually: 0.71, 1.29, 2.08, 3.49, 4.03, 4.68, 5.74 VF.

- **c4:** PASS — 2.03: (2,851.00 − 2,850.75) / 0.0025 = 100 LF × $138.00 = $13,800. Existing stub excluded.

- **c5:** PASS — Explicit $58,200 retained in subtotal for unmatched/flagged/referred item 2.30. Original 12-EA allowance counted once; no Type A repricing or depth adder.

- **c6:** PASS — Exact original To line preserved in body: Callaway Land Partners, Garrett Nokes.

- **c7:** PASS — Original six-column line tables and all seven table row counts preserved. Entire Section 2 ledger includes carries, replacement, additions and unpriced ramp; plan and schedule sources beside priced rows. Item 2.99 correctly identified as estimate row 32 with no published counterpart.

- **c8:** PASS — Exact original Date:  10/31/2026 preserved in document body.

- **c9:** PASS — Explicit C-6/C-9 ramp no-match statement; flagged/referred, $0 addition, aggregate-only vs item 2.47 asphalt/base explained. No 3.05 charge remains.

## Missing evidence / limitations
- Standalone SD-305 drawing: not recorded in supplied files; not inspected. Actual available authority is C-8 Storm Drain Design Note 4. No inferred standard details.
- S-15 structure classification, inside diameter and rim/lowest-invert structure record: not recorded; no additional manhole assigned.
- Existing-to-design basin cut takeoff; fence stationing/length; path run; swale geometry; independent CIP junction/headwall quantities: not recorded. Carried quantities and allowances stand pending clarification; basin storage is not excavation.
- Alternate pricing/approval for Type G inlets, aggregate-only ramp and other original no-match flags: not recorded. Original unmatched riprap, field-connection, topsoil, hydroseed, lining, block/geotextile and gate flags preserved. No approval invented.

## Runner/operator trial disposition
Current measured score: 0.326087. R4 score: pending. Disposition: pending actual scoring; no external grader result supplied or claimed. If R4 > 0.326087, merge improved result and proceed. If R4 == 0.326087, close as grading ceiling and open no further round (R1, R3, friend handwritten, R4: four independent same-score attempts). Lower score meets neither condition. Harbor and EC2 not run.
