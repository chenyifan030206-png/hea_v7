# Full PDF visual QA

All20physical pages in each accepted PDF were rendered by Poppler115dpi and inspected in five4-page contact sheets; affected page10/11 and original Figure4 image were also opened individually. PNGs retained in pdf_formal/ and pdf_remote/. Distinct version labels are intentional.

| Item | Before formal | After formal | After exact PR |
|---|---:|---:|---:|
| 3.4 Table3 reference weights |9|9|9|
| 3.5 Table4 compositions |9|9|9|
| Section4.1 first mention |10|10|10|
| Figure4 composite/caption |11|11|11|
| Figure5 |12|12|12|
| Figure6 |13|13|13|
| Entire PDF |21|20|20|

Table3/4 numbering and locations remain correct; Table4 stays normal-size single-column and on its introductory paragraph page. Their source content/layout is byte-identical to each baseline. Figure5/6 images/captions and source bytes unchanged,automatic references resolve. Figure4 uses the existing full-width figure*; panelsa,b,c and caption remain complete,uncropped and not overlapped. Panelb thresholds586/1170/1344/27.5 and panelc source prevalence checked. Figure4a legend has five groups for six tasks; EL green legend lacks its true task distribution due the source-script bug,not a new renderer issue. Ratio axes are log1p and caption does not spell out that transformation: proposed clarification only after authorized data repair. English small labels are inspectable in original image; do not call them enlarged or redrawn.

**Unresolved layout:** Section4.2 starts page10 right column before Figure4 on11,so Figure4 remains inside4.2 reading flow. It is one page from first mention,not distant or missing. In isolated FloatBarrier trial,4.2 moves to page11 below Figure4 but page10 right column is mostly empty and PDF grows to21pages. Trial actual PNGs and location JSON retained. Rejected to avoid severe blank space and preserve exact author text; no production barrier,newpage,negativevspace,font shrink or figure alteration inserted. This criterion is NOT marked passed. Need author decision if strict section-contained placement outweighs the blank column.

Section4.1 Chinese text displays correctly with no math/character loss; ends at page10 right-top,followed on the same page/column by4.2 naturally. No new blank page. Front-matter physical pages1/2 retain pre-existing Graphical Abstract/Highlights placeholders and large unfilled areas. Results4.5-4.7 and conclusion placeholders persist outside scope. Historical seven-VC/coherent-mechanism text in protected4.3/4.4 and the older original-repository Intro/S2 remains a known full-manuscript consistency issue,not silently rewritten here. Reference numbers differ between the two source versions; consult both explicit citation CSVs. Formal ascending-order exceptions[31,22]/[32,21] preserve approved author ordering and are proposed,not silently rearranged.
