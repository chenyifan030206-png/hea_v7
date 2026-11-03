
# GitHub exp 完整性与实验图件审查（2026-11-03）

对照的PR31固定提交：bf368c4349c05ac426566841220d8dc249baa5f6。递归列举 manuscript/latex/exp 的9个子树+3个根文件，Git tree均未truncated；Codex本地参照文件为EXPERIMENT_ALL_FILE_INVENTORY.csv（349路径与本地SHA256）。用户已确认实验真实性，不在此处进行真假审核、重测或改值。

## 1. 全路径比较结果

| 项目 | 数量 | 定义 |
| --- | ---: | --- |
| Codex本地审查登记路径 | 349 | 可能包含冗余/衍生拷贝，不等于349次独立实验 |
| GitHub exp blob对象 | 258 | 实际读取的Git tree清单 |
| 同路径存在且字节数相等 | 184 | 仅size相等，尚未与本地SHA256逐个比较 |
| 同路径存在但字节数不相等 | 18 | EDS×12；A/B UXD×4；tensile AB.csv/.doc×2 |
| 登记完整路径在GitHub没有 | 147 | 缺失路径，不是147份独立科学数据丢失 |
| 缺路径但其它远端路径有同basename和bytes | 56 | 仅可能副本，SHA尚未确认 |
| 缺路径且无同basename和bytes远端候选 | 91 | 实际应优先同步核对 |
| 远端Git额外但本地清单没有列出的路径 | 56 | 包括重复September原TIF和照片等 |

本地缺路径申报大小约833.2MiB；无同名同字节数候选的91条约762.8MiB。按文件格式，缺路径含58 TIFF、19 PNG、15 PDF、11 DOCX、9 CSV、5 PSD、5 JPG、5 SVG，及少量UXD/RAW/BRML/ZIP/IS_METAL/ID_METAL等。

科学证据最直接的三组缺项：
- October14 的 B2/C2/D2截面原TIF、CT/DT断口、10份October EDS DOCX：合计目录29路径。
- XRD CD：6份C/D UXD、RAW、BRML。
- 拉伸测试（江西）：27条同批次A–D仪器报告/原始曲线相关数据。
另有raw data 29、拉伸46、多道7条缺路径。图片类型和原始仪器文件的缺项必须在发表之前逐一追溯。

GitHub .gitattributes当前仅为main_elsevier.pdf设置LFS。A1.psd约106.7MB、B1.psd约113.4MB，超过GitHub普通单文件100MB上限；建议按确切路径Git LFS或独立可靠归档，不要更改原始像素和元数据。18个字节数差异不是可以静默覆盖的同一文件：四条EDS CSV在三个冗余路径各比Git大501字节；A/B UXD在两个重复路径各大4170字节；另有AB.csv多6473字节、AB.doc多434字节。两边应保留并以SHA/记录版本对照。

完整逐文件状态见EXP_ALL_349_FILES_REMOTE_STATUS.csv，56个远端额外路径见EXP_GITHUB_56_EXTRA_PATHS.csv。

## 2. 图像类型独立审核

这次除了读Codex文字，也已使用GitHub connector的base64实际打开并检查PR31以下审阅图（并非声称独立打开全部87张原生TIF）：
- middle_and_highmag_01.jpg：July22 A1-01/02（1k/2k倍）、July15 A1-09中间层和B1-10中间层（200倍/50µm）。A/B腐蚀组织形态存在差异，B的深色枝/胞间起伏显著；无法仅由刻蚀对比鉴定B2、缺陷或位错结构。
- fracture_20260911_01.jpg、02.jpg：A2-1（500倍）有密集韧窝样凹陷与撕裂脊；B2-1（500倍）也有韧窝样起伏和较大空穴。B 0.60%低宏观延伸率不能写成纯解理或无局部塑性。September C1图主要是侧表面。
- later_20261014_03.jpg、04.jpg、05.jpg：CT0/1/2是C断口候选（台阶、脊和局部微凹陷），DT0/1是D断口候选（DT1有大量韧窝样凹陷）；C2和D2是截面刻蚀组织，细小坑洞不能自动称为未熔合/先天孔隙。
- EDS_C2-M1_01.jpg、EDS_D2-M1_01.jpg：确认原始EDS DOCX内的元素叠图预览，但一些word/media帧是logo或占位；真正Wt%值与图像需通过正确的原DOCX内部关系和结果表定位，不能从伪彩RGB推出定量相成分。

图像/结果能用于什么：A/B中间层组织与显微硬度比较；十月C/D截面结构候选；July/October不同采集日期必须保留；SeptemberC1/D1侧面不能当断口；A/B高倍局部韧窝不代表整张断面的断裂体积分数或起裂先后。所有图示发表前需回原始分辨率，逐个带上正确倍率与标尺。

## 3. EDS/XRD/硬度/拉伸：数据口径而非真实性

Codex已经在本地确认C/D原始UXD及October EDS真实存在，**只是目前GitHub exp未完整上传**。C衍射信噪较低，不能从原峰简单判断相分数；A/B历史主峰FCC，未校正仪器展宽，B/A峰宽比不能直接换算位错密度。EDS原生DOCX含Wt%及部分At%列，四条线扫描CSV是X-ray counts/距离，与at.%不可混同；跨月的样本身份需要实验编号登记配合使用。

统一十点中间层HV0.2作为论文规则；A十点/旧二十点位置对应、C/D原始十点统计需从已有测点记录追溯，不能用软件猜测或为了获得预期趋势选点。同一江西A–D拉伸各一件，不能混用早期A/B不同版本。不能把UTS−Rp0.2当成真实加工硬化率。

## 4. GitHub上传行动建议

让本地Codex先依据349行清单与Git存储内容计算精确SHA256对应，再区分原始测量文件/规范衍生图/冗余拷贝/临时缓存；优先上传P0 October、C/D XRD、江西测试源，其次原始显微图和固定十点压痕点表；大PSD/ZIP单独LFS或原始只读归档。原先不存在的目标路径新增，不直接覆盖18处版本不同文件。上传到**新的独立Draft PR**，保留其原始字节、mtime及实验来源映射，提交后从远端实际checkout/LFS pull和hash核对。不得合并本文研究PR或正式主分支。
