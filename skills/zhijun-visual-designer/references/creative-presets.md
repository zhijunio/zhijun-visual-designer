# 创意预设、推荐与兼容性

预设是可选的艺术指导快捷方式，不是场景，不限制比例、数量、文案、主体或排版。用户指定风格或基调时优先采用，不强制选择预设。预设名称与视觉风格 ID 分开解析；不认识的名称可按自然语言解释。先读相关 [风格索引](styles/index.md) 和对应家族；按需结合 [场景索引](scenarios/index.md)。

## 自动推荐

1. 识别表达目的、受众、内容类型、使用环境及文字/数据密度；区分用户明确要求与可推断默认值。
2. 按下表选一个可执行方向，从索引读取实际风格定义；若不匹配则选择其他内置或自定义风格。不把题材当作强制风格；用户已指定时跳过推荐。
3. 选择与内容相符的基调，在风格辨识特征内调整光影、材质等；配色按 [独立配色库](palettes.md) 解析，未指定时不以预设推荐覆盖默认品牌蓝白。根据兼容性规则消解冲突，再根据实际画布选择布局。
4. 用户要推荐或探索时，给首选及必要的 1–2 个差异化备选，解释适配理由和代价；用户要成品时直接执行首选，仅在无法合理决定的关键歧义时询问。

| 信号（非限制条件） | 可优先选择的风格 ID | 推荐基调 | 取舍 |
|---|---|---|---|
| 抽象哲理、认知冲突 | `philosophical-engraving` / `minimalist-editorial` | solemn / neutral | 图像隐喻 vs. 概念清晰 |
| 励志、行动、突破 | `cinematic-anime` / `epic-monochrome` | passionate / epic | 强动态 vs. 宏大尺度 |
| 健康生活、家居、女性生活方式 | `lifestyle-editorial` / `vintage-watercolor` | healing / warm | 自然摄影 vs. 温润手绘；不默认性别或平台 |
| 复杂技术、系统原理、方法论 | `engineering-blueprint` / `minimalist-editorial` | professional / neutral | 结构表达优先，精确逻辑使用图形渲染 |
| 科技品牌、创新产品 | `neon-futurism` / `premium-still-life` | futuristic / professional | 科技氛围 vs. 产品质感，保留真实外观 |
| 角色叙事、AI科普、教程漫画 | `educational-manga` / `healing-picturebook` | warm / neutral | 以角色动作与道具展示知识；不强制四格、默认品牌色和角色仍独立 |
| 教育、儿童故事 | `healing-picturebook` / `flat-vector` | warm / energetic | 叙事感 vs. 易辨识图形 |
| 历史文化、古典叙事 | `classical-oil` / `chinese-ink-wash` | vintage / poetic | 尊重时代及文化语境 |
| 商业报告、专业信息 | `consulting-editorial` / `swiss-typography` | professional / neutral | 信息清晰优先，不添加假数据 |
| 高端商品、时尚传播 | `premium-still-life` / `fashion-editorial` | luxurious / neutral | 真实商品结构优先，避免过度装饰 |
| 幽默、对比、行为差异 | `satirical-comic` / `high-contrast-infographic` | humorous / energetic | 漫画反差 vs. 信息对比 |
| 自然风景、壁纸、治愈故事 | `romantic-fantasy-anime` / `impressionism` | poetic / healing | 按画布保留环境和安全区 |
| 阅读、怀旧与人文叙事 | `book-photography` / `vintage-paper-collage` | warm / vintage | 不捏造书页、出处或史料 |

## 创意组合预设

下表的参数为默认建议。应用时仅加载当前预设引用的风格文件和必要场景；用户显式参数覆盖预设，未指定的布局、用途、比例、分辨率、文字策略均由任务决定。

| 预设 ID | 中文名 | 主风格 ID | 基调 | 特有表现规则 |
|---|---|---|---|---|
| `eastern-poetry` | 东方诗意 | `chinese-ink-wash` | `poetic` | 墨色层次、虚实与空间留白，避免无关书法印章 |
| `philosophical-awakening` | 哲学觉醒 | `philosophical-engraving` | `solemn` | 一个核心象征物、精密排线、思想反差 |
| `philosophical-epic` | 史诗成长 | `epic-monochrome` | `epic` | 尺度反差、黑白光域、人物可作为尺度参照而非必需 |
| `heroic-growth` | 热血成长 | `cinematic-anime` | `passionate` | 动作与光影传递决心，不堆砌特效 |
| `cozy-living` | 治愈生活 | `lifestyle-editorial` | `healing` | 柔和自然光、触感材质、生活化细节 |
| `future-system` | 未来科技 | `neon-futurism` | `futuristic` | 局部霓虹、清晰轮廓、科技符号须有语义 |
| `humanistic-reading` | 人文阅读 | `book-photography` | `warm` | 真实纸面与光影，不自动添加书摘署名 |
| `academic-insight` | 学术研究 | `minimalist-editorial` | `professional` | 克制强调色、概念关系、排版留白 |
| `engineering-thinking` | 工程思维 | `engineering-blueprint` | `neutral` | 细网格、结构线、精准逻辑，不将示意当实测 |
| `archive-exploration` | 复古探索 | `vintage-paper-collage` | `vintage` | 纸张分层、年代纹理、文献视觉但不伪造出处 |

## 兼容性与冲突处理

不维护全量两两矩阵。读取主风格的核心辨识特征、默认视觉参数、可调与边界及避免项；对辅助风格和基调逐项比较媒介、色彩、光影、材质、线条、字体、密度。以下是设计经验而非艺术禁令。

| 判断 | 处理 | 示例 |
|---|---|---|
| 自然兼容：核心媒介一致或分工清楚 | 保留主风格，借用辅助维度 | 水彩＋撕纸拼贴，借纸面与边缘；工程蓝图＋人文编辑，借留白 |
| 有条件兼容：配色、密度、光影冲突 | 限定局部、降低强度或明确为变体 | 黑白版画＋金色标题；水墨＋强戏剧光，保留墨韵；霓虹＋专业，降低光晕 |
| 不建议直接混合：核心媒介互相抵消 | 保留用户指定主风格，建议区域分工或备选；用户明确要求实验时说明取舍 | 纯平面矢量与照片写实同一主体；粉笔质感与镜面金属同一笔触 |

基调不得压过内容真实性、可读性和用户硬约束。无文字任务不借用辅助字体；真实数据不能为了戏剧性夸大曲线；品牌指定颜色优先。只在关键冲突无可行解时询问。输出推荐时说明具体冲突与解决方案，不以主观矩阵否定用户需求。
