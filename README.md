<p align="center">
  <img src="assets/readme/hero-v2.svg" width="100%" alt="zhijun-visual-designer: build the look and combine style, scene, palette, and character into visual deliverables">
</p>

# zhijun-visual-designer

通用 AI 视觉设计、艺术指导与图像提示词 Agent Skill。将**视觉风格**和**应用场景**解耦，适用于插画、海报、壁纸、广告、摄影、知识图解、社交媒体系列图、参考图反推、图像编辑和质量审核，不局限于小红书或固定比例。

## 核心特性

- 73 种视觉风格与 55 种应用场景独立组合，30 套独立配色、16 种情绪基调和 10 个创意预设按需使用。
- 自动推荐与风格兼容性判断，不强制首次设置或风格确认。
- 支持仅设计、风格提取、故事板、提示词、已有提示词生图、审核、局部重生成、编辑和完整创作流程。
- 连续角色参考、系列一致性、按需保存提示词及文件、指定页更新与覆盖保护。
- 默认 zhijunio 品牌配色、内置单张个人 IP 身份参考图（默认启用，可独立关闭），支持其他品牌及项目/用户偏好；无配置直接执行。图像生成与实际文件操作取决于宿主工具。

## 安装

仓库发布并授权访问后，可使用 [Skills CLI](https://github.com/vercel-labs/skills)：

```bash
npx skills add zhijunio/zhijun-visual-designer --skill zhijun-visual-designer
```

本地源码安装（在项目根目录执行）：

```bash
npx skills add . --skill zhijun-visual-designer
```

也可以将 `skills/zhijun-visual-designer/` 复制至宿主支持的 Agent Skills 目录。技能遵循 [Agent Skills 规范](https://agentskills.io/specification)，不依赖固定图像模型；安装技能不等于安装图像生成工具。

## 使用示例

直接向支持 Agent Skills 的助手提出要求：

- 使用复古手绘淡彩风绘制一只熊猫，9:16 手机壁纸，无文字。
- 帮我反推这张参考图的提示词，并提炼可复用的视觉风格。
- 使用清新生活美学风，为“让你倒头就睡的8个 tips”设计小红书9页图文，第一张保留标题，单图3:4，每格1080×1440。
- 使用暗黑霓虹科技风，设计16:9 AI产品宣传海报；文案逐字保留。
- 将这张图改成黑白史诗幻想风，保留主体和文字，改为横版。
- 根据给定数据制作可编辑的技术信息图，不添加虚构数据。
- 采用东方诗意预设制作 16:9 无字插画，基调改为神秘。
- 使用日系轻漫画风，制作「AI 的上下文是什么？」四格漫画（默认个人 IP 与品牌蓝白配色）。
- 使用怪诞手绘插画风，把文章中的一个观点画成白底黑线、留白充足的动作隐喻；角色使用黑白线稿，红色标问题、橙色引导主路径、蓝色标注阶段信息。
- 使用日系轻漫画风绘制16:9无字单幅插画，不需要分镜。
- 为连续角色漫画设计六页故事板，只交付分镜，不生成图片。
- 使用已有提示词生成系列图片，保持角色参考一致。
- 仅重新生成第 3 页并修改标题，保留其余页面和旧版本。

用户无需填写固定参数表。简单需求直接处理；关键歧义才询问，复杂系列可分轮确定要求。明确要求只输出提示词时，不生成图片。

### 怪诞手绘插画风示例

以“整理书桌，开始写作”为主题：角色采用黑白线稿；红色指出问题，橙色引导从杂乱纸堆到书写区域的主路径，蓝色标注当前阶段。角色参考图只用于识别 zhijunio，不决定成品画风或构图。

![怪诞手绘插画风：整理书桌，开始写作](docs/assets/grotesque-handdrawn-desk.png)

## 能力与组织

| 模块 | 说明 |
|---|---|
| [视觉风格库](skills/zhijun-visual-designer/references/styles/index.md) | 73 种风格，七个家族，保留既有15种风格和清新生活美学 |
| [应用场景库](skills/zhijun-visual-designer/references/scenarios/index.md) | 55 个场景预设，独立于视觉风格 |
| [独立配色库](skills/zhijun-visual-designer/references/palettes.md) | 30 套六角色语义色板、自定义配色、原风格色、自动推荐、深浅色适配 |
| [创意预设与推荐](skills/zhijun-visual-designer/references/creative-presets.md) | 10 个可选预设、推荐和兼容性规则 |
| [视觉设计](skills/zhijun-visual-designer/references/visual-design.md) | 16 种独立基调、布局与艺术指导 |
| [分阶段工作流](skills/zhijun-visual-designer/references/workflows.md) | 9 种语义模式、角色参考、页级重生成与版本保护 |
| [可选偏好](skills/zhijun-visual-designer/references/preferences.md) | 项目及用户偏好，不强制初始化 |
| [技能入口](skills/zhijun-visual-designer/SKILL.md) | 按需加载、需求理解、执行和验收 |
| [设计方案](docs/design.md) | 架构、设计决策、边界及扩展原则 |
| [行为用例](tests/cases.md) | 模型与工具环境中的人工验证清单 |

风格、用途、内容、布局、参考素材、艺术指导及目标规格可自由组合。支持自定义风格和用途。新增风格只更新对应家族与风格索引，新增场景只更新场景库；避免每种组合创建新模板。

图片生成、编辑、精确排版、图表渲染和可编辑文件依赖宿主工具。无相应工具时提供提示词或方案；不会宣称已生成不存在的成品。目标像素不等于模型原生尺寸。多图或九宫格按实际文件尺寸核验。

## 分阶段使用

| 模式 | 交付 |
|---|---|
| `design-only` / `style-only` | 方案或风格定义，不生图 |
| `storyboard-only` | 分镜与顺序，不生图 |
| `prompts-only` | 完整提示词，不生图 |
| `images-only` | 从已有提示词生成 |
| `review-only` | 审核，不自动修改 |
| `regenerate` / `edit` | 仅修改指定内容或页面 |
| `full` | 按需执行到成品 |

模式是语义约定，不是独立命令行程序。复杂项目可按需保存 `brief.md`、`storyboard.md`、`characters/`、`prompts/`、`images/` 和 `exports/`；单图不强制创建中间文件。偏好可以显式保存在项目或用户目录下的 `.zhijun/visual-designer/preferences.md`，不需要首次初始化。只在宿主确实支持时执行文件写入和生图，失败不覆盖旧有效结果。

## 默认品牌配色与角色素材

品牌与视觉风格、应用场景独立，默认使用 `zhijunio` 清爽科技品牌配置：深海军蓝 `#243B6B`、冷浅蓝 `#9EC5FF`、高亮蓝 `#4E8DFF`、石墨灰 `#4E5563`、云雾灰 `#E9E9EC`、象牙白 `#F8F8F6`。支持用户覆盖或禁用默认配色；新创作默认使用个人 IP 角色图，自然融入主题；不强制应用品牌字体或图形语言。

示例：使用 `zhijunio` 品牌配色和工程蓝图风制作 16:9 技术文章配图，不要人物。新创作默认使用单张角色设定图作为身份参考；“不要人物”“不要 IP”或 `character: none` 可关闭默认角色。更换配色不会自动关闭角色；忠实复刻、反推、审核及保留原内容的编辑不注入默认角色。详细规则见 [品牌规范](skills/zhijun-visual-designer/references/brand-profiles.md)。

V10 仅包含一张[角色设定参考图](skills/zhijun-visual-designer/assets/characters/zhijunio-character-reference.png)，只用于角色身份与默认外观识别。提示词不得将参考图的白底、分格、多视角排列、表情组图、画风、姿态、构图或版式带入成品。角色默认无眼镜；除用户明确要求外不添加眼镜。表情、动作、服装变化、画风和场景根据任务动态设计。默认品牌六色保持不变，且与角色身份、风格和场景独立。怪诞手绘风使用黑白角色线稿，红色标问题、橙色引导主路径、蓝色标注阶段信息；角色身份仍参考 zhijunio，不引入原风格来源项目的角色或示例图。

## 独立配色

默认 `zhijunio` 蓝白色；可直接说“用莫兰迪色”“保留原风格配色”“配色由你推荐”或指定 HEX。支持 `palette: style/auto/none`、`appearance: light/dark/auto`，均为自然语言约定而非 CLI。默认角色不随配色切换而关闭，角色固有色默认保留。30 套色板及六项颜色角色详见 [配色库](skills/zhijun-visual-designer/references/palettes.md)。

## 测试

```bash
python3 -m unittest discover -s tests -v
```

测试使用 Python 标准库，检查技能入口、引用、索引、风格/场景解耦、预设与基调引用、模式路由、配色目录及正文色对比度、关键工作流条款等静态约束；不测试 `docs/`，不调用付费模型。行为用例须在支持图像工具的宿主中单独运行；静态测试通过不表示视觉输出已经验证。

## 维护

根目录 README 是使用说明；`docs/design.md` 保留项目设计方案，不作为技能运行依赖。参考文件集中在技能目录下，遵循渐进式加载。无需安装运行时依赖或构建步骤。
