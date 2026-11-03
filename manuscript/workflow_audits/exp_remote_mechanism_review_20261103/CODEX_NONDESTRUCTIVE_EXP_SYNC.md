
# Codex 下一步：非破坏性补齐exp远端原始实验数据（单独Draft PR）

本任务仅用于把本地已经审查完成、用户已经确认真实性的真实实验文件同步到可追溯的GitHub仓库中；**不开展任何新实验、数据质量质疑、数值重算、科学图像修改、结果重训、写作或主稿合并**。

## 输入

- PR31 bf368c4349c05ac426566841220d8dc249baa5f6。
- 本目录EXP_ALL_349_FILES_REMOTE_STATUS.csv：349行中184同路径同size、18同路径size不同、56缺路径但存在同名同size候选、91缺路径无此种候选。
- 本目录EXP_GITHUB_56_EXTRA_PATHS.csv，EXP_COMPLETENESS_IMAGE_AUDIT.md。
- PR31原始本地登记EXPERIMENT_ALL_FILE_INVENTORY.csv、SOURCE_TRACE_MAP.csv、DOCX_NATIVE_TEXT.csv及349份本地实验资料。

## 执行

1. 确认最新本地源目录（通常 C:/Users/user/Desktop/科研小论文/hea_v7/manuscript/latex/exp）与Git当前commit、工作树状态；先完整备份。不可reset --hard、clean -fd、force push或覆盖已经批准的正式章节。
2. 对349行本地路径和PR31远端258 blob建立本地SHA256与Git导出字节SHA256的交叉表，不能把Git SHA-1当成文件内容SHA256。56条同名同size**必须对比完整SHA256**才可确认为重复拷贝，18个size不同路径须保存两版原数据和取源时间后判定是纯格式还是另一份原始采集。
3. 优先将P0原始文件逐字节同步至新数据分支：October14 B2/C2/D2原生截面和CT/DT断口TIF、October十份EDS DOCX，C/D XRD CD的UXD/RAW/BRML，江西四组正式PDF和IS_METAL/ID_METAL源文件及必要结果目录。每个文件保留原名、取样日期、相机/仪器元信息、源SHA256。不能用审计contact_sheets JPEG取代原TIF。
4. 第二顺位为缺失的多道拼接源图、原本拉伸/断口及已存在的十点HV测点原记录；A1/B1的>100MB PSD以及约99MB ZIP需由特定路径 Git LFS（或另行明确的只读材料归档）接管。GitHub当前.gitattributes只为main_elsevier.pdf开LFS，不可直接用普通Git强推超100MB文件。上传完成需从远端新克隆/checkout并执行git lfs pull，验证目标原始字节SHA256和必要目录结构。
5. 绝不把临时锁文件(~$开头)、冗余手机截图、重复原始打包ZIP当作核心科学资料缺失而阻断正文；但清单中全部文件的处理状态必须明确：raw_sync / same_sha_alias / version_conflict / archival_optional / temp_exclude。
6. 本轮图片审核只做目录与样件对应、原始尺度/格式保留。不得裁剪美化原生SEM/EDS/XRD图、不用伪造缺点或新曲线补齐目录。完成后生成EXP_REMOTE_COMPLETE_BY_HASH.csv、EXP_ORIGINAL_FIGURE_SAMPLE_MAP.csv、EXP_MISSING_OR_RESTRICTED.csv和PROTECTED_SHA256.csv。
7. 单独新分支push及未合并Draft PR；不修改正式TeX/Bib、Fig4–9/SHAP/模型、冻结候选或先前PR，完成后汇报远端实际文件数、成功同步的**独立哈希**数量、仍缺哪些及每个原始文件的对应链接。不要将本审计PR作为实数据同步PR。

只执行本地已有数据的文件管理；无须用户追加实测或重复实验。
