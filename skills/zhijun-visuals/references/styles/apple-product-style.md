---
id: apple-product-style
name: 苹果产品风
description: 适用于单品宣传与产品系列展示，以克制背景、柔和定向光、材质细节和充足留白呈现产品；支持棚拍主视觉、结构拆解和自然生活场景，不适合复杂信息图。
---

## 适用范围

适合科技产品、家电、生活用品和配件的宣传图。根据产品与用途选择一种画面模式：

- **浅色主视觉**：白色或浅灰背景，单品置于画面中心或偏下，适合新品首图和官网横幅。
- **深色 Pro 主视觉**：黑色背景，以细窄轮廓光和克制高光强调性能感与材质，适合高端或专业产品。
- **材质细节特写**：以近景呈现金属、玻璃、陶瓷或织物的表面与边缘，适合突出做工和材料。
- **多配色陈列**：在整齐、等距的布局中展示同款产品的颜色选项，适合产品系列介绍。
- **结构拆解**：将组件按清晰轴线分层展示，适合概念性说明内部构造。
- **自然生活场景**：在安静、简洁的真实使用环境中呈现产品，使用自然光和低饱和色彩，适合品牌情绪与使用方式展示。

单张画面以一个产品或同款产品系列为中心，文案保持简短。比例、画幅和交付规格遵循 `SKILL.md` 的规则。

## 配色与文字

| CSS Token | 浅色模式 | 深色模式 |
|---|---|---|
| `--background` | 纯白或浅灰 `#F5F5F7` | 纯黑 `#000000` |
| `--foreground` | 近黑 `#1D1D1F` | 近白 `#F5F5F7` |
| `--primary` | 近黑 `#1D1D1F` | 近白 `#F5F5F7` |
| `--secondary` | 中性灰 `#6E6E73` | 柔灰 `#A1A1A6` |
| `--accent` | 产品本身的低饱和色 | 产品本身的低饱和色 |

默认不在图中添加文字。用户需要标题或卖点时，控制在短句内，使用简洁的无衬线字形、清楚的层级和宽松边距；准确文字按原文逐字呈现。

## 核心视觉规则

- 让产品成为唯一明确的视觉主角，常规主视觉中产品占画面约 40%–70%，周围保留足够空白；特写和多配色模式按内容调整比例。
- 使用纯白、浅灰或纯黑背景。棚拍光线柔和且有方向，阴影轻，地面倒影仅在有助于表现产品时使用。
- 以真实、克制的高光表现材质边缘和表面细节。深色模式可用窄幅轮廓光分离主体，避免光线本身盖过产品。
- 多配色陈列保持产品大小、视角和间距一致；结构拆解保持组件排列清楚、间距均匀；生活场景保留安静环境和自然光，不让道具抢占主体。
- 只添加表达产品所需的物件和文字。避免粒子、镜头光晕、霓虹发光、粗重描边、过强阴影、饱和渐变和装饰性背景纹理。

## 可调整范围

可按产品类别、材质、颜色、拍摄角度、背景明暗、留白位置和六种画面模式调整构图。用户指定产品颜色、场景或文案时，以用户提供的信息为准；用户提供参考图时，只提取其明确要求的光线、材质或构图特征。

## 边界与避免

**超出范围**：多产品促销清单、复杂功能对比、密集数据或长文案、需要精确阅读的小字说明。

**避免**：生成苹果 Logo、未经用户提供的品牌标识或认证；把通用产品描绘成真实品牌或具体型号；臆造产品接口、按钮、规格或内部结构。涉及真实产品外观、内部结构或尺寸时，优先使用用户提供的产品图片和可靠资料。结构拆解若缺少这些资料，只能作为概念示意，不声称准确还原。

## 生图提示词骨架

采用苹果产品风的【画面模式】为【产品】制作【用途】图片。以【纯白／浅灰／纯黑／简洁生活环境】为背景，用【柔和定向棚拍光／窄幅轮廓光／自然窗光】呈现【产品材质与细节】。让产品作为唯一主角，按【位置、大小、视角、留白】组织画面；【多配色陈列说明／组件拆解顺序／生活环境说明，仅适用时填写】。需要出现的文字为【准确文字；无文字时省略】。保持克制、干净、真实的商业产品摄影质感；避免 Logo、额外物件、粒子、光晕、霓虹发光、粗重阴影和繁杂背景。产品细节以用户提供的素材和资料为准。

风格示例：

| 浅色主视觉 | 深色 Pro | 材质特写 |
|---|---|---|
| <a href="../../../../assets/examples/apple-product-style/01-wireless-speaker-product-hero.png"><img src="../../../../assets/examples/apple-product-style/01-wireless-speaker-product-hero.png" width="180" alt="苹果产品风：无线音箱浅色主视觉"></a> | <a href="../../../../assets/examples/apple-product-style/02-dark-pro.png"><img src="../../../../assets/examples/apple-product-style/02-dark-pro.png" width="180" alt="苹果产品风：无线音箱深色 Pro 主视觉"></a> | <a href="../../../../assets/examples/apple-product-style/03-material-detail.png"><img src="../../../../assets/examples/apple-product-style/03-material-detail.png" width="180" alt="苹果产品风：无线音箱材质特写"></a> |
| 多配色陈列 | 结构拆解 | 自然生活场景 |
| <a href="../../../../assets/examples/apple-product-style/04-color-lineup.png"><img src="../../../../assets/examples/apple-product-style/04-color-lineup.png" width="180" alt="苹果产品风：无线音箱多配色陈列"></a> | <a href="../../../../assets/examples/apple-product-style/05-exploded-view.png"><img src="../../../../assets/examples/apple-product-style/05-exploded-view.png" width="180" alt="苹果产品风：无线音箱概念结构拆解"></a> | <a href="../../../../assets/examples/apple-product-style/06-lifestyle-scene.png"><img src="../../../../assets/examples/apple-product-style/06-lifestyle-scene.png" width="180" alt="苹果产品风：无线音箱自然生活场景"></a> |
| 竖版浅色海报 | 竖版深色 Pro 海报 |  |
| <a href="../../../../assets/examples/apple-product-style/07-quiet-listening-poster.png"><img src="../../../../assets/examples/apple-product-style/07-quiet-listening-poster.png" width="120" alt="苹果产品风：无线音箱浅色竖版海报"></a> | <a href="../../../../assets/examples/apple-product-style/08-dark-pro-vertical-poster.png"><img src="../../../../assets/examples/apple-product-style/08-dark-pro-vertical-poster.png" width="120" alt="苹果产品风：无线音箱深色 Pro 竖版海报"></a> |  |
