<p align="center">
  <img src="./assets/readme/hero.webp" width="100%" alt="Zhijun Visuals：把内容转化为有风格的配图">
</p>

# Zhijun Visuals

[![GitHub Stars](https://img.shields.io/github/stars/zhijunio/zhijun-visuals?style=flat-square)](https://github.com/zhijunio/zhijun-visuals/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/zhijunio/zhijun-visuals?style=flat-square)](https://github.com/zhijunio/zhijun-visuals/forks)
[![License: MIT](https://img.shields.io/github/license/zhijunio/zhijun-visuals?style=flat-square)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-5965E0?style=flat-square)](https://agentskills.io/specification)

一个用于将文章、主题和已有素材转成图像的 Agent Skill，可制作正文配图、封面、海报、知识卡、信息图和系列图片。生成过程会结合内容、用途、版位和已支持的视觉风格规划画面。

## 安装

从 GitHub 安装：

```bash
npx skills add zhijunio/zhijun-visuals
```

在当前项目中安装本地版本：

```bash
npx skills add . --skill zhijun-visuals
```

技能遵循 [Agent Skills 规范](https://agentskills.io/specification)。图像生成需要宿主助手提供生图工具；安装技能本身不会安装或启用图像模型。

## 使用

在支持 Skills 的助手中描述图片目标，例如：

- 使用漫画墨线风格，把这段文章做成 3:4 中文知识卡。
- 为这篇文章生成一张 16:9 正文配图，采用编辑式手绘，不放人物。
- 将这张照片转成生活摄影涂鸦风格，保留主体和原有文字。
- 为这组步骤制作连续 4 张 3:4 图片，每张保留准确编号和来源。

用户指定风格时，技能会按风格文件中的规则和边界生成。当前风格库没有对应风格，或要求超出该风格范围时，会先说明并提供可选方向，不会静默套用近似风格。完整风格清单见[风格索引](skills/zhijun-visuals/references/styles/index.md)。

比例优先遵循用户指定和发布版位要求。未指定时，正文配图通常使用 16:9，竖版知识图使用 3:4，方形社交配图使用 1:1；9:16 主要用于手机全屏故事、短视频封面或壁纸。角色参考图为可选项，使用时只提供角色身份，最终画法随所选风格调整。

## 角色与配色

<p align="center">
  <img src="./skills/zhijun-visuals/assets/characters/zhijun-character-reference.png" width="100%" alt="Zhijun 角色参考图，展示正面形象、不同角度和表情">
</p>

角色图用于确认脸部、发型、额头、耳朵、头身比例和服装等身份特征；不沿用参考图的姿势、背景或构图。角色是可选的：只有适合内容并能参与核心动作时才加入，知识卡、海报和纯图形信息图可以不带角色。所选风格决定角色的最终画法与材质，参考图只提供身份，不限定画风。

配色默认遵循所选风格的色板；用户明确指定颜色或配色预设时，以指定内容为准。**海军蓝是个人配色预设，不是全局默认值**，只有用户要求“个人配色”或“海军蓝”时才使用。角色参考图和个人配色彼此独立：使用角色图不会自动套用海军蓝，使用海军蓝也不要求加入角色。

海军蓝预设由暖白背景、石墨灰文字与结构线、高亮蓝主色、冷浅蓝辅助色和柔和橙组成。用于漫画墨线或线稿插画时，冷浅蓝承担较大的表面色块，石墨灰主要画轮廓、结构和细节，高亮蓝用于主体与视觉重点，柔和橙少量点缀：

<p align="center">
  <img src="./assets/readme/navy-blue-palette.svg" width="100%" alt="个人配色预设：象牙白背景、石墨灰前景色、高亮蓝主色、冷浅蓝辅助色、柔和橙强调色">
</p>

详见[角色规范](skills/zhijun-visuals/references/character.md)和[配色方案](skills/zhijun-visuals/references/color-schemes.md)。

## 提示词示例

将方括号中的占位内容替换成自己的文章、素材或要求，然后直接发送给支持 Skills 的助手。

### 文章正文配图

~~~~text
使用 Zhijun Visuals 为下面这篇文章生成一张 16:9 正文配图。选择编辑式手绘风格，不要出现文字或人物。先从文章中提炼一个具体物件或动作来表达核心观点，再生成图片。文章：[粘贴文章]
~~~~

### 知识卡

~~~~text
使用 Zhijun Visuals 制作一张 3:4 中文知识卡，采用批注式阅读页风格。只使用我提供的内容，不补充未经核实的事实；区分原文、摘要和批注，并逐字保留引号中的文字。标注来源。内容：[粘贴资料]；来源：[作者、书名或链接]
~~~~

### 编辑照片

~~~~text
使用 Zhijun Visuals 将附件照片处理为生活摄影涂鸦风格。保留主体、构图、照片质感和原有可读文字，只添加少量蓝色手绘箭头与短注释；不要遮挡主体，也不要添加未提供的文字。
~~~~

### 连续系列图

~~~~text
使用 Zhijun Visuals 将下面的教程制作成 4 张连续的 3:4 图片，采用编辑式信息图风格。先按步骤拆分内容，再逐张生成；画内编号统一为 01/04 至 04/04，每张都能独立理解并标注来源，不要添加教程中没有的信息。教程内容：[粘贴教程]；来源：[来源链接]
~~~~

### 苹果产品风

~~~~text
使用 Zhijun Visuals 采用苹果产品风，为一款无品牌蓝牙音箱生成一张 16:9 横版产品主视觉。选择浅色主视觉模式：纯白背景、柔和定向棚拍光，音箱居中偏下并保留充足留白；重点呈现织物网面和金属边缘。不要文字、Logo、额外道具、光晕或粒子。
~~~~

### 极简几何扁平插画

~~~~text
使用 Zhijun Visuals 采用极简几何扁平插画，画一盆置于纯暖米色背景中央的仙人掌。用简洁圆润的深浅绿色几何色块表现掌片，配陶土色花盆和一处柔和投影；保持留白，不加文字、纹理或多余装饰。
~~~~

## 风格一览

完整规则和示例见[风格索引](skills/zhijun-visuals/references/styles/index.md)。下表概括各风格常见用途；选择后仍以对应风格文件的范围和边界为准。

| 家族 | 风格 | 常见用途 |
|---|---|---|
| 手绘 | [小黑插画](skills/zhijun-visuals/references/styles/xiaohei-illustration.md) | 中文文章观点、流程或状态配图 |
| 手绘编辑 | [编辑式手绘](skills/zhijun-visuals/references/styles/editorial-handdrawn.md) | 观点配图、轻叙事和系列插画 |
| 手绘 | [手绘时间线信息图](skills/zhijun-visuals/references/styles/handdrawn-timeline-infographic.md) | 人物生平、项目历程和历史事件 |
| 手绘编辑 | [复古手绘淡彩](skills/zhijun-visuals/references/styles/retro-handdrawn-wash.md) | 观点海报和竖版知识图解 |
| 手绘 | [彩色便利贴手写](skills/zhijun-visuals/references/styles/colorful-sticky-note-handwriting.md) | 步骤、因果和脑暴知识卡 |
| 手绘 | [生活摄影涂鸦](skills/zhijun-visuals/references/styles/photo-doodle-snapshot.md) | 生活照片配少量手绘标注 |
| 手绘 | [黑白红讽刺漫画](skills/zhijun-visuals/references/styles/black-white-red-satire.md) | 观点冲突、对照和轻讽刺 |
| 手绘 | [日系轻漫画](skills/zhijun-visuals/references/styles/japanese-light-comic.md) | 轻松知识故事和短流程 |
| 手绘 | [电影感毛玻璃锁屏通知](skills/zhijun-visuals/references/styles/cinematic-lock-screen-notifications.md) | 提醒卡、短观点和数字生活主题 |
| 手绘 | [漫画墨线](skills/zhijun-visuals/references/styles/comic-ink.md) | 概念、流程和对比解释图 |
| 信息图 | [温暖极简社交卡片](skills/zhijun-visuals/references/styles/warm-minimal-social-card.md) | 社交动态与精选评论 |
| 信息图 | [编辑式信息图](skills/zhijun-visuals/references/styles/editorial-infographic.md) | 多观点知识卡、排行、对照和流程 |
| 信息图 | [阅读笔记](skills/zhijun-visuals/references/styles/reading-note.md) | 批注阅读、系统备忘录和暖阳书页摄影三种模式 |
| 技术系统 | [工程蓝图信息](skills/zhijun-visuals/references/styles/engineering-blueprint-infographic.md) | 系统结构、技术流程和工程模型 |
| 信息图 | [科技矢量信息图](skills/zhijun-visuals/references/styles/tech-vector.md) | 工具关系、系统结构和操作流程 |
| 叙事插画 | [浪漫幻想动画](skills/zhijun-visuals/references/styles/romantic-fantasy-animation.md) | 诗意氛围、故事插画和轻量知识图 |
| 叙事插画 | [热血电影动漫](skills/zhijun-visuals/references/styles/cinematic-action-anime.md) | 突破、选择和行动主题 |
| 叙事插画 | [黑白史诗幻想](skills/zhijun-visuals/references/styles/black-white-epic-fantasy.md) | 宏大叙事和突破主题海报 |
| 叙事插画 | [极简人文编辑](skills/zhijun-visuals/references/styles/minimal-humanist-editorial.md) | 观点文章、概念图和简洁报告 |
| 叙事插画 | [黏土 3D 编辑插画](skills/zhijun-visuals/references/styles/clay-3d-editorial.md) | 单一黏土主体或物件隐喻 |
| 扁平插画 | [极简几何扁平插画](skills/zhijun-visuals/references/styles/minimal-geometric-flat-illustration.md) | 人物、动物、植物和日常物件的简化单主体插画 |
| 概念与科技 | [像素关卡隐喻](skills/zhijun-visuals/references/styles/pixel-level-metaphor.md) | 用单个像素游戏场景表达机制 |
| 概念与科技 | [复古油墨点阵隐喻](skills/zhijun-visuals/references/styles/retro-ink-dot-matrix-metaphor.md) | 科技、研究和抽象观点封面 |
| 概念与科技 | [极简视觉隐喻](skills/zhijun-visuals/references/styles/minimal-metaphor.md) | 用单一视觉隐喻突出抽象观点 |
| 技术系统 | [暗黑霓虹科技](skills/zhijun-visuals/references/styles/dark-neon-tech.md) | 科技主题海报和短篇概念图 |
| 海报与字体 | [黑金极简字体](skills/zhijun-visuals/references/styles/black-gold-minimal-type.md) | 少量核心文案的观点海报 |
| 肖像海报 | [肖像海报](skills/zhijun-visuals/references/styles/portrait-poster.md) | 黑白大字和彩线刺绣两种人物海报模式 |
| 海报与字体 | [折页报纸产品广告](skills/zhijun-visuals/references/styles/folded-newspaper-product-ad.md) | 单品推广和品牌活动 |
| 海报与字体 | [像素选区杂志封面](skills/zhijun-visuals/references/styles/pixel-select-editorial-cover.md) | 数字文化和聚焦主题封面 |
| 海报与字体 | [极简运动速度海报](skills/zhijun-visuals/references/styles/minimal-sports-speedline-poster.md) | 运动、竞赛和器材主题 |
| 摄影与场景 | [极简公共空间摄影](skills/zhijun-visuals/references/styles/minimal-public-space-photography.md) | 空间秩序、等待和疏离主题 |
| 摄影与场景 | [苹果产品风](skills/zhijun-visuals/references/styles/apple-product-style.md) | 产品主视觉、材质特写、配色陈列、结构拆解和生活场景 |
| 摄影与场景 | [东方禅意极简建筑海报](skills/zhijun-visuals/references/styles/oriental-zen-architectural-poster.md) | 静观、留白和东方哲思 |
| 摄影与场景 | [Kimi 档案桌](skills/zhijun-visuals/references/styles/kimi-archive-desk.md) | 研究、产品或创意项目的桌面静物 |
| 摄影与场景 | [旅行三联画](skills/zhijun-visuals/references/styles/triptych-travel-editorial.md) | 城市旅行和目的地记录 |
| 印刷与材质 | [黑白哲学版画](skills/zhijun-visuals/references/styles/philosophical-engraving.md) | 认知、思想和社会议题海报 |
| 印刷与材质 | [法式极简墨线海报](skills/zhijun-visuals/references/styles/french-minimal-ink-poster.md) | 抽象关系和克制视觉隐喻 |
| 印刷与材质 | [三色 Riso 孔版印刷](skills/zhijun-visuals/references/styles/three-ink-risograph.md) | 日常主题、活动和轻松观点 |
| 印刷与材质 | [流动几何专色海报](skills/zhijun-visuals/references/styles/modular-current-print.md) | 抽象主题、展览和文化活动 |


## 示例图片

按实际画布比例分组。点击缩略图可查看原图。

### 3:4（1086 × 1448）

| 示例 | 示例 | 示例 | 示例 |
|---|---|---|---|
| <a href="assets/examples/reading-note/01-annotated-reading-page.webp"><img src="assets/examples/reading-note/01-annotated-reading-page.webp" width="140" alt="阅读笔记：批注阅读"></a><br>阅读笔记：批注阅读 | <a href="assets/examples/reading-note/02-apple-notes-memo-page.webp"><img src="assets/examples/reading-note/02-apple-notes-memo-page.webp" width="140" alt="阅读笔记：系统备忘录"></a><br>阅读笔记：系统备忘录 | <a href="assets/examples/reading-note/03-warm-sunlit-book-page.webp"><img src="assets/examples/reading-note/03-warm-sunlit-book-page.webp" width="140" alt="阅读笔记：暖阳书页摄影"></a><br>阅读笔记：暖阳书页摄影 | <a href="assets/examples/black-gold-minimal-type/01-ask-before-acting.webp"><img src="assets/examples/black-gold-minimal-type/01-ask-before-acting.webp" width="140" alt="黑金极简字体"></a><br>黑金极简字体 |
| <a href="assets/examples/black-white-epic-fantasy/01-cross-the-unknown.webp"><img src="assets/examples/black-white-epic-fantasy/01-cross-the-unknown.webp" width="140" alt="黑白史诗幻想"></a><br>黑白史诗幻想 | <a href="assets/examples/black-white-red-satire/01-planning-blocks-start.webp"><img src="assets/examples/black-white-red-satire/01-planning-blocks-start.webp" width="140" alt="黑白红讽刺漫画"></a><br>黑白红讽刺漫画 | <a href="assets/examples/cinematic-action-anime/01-start-before-ready.webp"><img src="assets/examples/cinematic-action-anime/01-start-before-ready.webp" width="140" alt="热血电影动漫"></a><br>热血电影动漫 | <a href="assets/examples/cinematic-lock-screen-notifications/01-focus-notification-mockup.webp"><img src="assets/examples/cinematic-lock-screen-notifications/01-focus-notification-mockup.webp" width="140" alt="电影感毛玻璃锁屏通知"></a><br>电影感毛玻璃锁屏通知 |
| <a href="assets/examples/colorful-sticky-note-handwriting/01-pomodoro-technique.webp"><img src="assets/examples/colorful-sticky-note-handwriting/01-pomodoro-technique.webp" width="140" alt="彩色便利贴手写"></a><br>彩色便利贴手写 | <a href="assets/examples/dark-neon-tech/01-change-feedback-loop.webp"><img src="assets/examples/dark-neon-tech/01-change-feedback-loop.webp" width="140" alt="暗黑霓虹科技"></a><br>暗黑霓虹科技 | <a href="assets/examples/editorial-infographic/01-attention-editorial-infographic.webp"><img src="assets/examples/editorial-infographic/01-attention-editorial-infographic.webp" width="140" alt="编辑式信息图"></a><br>编辑式信息图 | <a href="assets/examples/editorial-infographic/02-precise-prompt-comparison.webp"><img src="assets/examples/editorial-infographic/02-precise-prompt-comparison.webp" width="140" alt="编辑式信息图"></a><br>编辑式信息图 |
| <a href="assets/examples/editorial-infographic/03-meeting-action-items.webp"><img src="assets/examples/editorial-infographic/03-meeting-action-items.webp" width="140" alt="编辑式信息图"></a><br>编辑式信息图 | <a href="assets/examples/editorial-infographic/04-idempotency-concept-explainer.webp"><img src="assets/examples/editorial-infographic/04-idempotency-concept-explainer.webp" width="140" alt="编辑式信息图"></a><br>编辑式信息图 | <a href="assets/examples/engineering-blueprint-infographic/01-problem-to-testable-plan.webp"><img src="assets/examples/engineering-blueprint-infographic/01-problem-to-testable-plan.webp" width="140" alt="工程蓝图信息"></a><br>工程蓝图信息 | <a href="assets/examples/folded-newspaper-product-ad/01-handcrafted-coffee.webp"><img src="assets/examples/folded-newspaper-product-ad/01-handcrafted-coffee.webp" width="140" alt="折页报纸产品广告"></a><br>折页报纸产品广告 |
| <a href="assets/examples/french-minimal-ink-poster/01-boundary-ink-poster.webp"><img src="assets/examples/french-minimal-ink-poster/01-boundary-ink-poster.webp" width="140" alt="法式极简墨线海报"></a><br>法式极简墨线海报 | <a href="assets/examples/handdrawn-timeline-infographic/01-naval-ravikant-timeline.webp"><img src="assets/examples/handdrawn-timeline-infographic/01-naval-ravikant-timeline.webp" width="140" alt="手绘时间线信息图"></a><br>手绘时间线信息图 | <a href="assets/examples/japanese-light-comic/01-from-list-to-next-step.webp"><img src="assets/examples/japanese-light-comic/01-from-list-to-next-step.webp" width="140" alt="日系轻漫画"></a><br>日系轻漫画 | <a href="assets/examples/kimi-archive-desk/01-style-sample.webp"><img src="assets/examples/kimi-archive-desk/01-style-sample.webp" width="140" alt="Kimi 档案桌"></a><br>Kimi 档案桌 |
| <a href="assets/examples/minimal-humanist-editorial/01-clarify-the-problem.webp"><img src="assets/examples/minimal-humanist-editorial/01-clarify-the-problem.webp" width="140" alt="极简人文编辑"></a><br>极简人文编辑 | <a href="assets/examples/minimal-sports-speedline-poster/01-move-forward.webp"><img src="assets/examples/minimal-sports-speedline-poster/01-move-forward.webp" width="140" alt="极简运动速度海报"></a><br>极简运动速度海报 | <a href="assets/examples/modular-current-print/01-flowing-thought.webp"><img src="assets/examples/modular-current-print/01-flowing-thought.webp" width="140" alt="流动几何专色海报"></a><br>流动几何专色海报 | <a href="assets/examples/portrait-poster/01-monochrome-portrait.webp"><img src="assets/examples/portrait-poster/01-monochrome-portrait.webp" width="140" alt="肖像海报：黑白大字"></a><br>肖像海报：黑白大字 |
| <a href="assets/examples/portrait-poster/02-color-thread-portrait.webp"><img src="assets/examples/portrait-poster/02-color-thread-portrait.webp" width="140" alt="肖像海报：彩线刺绣"></a><br>肖像海报：彩线刺绣 | <a href="assets/examples/oriental-zen-architectural-poster/01-quiet-concrete-courtyard.webp"><img src="assets/examples/oriental-zen-architectural-poster/01-quiet-concrete-courtyard.webp" width="140" alt="东方禅意极简建筑海报"></a><br>东方禅意极简建筑海报 | <a href="assets/examples/philosophical-engraving/01-judgment-light.webp"><img src="assets/examples/philosophical-engraving/01-judgment-light.webp" width="140" alt="黑白哲学版画"></a><br>黑白哲学版画 | <a href="assets/examples/photo-doodle-snapshot/01-capture-an-idea.webp"><img src="assets/examples/photo-doodle-snapshot/01-capture-an-idea.webp" width="140" alt="生活摄影涂鸦"></a><br>生活摄影涂鸦 |
| <a href="assets/examples/pixel-level-metaphor/01-style-sample.webp"><img src="assets/examples/pixel-level-metaphor/01-style-sample.webp" width="140" alt="像素关卡隐喻"></a><br>像素关卡隐喻 | <a href="assets/examples/pixel-select-editorial-cover/01-focus-in-selection.webp"><img src="assets/examples/pixel-select-editorial-cover/01-focus-in-selection.webp" width="140" alt="像素选区杂志封面"></a><br>像素选区杂志封面 | <a href="assets/examples/retro-handdrawn-wash/01-nine-thinking-models.webp"><img src="assets/examples/retro-handdrawn-wash/01-nine-thinking-models.webp" width="140" alt="复古手绘淡彩"></a><br>复古手绘淡彩 | <a href="assets/examples/retro-handdrawn-wash/02-give-ideas-a-place.webp"><img src="assets/examples/retro-handdrawn-wash/02-give-ideas-a-place.webp" width="140" alt="复古手绘淡彩"></a><br>复古手绘淡彩 |
| <a href="assets/examples/romantic-fantasy-animation/01-slow-toward-horizon.webp"><img src="assets/examples/romantic-fantasy-animation/01-slow-toward-horizon.webp" width="140" alt="浪漫幻想动画"></a><br>浪漫幻想动画 | <a href="assets/examples/three-ink-risograph/01-afternoon-tea.webp"><img src="assets/examples/three-ink-risograph/01-afternoon-tea.webp" width="140" alt="三色 Riso 孔版印刷"></a><br>三色 Riso 孔版印刷 | <a href="assets/examples/triptych-travel-editorial/01-kyoto-in-three-frames.webp"><img src="assets/examples/triptych-travel-editorial/01-kyoto-in-three-frames.webp" width="140" alt="旅行三联画"></a><br>旅行三联画 | <a href="assets/examples/warm-minimal-social-card/01-post-and-comments.webp"><img src="assets/examples/warm-minimal-social-card/01-post-and-comments.webp" width="140" alt="温暖极简社交卡片"></a><br>温暖极简社交卡片 |
| <a href="assets/examples/minimal-geometric-flat-illustration/01-potted-cactus-flat-illustration.webp"><img src="assets/examples/minimal-geometric-flat-illustration/01-potted-cactus-flat-illustration.webp" width="140" alt="极简几何扁平插画：仙人掌盆栽"></a><br>极简几何扁平插画：仙人掌盆栽 | <a href="assets/examples/apple-product-style/07-quiet-listening-poster.webp"><img src="assets/examples/apple-product-style/07-quiet-listening-poster.webp" width="140" alt="苹果产品风竖版海报：静听细节"></a><br>苹果产品风竖版海报：静听细节 | <a href="assets/examples/apple-product-style/08-dark-pro-vertical-poster.webp"><img src="assets/examples/apple-product-style/08-dark-pro-vertical-poster.webp" width="140" alt="苹果产品风深色 Pro 竖版海报：声入深处"></a><br>苹果产品风深色 Pro 竖版海报：声入深处 |  |

### 16:9 横版（1672 × 941；个别示例为 1671 × 941）

| 示例 | 示例 | 示例 | 示例 |
|---|---|---|---|
| <a href="assets/examples/clay-3d-editorial/01-next-step-clay-3d-first-block.webp"><img src="assets/examples/clay-3d-editorial/01-next-step-clay-3d-first-block.webp" width="140" alt="黏土 3D 编辑插画"></a><br>黏土 3D 编辑插画 | <a href="assets/examples/comic-ink/01-agent-task-assignment-and-review.webp"><img src="assets/examples/comic-ink/01-agent-task-assignment-and-review.webp" width="140" alt="漫画墨线"></a><br>漫画墨线 | <a href="assets/examples/editorial-handdrawn/01-next-step-character-step.webp"><img src="assets/examples/editorial-handdrawn/01-next-step-character-step.webp" width="140" alt="编辑式手绘"></a><br>编辑式手绘 | <a href="assets/examples/minimal-metaphor/01-next-step-minimal-metaphor.webp"><img src="assets/examples/minimal-metaphor/01-next-step-minimal-metaphor.webp" width="140" alt="极简视觉隐喻"></a><br>极简视觉隐喻 |
| <a href="assets/examples/minimal-public-space-photography/01-waiting-public-space.webp"><img src="assets/examples/minimal-public-space-photography/01-waiting-public-space.webp" width="140" alt="极简公共空间摄影"></a><br>极简公共空间摄影 | <a href="assets/examples/retro-ink-dot-matrix-metaphor/01-focus-dot-matrix.webp"><img src="assets/examples/retro-ink-dot-matrix-metaphor/01-focus-dot-matrix.webp" width="140" alt="复古油墨点阵隐喻"></a><br>复古油墨点阵隐喻 | <a href="assets/examples/tech-vector/01-mise-tech-vector.webp"><img src="assets/examples/tech-vector/01-mise-tech-vector.webp" width="140" alt="科技矢量信息图"></a><br>科技矢量信息图 | <a href="assets/examples/apple-product-style/01-wireless-speaker-product-hero.webp"><img src="assets/examples/apple-product-style/01-wireless-speaker-product-hero.webp" width="140" alt="苹果产品风：浅色主视觉"></a><br>苹果产品风：浅色主视觉 |
| <a href="assets/examples/apple-product-style/02-dark-pro.webp"><img src="assets/examples/apple-product-style/02-dark-pro.webp" width="140" alt="苹果产品风：深色 Pro"></a><br>苹果产品风：深色 Pro | <a href="assets/examples/apple-product-style/03-material-detail.webp"><img src="assets/examples/apple-product-style/03-material-detail.webp" width="140" alt="苹果产品风：材质特写"></a><br>苹果产品风：材质特写 | <a href="assets/examples/apple-product-style/04-color-lineup.webp"><img src="assets/examples/apple-product-style/04-color-lineup.webp" width="140" alt="苹果产品风：多配色陈列"></a><br>苹果产品风：多配色陈列 | <a href="assets/examples/apple-product-style/05-exploded-view.webp"><img src="assets/examples/apple-product-style/05-exploded-view.webp" width="140" alt="苹果产品风：概念结构拆解"></a><br>苹果产品风：概念结构拆解 |
| <a href="assets/examples/apple-product-style/06-lifestyle-scene.webp"><img src="assets/examples/apple-product-style/06-lifestyle-scene.webp" width="140" alt="苹果产品风：自然生活场景"></a><br>苹果产品风：自然生活场景 | <a href="assets/examples/xiaohei-illustration/01-one-clear-next-step.webp"><img src="assets/examples/xiaohei-illustration/01-one-clear-next-step.webp" width="140" alt="小黑插画：黑白漫画角色理出下一步"></a><br>小黑插画：理出下一步 |  |  |

### 透明素材

此类别展示可嵌入文章、卡片或版式中的透明 PNG，包含独立物件与多元素小场景。透明交付适配不同画风：只让素材主体或场景剪影之外透明，保留场景内部关系。

| 示例 | 示例 | 示例 | 示例 |
|---|---|---|---|
| <a href="assets/examples/transparent-materials/01-minimal-geometric-lamp.png"><img src="assets/examples/transparent-materials/01-minimal-geometric-lamp.png" width="140" alt="透明素材：极简几何台灯"></a><br>极简几何：台灯 | <a href="assets/examples/transparent-materials/02-comic-ink-river-crossing.png"><img src="assets/examples/transparent-materials/02-comic-ink-river-crossing.png" width="140" alt="透明素材：漫画墨线风格的旅人过河场景"></a><br>漫画墨线：旅人过河 | <a href="assets/examples/transparent-materials/03-editorial-handdrawn-stepping-stones.png"><img src="assets/examples/transparent-materials/03-editorial-handdrawn-stepping-stones.png" width="140" alt="透明素材：编辑式手绘风格的铺石过溪场景"></a><br>编辑式手绘：铺石过溪 | <a href="assets/examples/transparent-materials/04-clay-3d-garden-vignette.png"><img src="assets/examples/transparent-materials/04-clay-3d-garden-vignette.png" width="140" alt="透明素材：黏土 3D 风格的浇灌幼苗场景"></a><br>黏土 3D：浇灌幼苗 |

## 项目内容

- [技能入口](skills/zhijun-visuals/SKILL.md)：内容分析、风格选择、生成和交付规则。
- [风格索引](skills/zhijun-visuals/references/styles/index.md)：支持的视觉风格及其独立参考文件。
- [任务路由表](skills/zhijun-visuals/references/styles/routing.tsv)：按任务类型、信息密度、文字承载能力和渲染路径筛选风格。
- [风格示例](assets/examples/)：按风格整理的图片样例。
- [配色方案](skills/zhijun-visuals/references/color-schemes.md)：核心配色变量、可选预设和多类别色板规则。
- [角色规范](skills/zhijun-visuals/references/character.md)：角色身份、外观与个人配色规则。
- [第三方来源与许可说明](THIRD_PARTY_NOTICES.md)：外部视觉参考及许可边界。

## 维护检查

修改风格文件、索引或示例链接后运行：

```bash
python3 scripts/validate_skill.py
```

该检查不依赖第三方包，验证风格元数据、必需章节、索引完整性、示例图片和本地链接。

如果新增了风格展示图，先运行：

```bash
python3 scripts/split_gallery.py
```

展示图应只出现在 README 图库和 `assets/examples/`，不能成为运行时风格规则的依赖。

重新生成展示图片的 WebP 版本时运行：

```bash
python3 scripts/optimize_examples.py --quality 90 --remove-source
```

该命令只处理 `assets/examples/`，会先更新 Markdown 引用，再删除对应 PNG。

## 许可

本仓库原创内容采用 MIT 许可。第三方来源、素材和许可边界见[第三方来源与许可说明](THIRD_PARTY_NOTICES.md)；根目录 MIT 许可不覆盖第三方作品或素材。
