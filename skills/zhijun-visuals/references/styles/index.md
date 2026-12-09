# 风格索引

本索引是技能当前支持的风格清单。选型时可先查看各风格文件的 `description` 元数据；选定后再按 [`../../SKILL.md`](../../SKILL.md) 中的规则检查完整范围。没有对应文件或超出文件边界的风格，不能自动套用近似风格；先告知用户并等待改选。混合风格须同时符合相关风格文件的边界。

任务路由先使用 [`routing.tsv`](routing.tsv) 缩小候选，再用 [`selection-cases.tsv`](selection-cases.tsv) 中的内容信号和避用条件处理相邻候选，最后读取本索引和选定风格的完整规则。路由表和选择案例只描述适用任务，不替代风格文件中的视觉边界。

每个风格文件的元数据只保留 `id`、`name`、`description`。`description` 用一句话概括适用内容、用途和关键范围边界；正文说明具体使用条件与视觉规则，不再重复罗列同一组用途。正文使用统一结构：

- **适用范围**：适合的主题、用途和信息复杂度。
- **配色与文字**：五个核心配色变量及用法；确有多类别区分需要时，可定义可选分类色板。需要时说明字体类别与文字层级，并兼顾精度和可读性。无需为每种风格指定具体字体名称。
- **核心视觉规则**：媒材与表现方式、形状或线条、材质与光影、构图和观察视角；写出能在成品中看见的特征。
- **可调整范围**：哪些内容可以按任务改变而不失去风格身份。
- **边界与避免**：分别指出超出风格支持范围的要求，以及风格内应避免的误用。
- **生图提示词骨架**：为该风格提供简短、可直接拼入本次生图提示词的视觉指令，不重复通用模板或固定某张参考图的内容。

新增风格时，先按以上结构补齐规则，再将它加入本索引。只有能明确说明视觉身份与边界的风格才加入支持清单；只写“复古”“高级”这类抽象形容词不足以定义可执行风格。

本风格库的外部参考来源及对应条目见[第三方来源与许可说明](../../../../THIRD_PARTY_NOTICES.md)。

以下家族用于浏览与选型，不会把同组风格合并成一套规则。每个风格仍按自己的文件判断适用范围；需要混合时，继续遵守开头的混合规则。

## 手绘编辑视觉家族

| 风格 | 参考文件 |
|---|---|
| 编辑式手绘 | [editorial-handdrawn.md](editorial-handdrawn.md) |
| 复古手绘淡彩 | [retro-handdrawn-wash.md](retro-handdrawn-wash.md) |

## 其他手绘风格

| 风格 | 参考文件 |
|---|---|
| 小黑插画 | [xiaohei-illustration.md](xiaohei-illustration.md) |
| 手绘时间线信息图 | [handdrawn-timeline-infographic.md](handdrawn-timeline-infographic.md) |
| 彩色便利贴手写 | [colorful-sticky-note-handwriting.md](colorful-sticky-note-handwriting.md) |
| 生活摄影涂鸦 | [photo-doodle-snapshot.md](photo-doodle-snapshot.md) |
| 黑白红讽刺漫画 | [black-white-red-satire.md](black-white-red-satire.md) |
| 日系轻漫画 | [japanese-light-comic.md](japanese-light-comic.md) |
| 电影感毛玻璃锁屏通知 | [cinematic-lock-screen-notifications.md](cinematic-lock-screen-notifications.md) |
| 漫画墨线 | [comic-ink.md](comic-ink.md) |

## 信息图与阅读版式

| 风格 | 参考文件 |
|---|---|
| 温暖极简社交卡片 | [warm-minimal-social-card.md](warm-minimal-social-card.md) |
| 编辑式信息图 | [editorial-infographic.md](editorial-infographic.md) |
| 阅读笔记 | [reading-note.md](reading-note.md) |
| 科技矢量信息图 | [tech-vector.md](tech-vector.md) |

## 叙事插画与动画

| 风格 | 参考文件 |
|---|---|
| 浪漫幻想动画 | [romantic-fantasy-animation.md](romantic-fantasy-animation.md) |
| 热血电影动漫 | [cinematic-action-anime.md](cinematic-action-anime.md) |
| 黑白史诗幻想 | [black-white-epic-fantasy.md](black-white-epic-fantasy.md) |
| 极简人文编辑 | [minimal-humanist-editorial.md](minimal-humanist-editorial.md) |
| 黏土 3D 编辑插画 | [clay-3d-editorial.md](clay-3d-editorial.md) |

## 概念隐喻视觉

| 风格 | 参考文件 |
|---|---|
| 像素关卡隐喻 | [pixel-level-metaphor.md](pixel-level-metaphor.md) |
| 复古油墨点阵隐喻 | [retro-ink-dot-matrix-metaphor.md](retro-ink-dot-matrix-metaphor.md) |
| 极简视觉隐喻 | [minimal-metaphor.md](minimal-metaphor.md) |

## 技术系统视觉家族

| 风格 | 参考文件 |
|---|---|
| 暗黑霓虹科技 | [dark-neon-tech.md](dark-neon-tech.md) |
| 工程蓝图信息 | [engineering-blueprint-infographic.md](engineering-blueprint-infographic.md) |

## 扁平插画

| 风格 | 参考文件 |
|---|---|
| 极简几何扁平插画 | [minimal-geometric-flat-illustration.md](minimal-geometric-flat-illustration.md) |

## 海报与字体设计

| 风格 | 参考文件 |
|---|---|
| 黑金极简字体 | [black-gold-minimal-type.md](black-gold-minimal-type.md) |
| 肖像海报 | [portrait-poster.md](portrait-poster.md) |
| 折页报纸产品广告 | [folded-newspaper-product-ad.md](folded-newspaper-product-ad.md) |
| 像素选区杂志封面 | [pixel-select-editorial-cover.md](pixel-select-editorial-cover.md) |
| 极简运动速度海报 | [minimal-sports-speedline-poster.md](minimal-sports-speedline-poster.md) |

## 摄影与场景

| 风格 | 参考文件 |
|---|---|
| 苹果产品风 | [apple-product-style.md](apple-product-style.md) |
| 极简公共空间摄影 | [minimal-public-space-photography.md](minimal-public-space-photography.md) |
| 东方禅意极简建筑海报 | [oriental-zen-architectural-poster.md](oriental-zen-architectural-poster.md) |
| Kimi 档案桌 | [kimi-archive-desk.md](kimi-archive-desk.md) |
| 旅行三联画 | [triptych-travel-editorial.md](triptych-travel-editorial.md) |

## 印刷与拼贴

| 风格 | 参考文件 |
|---|---|
| 黑白哲学版画 | [philosophical-engraving.md](philosophical-engraving.md) |
| 法式极简墨线海报 | [french-minimal-ink-poster.md](french-minimal-ink-poster.md) |
| 三色 Riso 孔版印刷 | [three-ink-risograph.md](three-ink-risograph.md) |
| 流动几何专色海报 | [modular-current-print.md](modular-current-print.md) |
