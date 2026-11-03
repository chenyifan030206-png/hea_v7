"""Same-format A-D source cards and mechanism boundaries, no scientific source changes."""
from core_review import *
import pandas as pd
from PIL import Image

def run():
    views=readcsv(OUT/'ORIGINAL_MICROGRAPH_VIEW_MAP.csv');updated=[]
    scales={'A2-0':('60x','200um'),'A2-1':('500x','20um'),'A2-2':('300x','30um'),'B2-0':('50x','200um'),'B2-1':('500x','20um')}
    for r in views:
        p=Path(r['source_path']);stem=p.stem;b=r['batch'];obs='Prepared contact preview; not every embedded color-channel image individually reviewed';classification='EMBEDDED_EDS_OR_LOGO';mag='';scale='';review='TEXT_AND_OVERVIEW_REVIEW_ONLY'
        if b=='fracture_20260911':
            review='VISUALLY_REVIEWED';mag,scale=scales.get(stem,('',''))
            if stem.startswith(('A2','B2')):classification='FRACTURE_FACE_CANDIDATE';obs='Rough fracture face; high magnification shows dimple-like depressions, ridges and larger cavities; no unique crack origin or original-pore identification'
            elif stem.startswith('C1'):mag='43x';scale='200um';classification='SIDE_FACE_EDGE_NOT_VALID_FRACTURE';obs='Broad relatively flat side/cut face and rough edge; not a representative high-magnification fracture field'
            else:
                k=int(stem.split('-')[1]);mag,scale=('44x','200um') if k<=7 else ('200x','50um');classification='SIDE_FACE_EDGE_NOT_VALID_FRACTURE';obs='Broad smooth side face/edge or machining/etched tracks; not enough to assign fracture mode'
        elif b=='later_20261014':
            review='VISUALLY_REVIEWED'
            if stem.startswith(('CT','DT')):
                classification='FRACTURE_FACE_CANDIDATE_BATCH_MAPPING_PENDING';mag,scale=({'CT-0':('50x','200um'),'CT-1':('200x','50um'),'CT-2':('150x','100um'),'DT-0':('50x','200um'),'DT-1':('200x','50um')}[stem]);obs='CT: ridged/faceted and fine dimple-like regions; DT: abundant dimple-like relief/cavities. File-family-to-tensile-coupon chain not documented here'
            else:
                classification='ETCHED_SECTION_NOT_FRACTURE';obs='Etched cellular/columnar channels, pits and surface relief; dark features not automatically B2, cracks or gas pores'
                k=int(stem.split('-')[1]);mag,scale=({0:('200x','50um'),1:('50x','200um'),2:('200x','50um'),3:('200x','50um'),4:('1kx','10um'),5:('3kx','3um')} .get(k,('','')) if stem.startswith('B2') else ({0:('200x','50um'),1:('50x','200um'),2:('1kx','10um'),3:('3kx','3um')}.get(k,('',''))))
                if stem=='C2-3':mag,scale='3kx','3um'
                if stem=='C2-2':mag,scale='200x','50um'
        elif b=='middle_and_highmag':
            review='VISUALLY_REVIEWED';classification='SECTION_MICROSTRUCTURE'
            if '中间层' in stem:mag='200x';scale='50um';obs='Filename identifies middle layer; cellular/columnar etching contrast; not nanoscale dislocation or phase identity'
            elif stem in ['A1-01','B1-11']:mag='1kx';scale='10um';obs='Cellular/dendritic etched relief; cross-batch and exact depth mapping remains required'
            elif stem in ['A1-02','B1-12']:mag='2kx';scale='5um';obs='Fine cellular etched relief; no direct dislocation/phase observation'
            else:classification='STITCHED_OM_OR_HARDNESS_POSITION_IMAGE';obs='Long stitched optical section; no verified scale/point-value correspondence; cannot substitute for calibrated middle-layer SEM'
        r.update(magnification_visual=mag,scale_bar=scale,review_status=review,view_classification=classification,observed_or_limit=obs);updated.append(r)
    table('ORIGINAL_MICROGRAPH_VIEW_MAP.csv',updated)
    scores=readcsv(OUT/'FIG7_GLOBAL_LOCAL_SHAP_LINKS.csv');tens=LATEX/'exp/拉伸测试（江西）/拉伸/fig/ABCD_new_tensile_summary.csv';td=pd.read_csv(tens)
    table('TENSILE_EXISTING_SUMMARY_WITH_SOURCE.csv',[dict(**r,source_path=tens.relative_to(ROOT).as_posix(),source_sha256=sha(tens)) for r in td.to_dict('records')])
    cards=[];cross=[]
    values={'A':(665.19,1040.35,26.61),'B':(646.16,740.93,.60),'C':(578.10,896.69,8.69),'D':(384.23,717.86,42.83)}
    sem={'A':'20260715-DUAN(1)/20260715-DUAN/A1-09中间层.tif','B':'20260715-DUAN(1)/20260715-DUAN/B1-10中间层.tif','C':'20261014-DUAN/20261014-DUAN/C2-0.tif','D':'20261014-DUAN/20261014-DUAN/D2-0.tif'}
    xrd={r['alloy']:r for r in readcsv(OUT/'XRD_NATIVE_SCAN_CHECK.csv')};hs={r['alloy']:r for r in readcsv(OUT/'HARDNESS_REGISTER_READONLY_CHECK.csv')}
    for sc in scores:
        alloy=sc['alloy'];report=LATEX/f'exp/拉伸测试（江西）/拉伸/{alloy}.is_metal.pdf';sp=LATEX/'exp'/sem[alloy];rp,ut,at=values[alloy];hard=hs.get(alloy,{})
        common=dict(alloy=alloy,upstream_vc=sc['upstream_vc'],candidate_id=sc['candidate_id'],nominal_at_percent=' '.join(e+sc[e] for e in ['Fe','Co','Ni','Cr','Al','Ti']),**{f'T{i}':sc[f'T{i}'] for i in range(1,6)},local_shap='NOT_LOCATED')
        cards.append(dict(**common,middle_SEM_source=sp.relative_to(ROOT).as_posix(),middle_SEM_sha256=sha(sp),middle_position_status='Explicit original middle-layer filename,200x50um' if alloy in 'AB' else 'C2/D2 original section available; precise middle depth/batch to Jiangxi coupon unresolved',xrd_source=xrd[alloy]['path'],xrd_sha256=xrd[alloy]['sha256'],xrd_status='Native file exists; generic sample ID; A/BJuly vs C/DSeptember; C low SNR; no new phase fitting',EDS_status='JulyA1/B1 native reports+4line CSV;OctoberB2/C2/D2 reports; Wt% and channel counts distinct; scan orientation/coupon linkage not inferred',HV_registered_n=hard.get('registered_points','UNVERIFIED'),HV_registered_mean=hard.get('mean','PPT_ONLY '+('399.92' if alloy=='C' else '288.44')),HV_registered_SD=hard.get('sample_sd','NOT_VERIFIED'),HV_fixed10_middle_status='A first10 mean376.770 reproduces PPT arithmetically but spatial trace unresolved' if alloy=='A' else ('B10 registered, spatial point index still not instrument-verified' if alloy=='B' else 'Original10-point values and SD not located; no estimates'),tensile_report=report.relative_to(ROOT).as_posix(),tensile_sha256=sha(report),Rp02_MPa=rp,UTS_MPa=ut,At_percent=at,traceable_tensile_n=1,fracture_source_status='SeptemberA2/B2 candidate fracture faces; not automatically same test coupon' if alloy in 'AB' else 'SeptemberC1/D1 mainly side faces;OctoberCT/DT actual fracture candidates, batch linkage pending',direct_damage_observation='Dimple-like cavities and ridges in A/B/CT/DT; initiation sequence not established',alternative_mechanisms='Chemistry transfer; etch/polish relief; defect population; geometry/alignment; orientation; phase continuity; dislocation-storage variation. No unique causal assignment'))
        cross.append(dict(alloy=alloy,property='Jiangxi tensile',current_definition='Native digital strain1 fracture(standard),engineering report; not old displacement-derived elongation',n=1,Rp02_MPa=rp,UTS_MPa=ut,At_percent=at,engineering_strength_increment_MPa=round(ut-rp,2),source=report.relative_to(ROOT).as_posix(),sha256=sha(report),boundary='UTS-Rp is not d sigma_true/d epsilon_true; repeated mean/max/min rows are not replicates'))
        cross.append(dict(alloy=alloy,property='HV0.2',current_definition='Registered values are not automatically fixed10 spatially matched middle-layer values',n=hard.get('registered_points','UNVERIFIED'),registered_mean=hard.get('mean',''),registered_SD=hard.get('sample_sd',''),PPT_mean={'A':'376.770','B':'472.60','C':'399.92','D':'288.44'}[alloy],source='experimental_feedback_candidate_route_v1_20260720/CURRENT_EXPERIMENTAL_DATA_V1.csv and originalPPT',boundary='A20vs10 subset provenance not closed; C/D raw points and SD unavailable; no points selected to force agreement'))
    table('AD_PRIMARY_EVIDENCE_LEDGER.csv',cards);table('HARDNESS_TENSILE_VERSION_CROSSWALK.csv',cross)
    out('FRACTOGRAPHY_A_B_C_D_REVIEW.md', '''# A–D fracture evidence review

## Equal review standard and actual view map
All23 existing September11 frames in the specified A2/B2/C1/D1 families and all19 October14 TIFs were visually inspected, including scales and high/low magnification. ORIGINAL_MICROGRAPH_VIEW_MAP.csv records each frame, hash, contact sheet and observation. Nine middle/high-magnification/stitched section images were also reviewed. Other EDS contact sheets are preparation previews, not a claim that every pixel/channel was quantitatively interpreted.

**A:** A2-0 is60x/200um whole fracture; A2-1 is500x/20um and A2-2 300x/30um. Many dimple-like depressions, tearing ridges and larger cavities are visible. This supports local ductile microvoid-coalescence morphology, not a measured initiation site, pore population or quantitative fracture-mode fraction.

**B:** B2-0 is50x/200um whole fracture and B2-1 500x/20um. The latter ALSO contains dimple-like relief and large cavities. The low0.60% reported fracture strain therefore does not permit a statement that B is purely cleavage. Constraint, local ductile tearing adjacent to an early macroscopic failure, specimen geometry, pre-existing defects and batch identity remain alternatives. No unique mechanism is selected from two views.

**C:** September C1-0/1/2/3/4/6/7 are43x/200um relatively flat side-face/edge fields. C1-5 is absent, not synthesized. They cannot provide a representative fracture-mode comparison. October CT-0 (50x/200um), CT-1 (200x/50um), CT-2 (150x/100um) are real fracture-face candidates with ridges/faceted areas and fine depression textures. FilenameCT→AlloyC→Jiangxi specimen is plausible but its original coupon registry is not yet matched. Faceted appearance does not independently establish crystallographic cleavage.

**D:** September D1-0…7 are44x/200um side/edge fields; D1-8…10 are200x/50um smooth/track-bearing surfaces, not a valid high-magnification fracture series. October DT-0 (50x/200um) and DT-1 (200x/50um) are fracture-face candidates with abundant dimple-like features and cavities. Their connection to the42.83% Jiangxi test is a traceability gap, not missing experiments.

October B2/C2/D2 etched-section images must not be mixed with same-basename September fracture images. Dark etched channels/pits may reflect selective etching, relief, pull-out or true defects; their origin is not determined by this audit. Large postmortem cavities may also be generated by plastic fracture. No quantitative pore size, porosity, cleavage fraction or crack-path chronology is inferred.

## Verdict
Local strengthening–plastic accommodation–damage localization is a useful **bounded synthesis hypothesis**, not a closed causal proof for all four alloys. Existing results show strong performance contrasts; the current image sets neither isolate B2-driven failure nor rule out specimen/process defects. Do not invent missing views or request new experiments in this task: resolve provenance of already completed measurements first.
''')
    out('EDS_XRD_BOUNDARY.md', '''# EDS/XRD original-source review

## EDS units and view scope
All16 native DOCX reports were read by extracting their original XML; hashes and numerical text are in DOCX_NATIVE_TEXT.csv. Actual maps/scan images in several reports are at package-root `/media`, referenced by absolute DOCX relationships. `word/media` alone contains mostly logos/blank placeholders. The corrected extraction preserves both paths and real overview sheets were visually checked; no original file changed.

July A1-M1/X/X2 and B1-D1/X1/X2 contain carbon-inclusive **Wt%** tables; B1-D1 additionally reports a distinct At% column. A1-X: Fe28.09/Ni29.52Wt%; A1-X2: Fe40.44/Ni21.66Wt%. This is a real between-scan integrated chemistry contrast, not a quantitative transition-width measurement or proof of the layer boundary without the source scan registration. The four native line CSV channels are intensity counts versus distance inum, not concentration at.%. The scan1local/2interface/3interface/4local mapping in the handoff is a provenance proposal that needs image/coupon registration, not a fact derived from filenames alone.

October14 B2-M1/M2/X/X2, C2-M1/X1/X2 and D2-M1/X1/X2 reports exist. This corrects the assumption that C/D have no original EDS. Native rows are Wt%, not nominal atomic compositions. Examples: C2-M1 Fe28.14,Co22.68,Ni20.61,Cr22.64,Al1.49,Ti4.44Wt%; D2-M1 Fe22.65,Co15.84,Ni34.84,Cr23.00,Al1.89,Ti1.78Wt%. No carbon field in those selected normalized six-element tables does not prove zero carbon. Map overlays and local relief do not establish B2/Laves phase identity. High carbon in July EDS also does not identify carbides without independent evidence.

C2-X1 and D2-X1 show broad feature-poor cross-section scan overviews and long profiles; C2-X2/D2-X2 are localized fields. This supports a macro/local distinction. The original overview crops do not retain specimen-wide orientation and depth labels, so middle-layer/transition directions remain tied to the completed experiment's registry rather than inferred from plot orientation.

## XRD source correction
All four nativeUXD files were found and read: A/B inXRD(1)/XRD datedJuly23; C/D inXRD CD/20260923-DUAN datedSeptember23. C/D must NOT continue to be called missing raw scans. All use CuWL1=1.5406Å,40kV40mA,step0.019448deg,10–90deg. Sample headers are generic COMMANDER SampleID. Their filename-to-current-coupon correspondence remains an explicit traceability qualification.

XRD_NATIVE_SCAN_CHECK.csv reports fixed-window maxima and native array ranges, not fitted Bragg phases. C is low contrast (intensity200–997,median323); its strongest raw point near51deg cannot justify an FCC/BCC fraction or absence statement. A/B/D have much higher peaks around43.6–43.8deg but this audit does not identify every overlapping reflection. Existing A/B FCC-dominant interpretation is inherited, not newly refined. The historical~1.97 B/A width ratio was traced to xrd_vc4_vc1_analysis_20260723/XRD_SAMPLE_SUMMARY.csv and six Cu-doublet fit rows; XRD_WIDTH_SOURCE_RECONCILIATION.md provides exact values/hashes. The original report explicitly lacks instrumental-standard correction; no dislocation-density inference or refitting is performed here.

No instrumental broadening standard or quantitative phase refinement is established by this review. Uncorrected FWHM, texture, overlapping peaks, residual strain and size broadening prevent a unique rho interpretation. EDS enrichment plus a dark SEM network is not independent phase identification. No L12 mechanism is reinstated.
''')
    out('SHAP_TO_MECHANISM_EVIDENCE_MAP.md', '''# Model attribution → experimental mechanism map

## Source-ranked facts
The60 existing display rows (10/task) are registered, not recalculated. HV-regression top3: FCC_stabilizer_sum21.3632546, BCC_B2_stabilizer_sum17.2220988, shear-modulus std14.4932254HV contribution. HV-high top3: atomic-radius mean0.0285489, metallic-radius mean0.0282032, metallic-radius std0.0269437. YS-high top3: atomic-radius std0.0294296, atomic-radius mean0.0194176, melting-point std0.0185535. UTS-high top3: atomic-radius std0.0273632,VECmean0.0250852,shear-modulus std0.0199010. EL-good top3: atomic-radius std0.0251882,melting-point std0.0246310,melting-point range0.0233848. Phase aggregate top3:VECmean0.00776468,shear-modulus mean0.00734862,atomic-radius mean0.00711401. See exact source hashes and all rows in the CSV.

The active combined image actually labels(c)UTS-high,(d)YS-high, opposite to its wrapper caption. Do not silently carry the old mapping into interpretation. This audit does not repair the formal figure.

## E1→E2: model proxies to lattice resistance
Size/mismatch/modulus feature families are compatible with random-solute resistance theory (Yin2019; Varvenne2016 metadata/abstract), but weighted elemental-radius dispersion is not measured alloy misfit volume. FCC/BCC stabilizer sums share composition closure and correlate with VEC/radii. Their attribution magnitudes cannot be added as independent physical strengthening terms.

The stored HV-regression530x50 signed array reproduces the displayed10 mean-absolute values to floating precision. Read-only Spearman checks show FCC-sum and its own signed attribution negative(-0.79524), BCC/B2-sum positive(0.78192), shear-modulus std positive(0.92314), size mismatch positive(0.92651), while atomic-radius mean is nearly zero globally(0.04204) despite a visibly nonmonotonic dependence. Correlation is a descriptive association, not a causal marginal derivative. Five other tasks lack located saved signed arrays; their directions are only visual/nonmonotonic, not numerically re-established. No model/explainer run occurred.

## E2→E4: chemistry to rapidly solidified structure
Nominal A–D composition is frozen. A/B original middle-layerSEM and October C2/D2 sections show cellular/dendritic contrast. NativeEDS supplies counts/Wt% with position caveats; it does not establish atom-scale segregation or phase identity. Ren2023 gives a transport mechanism analogy; Guo2025 and Wang2018 supply independent cell-wall/dislocation evidence in different LPBF materials. A–D do not have the corresponding directTEM dislocation-storage measurements.

## E4→E7: local barriers and plastic accommodation
Guo's barriers-plus-dislocation-sources and Gao's measured LUR/HDI illustrate how local strengthening can coexist with sustained plasticity. Neither gives a measured A–D HDI magnitude, source density or strain partition. Our engineeringUTS−Rp increments are not hardening-rate curves. Existing raw engineering curves can support reported stress/strain comparison, not local stress partition without corresponding measurements.

## E7→E8: damage localization
A/B/CT/DT fracture candidates all contain local depression/ridge textures; macroscopic elongation differs strongly. Consequently local plastic fracture morphology and short macroscopic tensile life need not contradict. Do not assign B early failure to a continuousB2 network, original gas porosity, or pure cleavage on current evidence. Chemistry transfer, geometry, surface defects, orientation and phase morphology remain alternatives.

## E9: scores vs actual measured order
Exact frozen T3 ranksD>A>C>B agree with latest reportedAt42.83>26.61>8.69>0.60%. Frozen T2 ranksC>B>A>D whereas measuredUTS ranksA>C>B>D: agreement is partial. B/C are near-domain; A/D out-of-domain. Four single traceable tensile specimens do not prove domain-wide transfer or predictive calibration. No A–D local SHAP was located or generated. Candidate-evaluation temperature context is not recovered from the historical plotting script alone; leave it pending actual frozen prediction-feature record rather than assume room temperature.
''')
    print('Cards4; view annotations',len(updated),flush=True)
if __name__=='__main__':run()
