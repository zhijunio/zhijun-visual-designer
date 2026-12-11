# 透明素材交付适配

透明背景是交付方式，不是独立视觉风格。选择透明插画素材时，保留所选风格的主体画法、材质、颜色和必要的构图；Alpha 通道用于分离可复用素材与画布外部，不是删除所有大面积底色。

## 选择素材边界

先判断风格中的“背景”是什么，再决定透明范围：

1. **独立主体或图形**：将角色、物件或图示作为素材，只保留理解动作所需的道具；主体外部透明。
2. **有边界的表面或版面**：当纸张、卡片、屏幕、海报面板等本身就是素材时，保留其内部底色、文字、纹理和阴影层次，只让外轮廓以外透明。不要把素材本体里的表面误当成画布背景。
3. **完整场景或摄影构图**：若场景本身承载风格和主题，可把场景作为一个完整剪影/插画小景输出，Alpha 只出现在场景轮廓以外；也可抽取其中一个角色或物件。不能为了制造透明而擦除构成场景关系的背景内容。若无法形成干净、可复用的素材边界，改用完整背景图，或向用户说明透明模式下的取舍。

透明素材默认不含解释性标签、画布背景、地面平面或投影到主体之外的投影。主体本身的明暗塑形、材质纹理、网点、发光部件和物体内部阴影应保留；透明边缘周围不留幕布色、灰边、杂点或裁切痕迹。风格文件若明确要求某种投影或背景作为主体特征，按上面的素材边界判断它属于素材本体还是画布效果。

## 风格适配索引

以下分类用于决定透明范围，不代表某种风格被禁止输出透明 PNG。用户指定的风格规则始终约束素材如何绘制。

### 可直接提取主体或图形

通常只需按风格绘制主体，并令主体轮廓之外透明：

- `apple-product-style`
- `black-white-red-satire`
- `clay-3d-editorial`
- `comic-ink`
- `editorial-handdrawn`
- `editorial-infographic`
- `japanese-light-comic`
- `minimal-geometric-flat-illustration`
- `minimal-metaphor`
- `philosophical-engraving`
- `retro-handdrawn-wash`
- `tech-vector`

### 将纸面、卡片或画布视觉作为素材表面保留

这些风格的底色、纸张或面板常参与构图。需要透明交付时，可把完整纸面、卡片或面板作为一个有边界的素材，Alpha 只清除其外部区域；若用户要的是无底色主体，则改为提取主体，并接受不再保留完整版面：

- `black-gold-minimal-type`
- `colorful-sticky-note-handwriting`
- `dark-neon-tech`
- `engineering-blueprint-infographic`
- `folded-newspaper-product-ad`
- `french-minimal-ink-poster`
- `handdrawn-timeline-infographic`
- `minimal-humanist-editorial`
- `minimal-sports-speedline-poster`
- `modular-current-print`
- `portrait-poster`
- `reading-note`
- `retro-ink-dot-matrix-metaphor`
- `three-ink-risograph`
- `warm-minimal-social-card`
- `xiaohei-illustration`

### 整幅场景是主要表达

这些风格通常依赖环境、场景或照片关系。透明模式应保留一个完整场景剪影作为素材，或只提取一个明确主体；不得把场景背景直接擦除后仍声称完整保留了风格：

- `black-white-epic-fantasy`
- `cinematic-action-anime`
- `cinematic-lock-screen-notifications`
- `kimi-archive-desk`
- `minimal-public-space-photography`
- `oriental-zen-architectural-poster`
- `photo-doodle-snapshot`
- `pixel-level-metaphor`
- `pixel-select-editorial-cover`
- `romantic-fantasy-animation`
- `triptych-travel-editorial`

## 生成与处理

- 优先请求原生透明 PNG 和干净 Alpha 通道。透明区域应是真正透明，不是棋盘格图案或纯色填充。
- 若生成器不支持原生 Alpha，可使用与主体颜色不冲突的纯色幕布；主体含绿色时避免使用绿幕。背景须平整、均匀、无渐变、纹理、阴影、地面或光照变化。
- 仅对均匀幕布源图运行 [`../scripts/cutout.py`](../scripts/cutout.py)，按脚本说明传入实际幕布颜色。背景不均匀时重生成，不通过扩大阈值硬抠。
- 保留幕布源图，透明结果另存为 PNG；直至成品通过检查。

## 验收

- 确认 PNG 有 Alpha 通道，主体轮廓外透明，四角 Alpha 为 0；画布内作为素材本体保留的纸张、卡片、屏幕、颜色和文字维持不透明或原有透明度。
- 在浅色和深色背景上查看边缘；检查无幕布残色、灰边、孤立像素、错误裁切或过窄边距。
- 放大检查主体细节、内部白色、阴影塑形、网点、笔触和纹理未被抠除。
- 确认透明处理没有删除风格的关键视觉锚点。若必须去掉关键场景才能得到 Alpha，改为场景剪影、提取局部主体，或改交付完整背景图。
