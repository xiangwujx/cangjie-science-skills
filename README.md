# 仓颉 Skill 库 · 科学思想与自然哲学

以惠威尔《科学思想史》为核心，逐步扩展至自然哲学、康德哲学、数学史与思想语言研究等书目。各书按自身结构蒸馏可执行、可配对的研究 Skill；各批次数量以对应书目索引为准。

- 首轮交付目标：25 个 Skill：12 对互补方法，另有 1 个全书收束性边界 Skill。
- 格式：RIA++（R 原文/转述、I 方法论骨架、A1 原书应用、A2 触发场景、E 执行、B 边界）。
- 原则：章节锚点以 EPUB 目录为准；R 段明确区分中文转述与逐字引文；不把现代理论倒灌为惠威尔原意。

## 文档
- [方法论框架](FRAMEWORK.md)
- [原书结构](BOOKS.md)
- [Skill 索引](SKILL-INDEX.md)
- [溯源审计](audits/source-traceability.md)
- [配对审计](audits/skill-pairing.md)
- [质量审计](audits/quality-audit.md)

## 书目总表

| # | 书目 | Skill 数 | 目录 |
|---|---|---|---|
| 1 | 惠威尔《科学思想史》（归纳科学史） | 25 张 | `skills/cangjie-whewell-*/`（早期扁平布局） |
| 2 | 洛伦兹·奥肯《自然哲学纲要》 | 19 张 | `skills/oken-*/`（早期扁平布局；书目框架在 `books/oken-physiophilosophy/`，尚未单独出卡） |
| 3 | 牛顿《自然哲学的数学原理》 | 14 张 | `books/newton-principia/` |
| legacy | 康德《判断力批判》遗留镜像 | 13 张 + 跨书 4（归档，不计入catalog） | `books/kant-critique-of-judgement/`；唯一维护源见哲学库
| 5 | T. R. 马尔萨斯《人口原理》 | 10 张 | `books/malthus-principle-of-population/` |
| 6 | A. Rebière《数学与数学家：思考与趣闻》 | 15 张 + 跨书 5 | `books/rebiere-mathematics-and-mathematicians/` |
| 7 | M. Moncalm《思想与语言的起源》 | 8 张 | `books/moncalm-origin-thought-speech/` |
| 8 | 萨丕尔《语言：言语研究导论》 | 12 张 | `books/sapir-language-speech/` |
| 9 | 斯宾诺莎《伦理学》 | 17 张 | `books/spinoza-ethics/` |
| 10 | 韦斯特马克《道德观念的起源与演变》 | 16 张 | `books/westermarck-origin-moral-ideas/` |
| 11 | Edgar Saltus《祛魅哲学》 | 12 张 | `books/saltus-philosophy-disenchantment/` |
| 12 | Yoritomo-Tashi《常识及其运用》 | 12 张 | `books/yoritomo-common-sense/` |
| 13 | 柏拉图《理想国》 | 16 张 | `books/plato-republic/` |
| 14 | 柏拉图《法律篇》 | 13 张 | `books/plato-laws/` |
| 15 | 柏拉图《苏格拉底的申辩》 | 15 张 | `books/plato-apology/` |
| 16 | 柏拉图《斐多》 | 17 张 | `books/plato-phaedo/` |
| 17 | 柏拉图《会饮篇》 | 14 张 | `books/plato-symposium/` |
| 18 | 柏拉图《泰阿泰德》 | 13 张 | `books/plato-theaetetus/` |

**旧体例 18 个书目槽位共 278 个 Skill；并入「科学史与科学哲学卷」35 册 247 个 Skill、「自然科学卷」22 册 155 个 Skill 后，全库共 680 个 Skill**（含 `skills/` 与 `books/` 两套布局：惠威尔、奥肯为早期扁平布局，其余书为 `books/<书>/skills/<卡>/`；跨书目卡另计于各书 `cross-book/`）。本表口径按磁盘实文件核对（2026-12-24）。

## 使用
将 `skills/` 下的独立 Skill 目录复制到 WorkBuddy 的 skills 目录。仓库不重新分发整本 EPUB。

## 第二部书目：奥肯《自然哲学纲要》

- [奥肯书目说明](books/oken-physiophilosophy/README.md)
- [理论框架](books/oken-physiophilosophy/FRAMEWORK.md)
- [章节结构](books/oken-physiophilosophy/BOOKS.md)
- [19 个 Skill 索引](books/oken-physiophilosophy/SKILL-INDEX.md)
- [溯源审计](books/oken-physiophilosophy/audits/source-traceability.md)
- [配对审计](books/oken-physiophilosophy/audits/skill-pairing.md)
- [质量审计](books/oken-physiophilosophy/audits/quality-audit.md)

奥肯书目含 19 个 Skill（9 组配对 + 1 个跨全书批判审查），以 oken- 为前缀。
## 第三层：惠威尔—奥肯跨书目方法论

- [跨书目体系说明](cross-book/README.md)
- [两位作者比较](cross-book/COMPARISON.md)
- [统一方法论框架](cross-book/FRAMEWORK.md)
- [8 个跨书目 Skill 索引](cross-book/SKILL-INDEX.md)
- [方法论审计](cross-book/audits/methodology-audit.md)
- [兼容性与不可通约性审计](cross-book/audits/compatibility-audit.md)

第三层不合并两位作者的原有理论，而是建立结构发现、事实确证与理论反思之间的工作接口。


## 第四部书目：康德《判断力批判》

- [康德书目说明](books/kant-critique-of-judgement/README.md)
- [理论框架](books/kant-critique-of-judgement/FRAMEWORK.md)
- [章节结构](books/kant-critique-of-judgement/BOOKS.md)
- [17 个 Skill 索引](books/kant-critique-of-judgement/SKILL-INDEX.md)
- [来源与质量审计](books/kant-critique-of-judgement/audits/source-and-quality-audit.md)

该遗留镜像含 13 个原著 Skill 与 4 个跨书目 Skill，仅作历史归档，不作为科学库活动Skill调用。康德的审美判断、目的论判断与惠威尔、奥肯的理论保持各自边界。


## 第五部书目：A. Rebière《数学与数学家：思考与趣闻》

- [书目说明](books/rebiere-mathematics-and-mathematicians/README.md)
- [理论框架](books/rebiere-mathematics-and-mathematicians/FRAMEWORK.md)
- [原书结构与版本](books/rebiere-mathematics-and-mathematicians/BOOKS.md)
- [15 个原著主题 Skill 索引](books/rebiere-mathematics-and-mathematicians/SKILL-INDEX.md)
- [5 个跨书目 Skill 索引](books/rebiere-mathematics-and-mathematicians/cross-book/SKILL-INDEX.md)
- [来源与质量审计](books/rebiere-mathematics-and-mathematicians/audits/source-and-quality-audit.md)

Rebière 书目是多作者引文与趣闻汇编，不能视为单一作者的数学哲学体系。新建 Skill 均明确区分编者、被引作者、历史材料与当代操作化。


## 第六部书目：M. Moncalm《思想与语言的起源》

- [书目说明](books/moncalm-origin-thought-speech/README.md)
- [理论框架](books/moncalm-origin-thought-speech/FRAMEWORK.md)
- [原书结构](books/moncalm-origin-thought-speech/BOOKS.md)
- [8 个 Skill 索引](books/moncalm-origin-thought-speech/SKILL-INDEX.md)

本批次以思想—语言关系、认知环节、比较认知、史前推论、语言历史、神话隐喻、认识范畴与术语精确性为主题，包含 4 组配对 Skill。

## 第七部书目：T. R. 马尔萨斯《人口原理》（1798年第一版）

- [书目说明](books/malthus-principle-of-population/README.md)
- [理论框架](books/malthus-principle-of-population/FRAMEWORK.md)
- [章节结构](books/malthus-principle-of-population/BOOKS.md)
- [10 个原著主题 Skill 索引](books/malthus-principle-of-population/SKILL-INDEX.md)
- [来源与质量审计](books/malthus-principle-of-population/audits/source-and-quality-audit.md)

本批次以1798年初版为界，蒸馏10个原著主题 Skill，组成5组配对能力。


## 第八部书目：Yoritomo-Tashi《常识及其运用》

- [书目说明](books/yoritomo-common-sense/README.md)
- [理论框架](books/yoritomo-common-sense/FRAMEWORK.md)
- [原书结构](books/yoritomo-common-sense/BOOKS.md)
- [12 个原著主题 Skill 索引](books/yoritomo-common-sense/SKILL-INDEX.md)
- [来源与质量审计](books/yoritomo-common-sense/audits/quality-audit.md)

本批次以用户上传的 *Common Sense, How to Exercise It* 英文 EPUB 为依据，提炼12个主题 Skill、6组配对能力；对作者归属、寓言材料和规范性判断设置来源边界。


## 第九部书目：Edgar Saltus《祛魅哲学》（1885）

- [书目说明](books/saltus-philosophy-disenchantment/README.md)
- [理论框架](books/saltus-philosophy-disenchantment/FRAMEWORK.md)
- [原书结构](books/saltus-philosophy-disenchantment/BOOKS.md)
- [12个主题 Skill 索引](books/saltus-philosophy-disenchantment/SKILL-INDEX.md)
- [来源与质量审计](books/saltus-philosophy-disenchantment/audits/quality-audit.md)

本批次以用户上传的英文 EPUB 为依据，提炼12个主题 Skill、6组配对能力；明确区分萨尔图斯的二手介绍、叔本华/哈特曼的理论主张及当代分析操作化。


## 第十部书目：Isaac Newton《自然哲学的数学原理》

- [书目说明](books/newton-principia/README.md)
- [理论框架](books/newton-principia/FRAMEWORK.md)
- [原书结构与版本](books/newton-principia/BOOKS.md)
- [14 个主题 Skill 索引](books/newton-principia/SKILL-INDEX.md)
- [来源与质量审计](books/newton-principia/audits/quality-audit.md)

本批次依据用户上传的拉丁文 EPUB，提炼14个主题 Skill、7组配对能力；严格区分数学证明、经验支持、模型理想化与形而上学推论。


## 四作者跨书目研究：牛顿—惠威尔—康德—奥肯

- [四作者方法论比较](cross-book/four-author/COMPARISON.md)
- [四作者研究框架](cross-book/four-author/FRAMEWORK.md)
- [相关 Skills 调用索引](cross-book/four-author/SKILL-MAP.md)

本层比较结构发现、判断审查、概念与证据确证、数学建模与演绎四种能力；保留四位作者的理论差异，不将其合并为单一哲学体系。


## 第十一部书目：Edward Sapir《语言：言语研究导论》

- [书目说明](books/sapir-language-speech/README.md)
- [理论框架](books/sapir-language-speech/FRAMEWORK.md)
- [原书结构](books/sapir-language-speech/BOOKS.md)
- [12 个主题 Skill 索引](books/sapir-language-speech/SKILL-INDEX.md)
- [来源与质量审计](books/sapir-language-speech/audits/source-and-quality-audit.md)

本批次依据用户上传的1921年英文 EPUB，提炼14个原著主题 Skill、6组配对能力，并设1个收束性执行审计 Skill；重点覆盖语言的社会符号属性、语言与思维、语音语法结构、语言类型、历史漂移、语音规律、接触借用、语言与文化及文学。明确标注时代语境，避免强语言决定论和种族本质主义。


## 新增书目：韦斯特马克《道德观念的起源与演变》

- [书目目录](books/westermarck-origin-moral-ideas/README.md)
- [理论框架](books/westermarck-origin-moral-ideas/FRAMEWORK.md)
- [原书结构与版本说明](books/westermarck-origin-moral-ideas/BOOKS.md)
- [16 个 Skill 索引](books/westermarck-origin-moral-ideas/SKILL-INDEX.md)
- [来源与质量审计](books/westermarck-origin-moral-ideas/audits/source-and-quality-audit.md)

本批次围绕道德情感、道德概念、习俗法律、责任归属、跨文化比较、利他情感、财产诚信、家庭性规范和宗教道德等主题，提炼16个原著主题 Skill。特别区分道德发生学、社会历史解释与规范正当性。


## 新增书目：柏拉图《理想国》

- [书目目录](books/plato-republic/README.md)
- [理论框架](books/plato-republic/FRAMEWORK.md)
- [原书结构与版本说明](books/plato-republic/BOOKS.md)
- [16 个 Skill 索引](books/plato-republic/SKILL-INDEX.md)
- [来源与质量审计](books/plato-republic/audits/source-and-quality-audit.md)

本批次依据用户上传的 Benjamin Jowett 英译 EPUB 正文十卷，提炼16个主题 Skill、8组配对能力，覆盖正义、城邦与灵魂、教育、知识、善的理念、洞穴寓言、政体演变、幸福、艺术与责任。严格区分柏拉图对话正文、译者导论、思想实验与经验事实。


## 新增书目：柏拉图《法律篇》

- [书目目录](books/plato-laws/README.md)
- [理论框架](books/plato-laws/FRAMEWORK.md)
- [15 个 Skill 索引](books/plato-laws/SKILL-INDEX.md)
- [来源与质量审计](books/plato-laws/audits/source-and-quality-audit.md)

本批次依据 Benjamin Jowett 英译本十二卷正文，提炼14个原著主题 Skill、6组配对能力，并设1个收束性执行审计 Skill，覆盖立法目的、德性、政体、财产、权力配置、教育、刑罚、宗教、民事规则和法律执行监督。


## 新增书目：柏拉图《泰阿泰德》

- [书目目录](books/plato-theaetetus/README.md)
- [理论框架](books/plato-theaetetus/FRAMEWORK.md)
- [原书信息](books/plato-theaetetus/BOOKS.md)
- [12 个 Skill 索引](books/plato-theaetetus/SKILL-INDEX.md)
- [来源与质量审计](books/plato-theaetetus/audits/source-and-quality-audit.md)

本批次依据 Benjamin Jowett 英译本对话正文，提炼14个原著主题 Skill、6组配对能力，并设1个收束性 aporia 审计 Skill，围绕知识的三种候选定义展开：感知、真判断、真判断加 logos。对话结尾未确立最终定义，保留 aporia。


## 新增书目：柏拉图《会饮篇》

- [书目目录](books/plato-symposium/README.md)
- [理论框架](books/plato-symposium/FRAMEWORK.md)
- [原书信息](books/plato-symposium/BOOKS.md)
- [14个 Skill 索引](books/plato-symposium/SKILL-INDEX.md)
- [来源与质量审计](books/plato-symposium/audits/source-and-quality-audit.md)

依据 Benjamin Jowett 英译本对话正文，提炼14个原著主题 Skill。核心研究线索为爱欲如何由匮乏出发，指向美、善、生成、不朽与智慧。


## 新增书目：柏拉图《苏格拉底的申辩》

- [书目目录](books/plato-apology/README.md)
- [理论框架](books/plato-apology/FRAMEWORK.md)
- [原书信息与结构](books/plato-apology/BOOKS.md)
- [15 个 Skill 索引](books/plato-apology/SKILL-INDEX.md)
- [来源与质量审计](books/plato-apology/audits/source-and-quality-audit.md)

本批次依据 F. A. Wolf 编校的1812年拉丁文版（Project Gutenberg #51139）提炼15个主题 Skill，包括7组配对能力及1个收束性问责 Skill。明确区分拉丁译文正文、英文编者导言/逻辑分析与现代操作化。


## 新增书目：柏拉图《斐多》

- [书目目录](books/plato-phaedo/README.md)
- [理论框架](books/plato-phaedo/FRAMEWORK.md)
- [原书信息与结构](books/plato-phaedo/BOOKS.md)
- [17 个 Skill 索引](books/plato-phaedo/SKILL-INDEX.md)
- [来源与质量审计](books/plato-phaedo/audits/source-and-quality-audit.md)

依据 Benjamin Jowett 英译本 *Phaedo*（Project Gutenberg #1658），提炼17个原著主题 Skill，组成8组配对能力并设1个收束性实践审计 Skill，覆盖哲学与死亡、灵魂论证、回忆说、反对意见、因果与理念、假设法、神话及临终实践。

## 新增书目：斯宾诺莎《伦理学》

- [书目说明](books/spinoza-ethics/README.md)
- [理论框架](books/spinoza-ethics/FRAMEWORK.md)
- [原书结构与版本说明](books/spinoza-ethics/BOOKS.md)
- [17 个主题 Skill 索引](books/spinoza-ethics/SKILL-INDEX.md)
- [来源与质量审计](books/spinoza-ethics/audits/source-and-quality-audit.md)

本批次依据 Project Gutenberg #15497 的荷兰文译本（Nico van Suchtelen 译、导、注）提炼17个主题 Skill，组成8组配对能力并设1个全书结构审计 Skill。严格区分《伦理学》五部分正文、《知性改进论》引论性译文与译者前言；中文内容为依据荷兰文译文的概念性转述，不冒充拉丁文原文校勘。

## 科学史与科学哲学卷（新增 35 册）

以「名著简牍·科学史与科学哲学」解析稿为底本（同名 .md/.docx 取 .md），按一册一书蒸馏；卡片格式沿用 RIA++，目录与规模见下表。

| # | 书目 | 状态 | 目录 |
|---|---|---|---|
| 001 | I.伯纳德·科恩《新物理学的诞生》 | 已蒸馏 7 张 | `books/p001-xinwulixuededansheng/` |
| 002 | 乔治·萨顿《科学史导论》 | 已蒸馏 7 张 | `books/p002-kexueshidaolun/` |
| 003 | 亚历山大·柯瓦雷《从封闭世界到无限宇宙》 | 已蒸馏 7 张 | `books/p003-congfengbishijiedaowuxia/` |
| 004 | 亚里士多德《物理学》 | 已蒸馏 8 张（补锚点卡） | `books/p004-wulixue/` |
| 005 | 伊姆雷·拉卡托斯《科学研究纲领方法论》 | 已蒸馏 7 张 | `books/p005-kexueyanjiuganglingfangf/` |
| 006 | 伊恩·哈金《表征与干预》 | 已蒸馏 7 张 | `books/p006-biaozhengyuganyu/` |
| 007 | 伽利略·伽利雷《关于两门新科学的对话》 | 已蒸馏 7 张 | `books/p007-guanyuliangmenxinkexuede/` |
| 008 | 保罗·费耶阿本德《反对方法》 | 已蒸馏 7 张 | `books/p008-fanduifangfa/` |
| 009 | 卡尔·古斯塔夫·亨普尔《自然科学的哲学》 | 已蒸馏 7 张 | `books/p009-zirankexuedezhexue/` |
| 010 | 卡尔·波普尔《科学发现的逻辑》 | 已蒸馏 7 张 | `books/p010-kexuefaxiandeluoji/` |
| 011 | 史蒂文·温伯格《最初三分钟》 | 已蒸馏 8 张（补锚点卡） | `books/p011-zuichusanfenzhong/` |
| 012 | 吴国盛《科学的历程》 | 已蒸馏 7 张 | `books/p012-kexuedelicheng/` |
| 013 | 大卫·克里斯蒂安《时间地图》 | 已蒸馏 7 张 | `books/p013-shijianditu/` |
| 014 | 大卫·萨尔斯堡《女士品茶》 | 已蒸馏 7 张 | `books/p014-nvshipincha/` |
| 015 | 威廉·惠威尔《科学思想史》 | 已蒸馏 7 张 | `books/p015-kexuesixiangshi/` |
| 016 | 安德鲁·埃德 莱斯利·科马克《科学通史：从哲学到功用》 | 已蒸馏 7 张 | `books/p016-kexuetongshicongzhexued/` |
| 017 | 巴斯·C·范·弗拉森《科学的形象》 | 已蒸馏 7 张 | `books/p017-kexuedexingxiang/` |
| 018 | 弗朗西斯·培根《学术的伟大复兴》 | 已蒸馏 7 张 | `books/p018-xueshudeweidafuxing/` |
| 019 | 弗朗西斯·培根《新工具》 | 已蒸馏 7 张 | `books/p019-xingongju/` |
| 020 | 恩斯特·迈尔《生物学哲学》 | 已蒸馏 7 张 | `books/p020-shengwuxuezhexue/` |
| 021 | 恩斯特·马赫《感觉的分析》 | 已蒸馏 7 张 | `books/p021-ganjuedefenxi/` |
| 022 | 托马斯·塞缪尔·库恩《哥白尼革命》 | 已蒸馏 7 张 | `books/p022-gebainigeming/` |
| 023 | 托马斯·塞缪尔·库恩《科学革命的结构》 | 已蒸馏 7 张 | `books/p023-kexuegemingdejiegou/` |
| 024 | 拉里·劳丹《进步及其问题》 | 已蒸馏 7 张 | `books/p024-jinbujiqiwenti/` |
| 025 | 昂利·彭加勒《科学与假设》 | 已蒸馏 7 张 | `books/p025-kexueyujiashe/` |
| 026 | 普雷斯顿·詹姆斯《地理学思想史》 | 已蒸馏 7 张 | `books/p026-dilixuesixiangshi/` |
| 027 | 李约瑟《中国科学技术史》 | 已蒸馏 7 张 | `books/p027-zhongguokexuejishushi/` |
| 028 | 查尔斯·吉利斯皮《创世记与地质学》 | 已蒸馏 7 张 | `books/p028-chuangshijiyudizhixue/` |
| 029 | 梁启超《中国近三百年学术史》 | 已蒸馏 7 张 | `books/p029-zhongguojinsanbainianxue/` |
| 030 | 汪诘《星空的琴弦：天文学史话》 | 已蒸馏 7 张 | `books/p030-xingkongdeqinxiantianwe/` |
| 031 | 贝尔纳《科学的社会功能》 | 已蒸馏 7 张 | `books/p031-kexuedeshehuigongneng/` |
| 032 | 迈克尔·波兰尼《个人知识》 | 已蒸馏 7 张 | `books/p032-gerenzhishi/` |
| 033 | 阿尔弗雷德·诺思·怀特海《科学与近代世界》 | 已蒸馏 7 张 | `books/p033-kexueyujindaishijie/` |
| 034 | 阿诺德·佩西、白馥兰《世界文明中的技术》 | 已蒸馏 7 张 | `books/p034-shijiewenmingzhongdejish/` |
| 035 | 马克斯·雅默《量子力学的哲学》 | 已蒸馏 7 张 | `books/p035-liangzilixuedezhexue/` |

## 自然科学卷（新增 22 册）

以「名著简牍·自然科学」解析稿为底本（同名 .md/.docx 取 .md），按一册一书蒸馏；卡片格式沿用 RIA++，目录与规模见下表。旧体例已收《自然哲学之数学原理》《自然哲学纲要》二种，本卷不重复蒸馏。

| # | 书目 | 状态 | 目录 |
|---|---|---|---|
| 036 | 卡尔·萨根《宇宙》 | 已蒸馏 7 张 | `books/p036-yuzhou/` |
| 037 | 史蒂文·温伯格《量子场论》 | 已蒸馏 7 张 | `books/p037-liangzichanglun/` |
| 038 | 史蒂芬·霍金《时间简史》 | 已蒸馏 7 张 | `books/p038-shijianjianshi/` |
| 039 | 埃尔温·薛定谔《生命是什么》 | 已蒸馏 7 张 | `books/p039-shengmingshishenme/` |
| 040 | 安托万·洛朗·德·拉瓦锡《化学基础论》 | 已蒸馏 7 张 | `books/p040-huaxuejichulun/` |
| 041 | 恩斯特·迈尔《生物学思想发展的历史》 | 已蒸馏 7 张 | `books/p041-shengwuxuesixiangfazhand/` |
| 042 | 悉达多·穆克吉《基因传》 | 已蒸馏 7 张 | `books/p042-jiyinchuan/` |
| 043 | 斯蒂芬·杰·古尔德《奇妙的生命》 | 已蒸馏 7 张 | `books/p043-qimiaodeshengming/` |
| 044 | 查尔斯·达尔文《物种起源》 | 已蒸馏 7 张 | `books/p044-wuzhongqiyuan/` |
| 045 | 爱因斯坦等《物理学的进化》 | 已蒸馏 7 张 | `books/p045-wulixuedejinhua/` |
| 046 | 理查德·福提《生命简史》 | 已蒸馏 7 张 | `books/p046-shengmingjianshi/` |
| 047 | 理查德·费曼《物理学讲义》 | 已蒸馏 7 张 | `books/p047-wulixuejiangyi/` |
| 048 | 理查德·费曼《物理定律的本性》 | 已蒸馏 7 张 | `books/p048-wulidinglvdebenxing/` |
| 049 | 理查德·费曼《费曼物理学讲义补编》 | 已蒸馏 7 张 | `books/p049-feimanwulixuejiangyibubi/` |
| 050 | 理查德·费曼《费曼讲物理：入门》 | 已蒸馏 7 张 | `books/p050-feimanjiangwulirumen/` |
| 051 | 理查德·道金斯《自私的基因》 | 已蒸馏 8 张 | `books/p051-zisidejiyin/` |
| 052 | 约翰·道尔顿《化学哲学新体系》 | 已蒸馏 7 张 | `books/p052-huaxuezhexuexintixi/` |
| 053 | 艾萨克·阿西莫夫《宇宙》 | 已蒸馏 7 张 | `books/p053-yuzhou/` |
| 054 | 莫汉·马修、克里斯托弗·斯蒂芬斯《爱思唯尔科学哲学手册·生物学哲学》 | 已蒸馏 7 张 | `books/p054-aisiweierkexuezhexueshou/` |
| 055 | 詹姆斯·D·沃森《双螺旋》 | 已蒸馏 7 张 | `books/p055-shuangluoxuan/` |
| 056 | 詹姆斯·里迪克·柏廷顿《化学简史》 | 已蒸馏 7 张 | `books/p056-huaxuejianshi/` |
| 057 | 默里·盖尔曼《夸克与美洲豹》 | 已蒸馏 7 张 | `books/p057-kuakeyumeizhoubao/` |

## 地球科学与环境科学卷（新增 17 册）

以「名著简牍·地球科学与环境科学」解析稿为底本（同名 .md/.docx 取 .md），按一册一书蒸馏；卡片格式沿用 RIA++，目录与规模见下表。

| # | 书目 | 状态 | 目录 |
|---|---|---|---|
| 058 | 伊曼努尔·康德《自然地理学》 | 已蒸馏 8 张 | `books/p058-zirandilixue/` |
| 059 | 大卫·哈维《地理学中的解释》 | 已蒸馏 9 张 | `books/p059-dilixuezhongdejieshi/` |
| 060 | 威廉·坎宁安、玛丽·坎宁安《环境科学：全球关注》 | 已蒸馏 8 张 | `books/p060-huanjingkexuequanqiuguanzhu/` |
| 061 | 威廉·鲁迪曼《地球的气候：过去与未来》 | 已蒸馏 8 张 | `books/p061-diqiudeqihouguoquyuweilai/` |
| 062 | 尤金·奥杜姆等《生态学基础》 | 已蒸馏 8 张 | `books/p062-shengtaixuejichu/` |
| 063 | 弗兰克·普雷斯等《了解地球》 | 已蒸馏 8 张 | `books/p063-liaojiediqiu/` |
| 064 | 斯图尔特·查平等《陆地生态系统生态学原理》 | 已蒸馏 8 张 | `books/p064-ludishengtaixitongshengtaixueyuanli/` |
| 065 | 爱德华·凯勒《环境地质学》 | 已蒸馏 8 张 | `books/p065-huanjingdizhixue/` |
| 066 | 爱德华·塔贝克等《地球科学》 | 已蒸馏 7 张 | `books/p066-diqiukexue/` |
| 067 | 理查德·哈特向《地理学性质的透视》 | 已蒸馏 8 张 | `books/p067-dilixuexingzhiditoushi/` |
| 068 | 琳恩·塔利等《描述物理海洋学：导论》 | 已蒸馏 8 张 | `books/p068-miaoshuwulihaiyangxuedaolun/` |
| 069 | 约翰·华莱士等《大气科学：导论》 | 已蒸馏 8 张 | `books/p069-daqikexuedaolun/` |
| 070 | 美国国家研究院《重新发现地理学》 | 已蒸馏 8 张 | `books/p070-chongxinfaxiandilixue/` |
| 071 | 蕾切尔·卡森《寂静的春天》 | 已蒸馏 8 张 | `books/p071-jijingdechuntian/` |
| 072 | 詹姆斯·洛夫洛克《盖娅：地球生命的新视野》 | 已蒸馏 8 张 | `books/p072-gaiyadiqiushengmingdexinshi/` |
| 073 | 迈克尔·贝贡等《生态学：个体、种群和群落》 | 已蒸馏 8 张 | `books/p073-shengtaixuegetizhongqunhequnluo/` |
| 074 | 阿德里安·吉尔《大气—海洋动力学》 | 已结案 13 张（证据范围与原著核验限制见书目说明） | `books/p074-daqihaiyangdonglixue/` |


### 本卷规模与本库口径（2026-12-24 收尾）

- 本卷 17 册，141 张卡：p058 康德 8、p059 哈维 9、p060 坎宁安 8、p061 鲁迪曼 8、p062 奥杜姆 8、p063 普雷斯 8、p064 查平等 8、p065 凯勒 8、p066 塔贝克 7、p067 哈特向 8、p068 塔利 8、p069 华莱士 8、p070 NRC 8、p071 卡森 8、p072 洛夫洛克 8、p073 贝贡 8、p074 吉尔 13。
- 库内两种口径须分清：`tools/catalog.json` 现 **74 条**（p001–p074，含科学史与科学哲学卷 35、自然科学卷 22、本卷 17）；`books/` 下实有 **91 个册目录**，多出的 17 个为早期 legacy 目录（kant-critique-of-judgement、plato-republic 等），不属任何卷、不计入 catalog。
- 卡片总数以 `books/**/SKILL.md` 计为 **769 张**（catalog 74 册 543 张 + legacy 17 册 226 张）。
- 本卷十册为多版次教材，不锁版次、锚点只到「章—主题—概念」；七册为原著／报告，按版本基准段报底本年份。量值一律加「约」。方法纪律见 [FRAMEWORK.md](FRAMEWORK.md) 末节。
