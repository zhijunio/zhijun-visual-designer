"""Static checks for the skill only; no docs inspection or model calls."""
import hashlib
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'skills' / 'zhijun-visual-designer'
REF = ROOT / 'references'

class SkillTests(unittest.TestCase):
    def test_manifest(self):
        content = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        front = re.match(r'^---\n(.*?)\n---\n', content, re.S)
        self.assertIsNotNone(front)
        meta = dict(line.split(': ', 1) for line in front.group(1).splitlines())
        self.assertEqual(meta['name'], ROOT.name)
        self.assertRegex(meta['name'], r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
        self.assertLessEqual(len(meta['name']), 64)
        self.assertTrue(0 < len(meta['description']) <= 1024)
        self.assertLessEqual(len(content.splitlines()), 500)

    def test_skill_links_resolve_inside_skill(self):
        for file in ROOT.rglob('*.md'):
            content = file.read_text(encoding='utf-8')
            for link in re.findall(r'\[[^\]]+\]\(([^)]+)\)', content):
                if '://' in link or link.startswith('#'):
                    continue
                target = (file.parent / link.split('#')[0]).resolve()
                with self.subTest(file=file.name, link=link):
                    self.assertTrue(target.is_relative_to(ROOT.resolve()))
                    self.assertTrue(target.is_file())

    def catalog(self, name):
        directory = REF / name
        index = (directory / 'index.md').read_text(encoding='utf-8')
        entries = re.findall(r'^\| `([a-z0-9-]+)` \| ([^|]+) \| \[[^\]]+\]\(([^)]+)\) \|$', index, re.M)
        self.assertTrue(entries)
        ids = [id_ for id_, _, _ in entries]
        self.assertEqual(len(ids), len(set(ids)))
        actual = {}
        for f in directory.glob('*.md'):
            if f.name == 'index.md':
                continue
            body = f.read_text(encoding='utf-8')
            for m in re.finditer(r'^## ([a-z0-9-]+) — (.+)$', body, re.M):
                self.assertNotIn(m.group(1), actual)
                actual[m.group(1)] = (m.group(2), f.name)
        self.assertEqual(set(ids), set(actual))
        for id_, name_, f in entries:
            self.assertEqual((name_.strip(), f), actual[id_])
        return set(ids)

    def test_style_catalog_and_original_presets(self):
        ids = self.catalog('styles')
        required = {'vintage-watercolor','philosophical-engraving','romantic-fantasy-anime',
                    'high-contrast-infographic','satirical-comic','digital-notes','vintage-paper-collage',
                    'minimalist-typography','sticky-notes','book-photography','cinematic-anime',
                    'engineering-blueprint','epic-monochrome','minimalist-editorial','neon-futurism',
                    'lifestyle-editorial','educational-manga'}
        self.assertTrue(required <= ids)
        self.assertFalse({'bento-grid','architecture-diagram','macro-photography','morandi'} & ids)
        for f in (REF / 'styles').glob('*.md'):
            if f.name == 'index.md':
                continue
            blocks = re.split(r'^## [a-z0-9-]+ — .+$', f.read_text(encoding='utf-8'), flags=re.M)[1:]
            for b in blocks:
                for field in ('核心辨识特征','默认视觉参数','可调与边界','避免'):
                    self.assertIn(f'- {field}：', b)
                self.assertNotRegex(b, r'(?:必须|固定|默认)\s*(?:3:4|1080×1440|小红书|九宫格)')

    def test_grotesque_handdrawn_character_and_annotation_semantics(self):
        styles = (REF / 'styles' / 'animation-comics.md').read_text(encoding='utf-8')
        section = styles.split('## grotesque-handdrawn — 怪诞手绘插画风', 1)[1]
        section = section.split('\n## ', 1)[0]
        for phrase in ('黑白线稿', '红色标出问题', '橙色引导主路径', '蓝色标注阶段信息',
                       '不作为角色上色或装饰色'):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, section)

    def test_scenario_catalog(self):
        ids = self.catalog('scenarios')
        self.assertTrue({'xiaohongshu-cover','xiaohongshu-post','xiaohongshu-grid','mobile-wallpaper',
                         'book-cover','architecture-diagram','advertisement','data-chart'} <= ids)
        self.assertFalse(ids & self.catalog('styles'))
        for f in (REF / 'scenarios').glob('*.md'):
            if f.name == 'index.md':
                continue
            blocks = re.split(r'^## [a-z0-9-]+ — .+$', f.read_text(encoding='utf-8'), flags=re.M)[1:]
            for b in blocks:
                self.assertIn('- 用途与必要约束：', b)
                self.assertIn('- 建议规格：', b)
                self.assertNotRegex(b, r'(?m)^- (?:指定风格|固定配色|字体规范|视觉风格)：')

    def test_shared_references(self):
        self.assertTrue({'visual-design.md','reference-images.md','prompt-engineering.md',
                         'output-delivery.md','quality-review.md','creative-presets.md',
                         'workflows.md','preferences.md'} <= {f.name for f in REF.glob('*.md')})
        delivery = (REF/'output-delivery.md').read_text(encoding='utf-8')
        self.assertIn(f'{3*1080}×{3*1440}', delivery)
        self.assertIn(f'{1080//3}×{1440//3}', delivery)
        self.assertIn('目标', delivery)

    def test_creative_presets_and_tones(self):
        styles = self.catalog('styles')
        tones_doc = (REF / 'visual-design.md').read_text(encoding='utf-8')
        tone_section = tones_doc.split('## 独立情绪基调（Tone）', 1)[1].split('## 自适应创意', 1)[0]
        tones = re.findall(r'^\| `([a-z-]+)` \| [^|]+ \| [^|]+ \|$', tone_section, re.M)
        self.assertEqual(len(tones), 16)
        self.assertEqual(len(tones), len(set(tones)))
        presets = (REF / 'creative-presets.md').read_text(encoding='utf-8')
        rows = re.findall(r'^\| `([a-z-]+)` \| [^|]+ \| `([a-z-]+)` \| `([a-z-]+)` \| [^|]+ \|$', presets, re.M)
        self.assertEqual(len(rows), 10)
        self.assertEqual(len({r[0] for r in rows}), len(rows))
        for preset, style, tone in rows:
            with self.subTest(preset=preset):
                self.assertIn(style, styles)
                self.assertIn(tone, tones)
                self.assertNotIn(preset, styles)
        recommendation = presets.split('## 自动推荐', 1)[1].split('## 创意组合预设', 1)[0]
        self.assertTrue(set(re.findall(r'`([a-z-]+)`', recommendation)) <= styles)

    def test_workflow_modes_and_routes(self):
        skill = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        workflows = (REF / 'workflows.md').read_text(encoding='utf-8')
        expected = {'design-only','style-only','storyboard-only','prompts-only','images-only',
                    'review-only','regenerate','edit','full'}
        actual = set(re.findall(r'^\| `([a-z-]+)` \|', workflows, re.M))
        self.assertEqual(actual, expected)
        for mode in expected:
            self.assertIn(f'`{mode}`', skill)
        for ref in ('creative-presets.md','workflows.md','preferences.md'):
            self.assertIn(f'(references/{ref})', skill)
        for mode in ('design-only','style-only','storyboard-only','prompts-only'):
            row = next(line for line in workflows.splitlines() if line.startswith(f'| `{mode}` |'))
            self.assertRegex(row, '不生图|不.*生图')

    def test_preference_and_revision_guards(self):
        preferences = (REF / 'preferences.md').read_text(encoding='utf-8')
        workflow = (REF / 'workflows.md').read_text(encoding='utf-8')
        self.assertIn('不要求首次初始化', preferences)
        self.assertIn('只在用户明确要求保存时', preferences)
        self.assertIn('用户当前明确要求', preferences)
        self.assertIn('项目级偏好 → 用户级偏好', preferences)
        self.assertIn('保留原有效图像及提示词', workflow)
        self.assertIn('无关页不重生成、不重命名、不覆盖', workflow)
        self.assertIn('旧导出已过时', workflow)
        self.assertIn('旧图尚未同步', workflow)

    def test_default_brand_profile_and_character(self):
        skill = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        brand = (REF / 'brand-profiles.md').read_text(encoding='utf-8')
        self.assertIn('(references/brand-profiles.md)', skill)
        self.assertIn('默认配色为 `zhijunio`', skill)
        self.assertIn('默认配色：`zhijunio`', brand)
        self.assertIn('不自动添加 Logo、水印或文字', brand)
        rows = re.findall(r'^\| `([a-z]+)` \| [^|]+ \| `(#\w{6})` \| (\d+)% \|', brand, re.M)
        expected = {'primary': '#243B6B', 'secondary': '#9EC5FF', 'accent': '#4E8DFF',
                    'text': '#4E5563', 'surface': '#E9E9EC', 'background': '#F8F8F6'}
        self.assertEqual({role: color for role, color, _ in rows}, expected)
        self.assertEqual(sum(int(pct) for _, _, pct in rows), 100)
        self.assertNotIn('zhijunio', self.catalog('styles'))
        self.assertNotIn('zhijunio', self.catalog('scenarios'))
        self.assertIn('本次不使用品牌色', brand)
        self.assertIn('brand: none', brand)
        self.assertIn('默认角色：`zhijunio`', brand)
        self.assertIn('默认角色为 `zhijunio`', skill)
        self.assertIn('角色默认值独立于默认配色', brand)
        self.assertIn('character: none', brand)
        self.assertIn('用户另行指定的角色优先', brand)
        self.assertIn('无文字并不等于无角色', skill)
        self.assertIn('保留来源或原有效版本的角色选择', brand)
        self.assertIn('角色实际出现', (REF/'quality-review.md').read_text(encoding='utf-8'))
        for name in ('SKILL.md', 'references/brand-profiles.md', 'references/prompt-engineering.md', 'references/reference-images.md'):
            body = (ROOT/name).read_text(encoding='utf-8')
            self.assertNotRegex(body, r'角色仅在明确要求时纳入|角色不随默认配色自动出现|不自动添加 IP|仅在用户要求加入个人 IP 时启用')

    def test_single_character_reference_asset(self):
        import hashlib
        assets = ROOT / 'assets' / 'characters'
        expected = {'zhijunio-character-reference.png'}
        self.assertEqual({p.name for p in assets.iterdir()}, expected)
        asset = assets / 'zhijunio-character-reference.png'
        data = asset.read_bytes()
        self.assertTrue(data.startswith(b'\x89PNG\r\n\x1a\n'))
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         'f72021f9b2482ddb822df7867a820a4dccdb865d8e82f37f8b8ecd1e2ab0a2e5')
        for doc in (ROOT / 'SKILL.md', REF / 'brand-profiles.md', REF / 'reference-images.md'):
            self.assertIn('zhijunio-character-reference.png', doc.read_text(encoding='utf-8'))

    def test_character_identity_is_decoupled_from_rendering(self):
        docs = {
            'SKILL.md': ('唯一的[角色设定参考图]', '不继承其画风、背景、姿态、道具、构图、文字或版式'),
            'references/brand-profiles.md': ('仅用于识别角色身份与外观', '默认无眼镜', '不要求复制参考图中的背景、画风'),
            'references/reference-images.md': ('仅控制角色身份与默认外观', '不得复刻设定图中的多视图'),
            'references/prompt-engineering.md': ('唯一角色设定图作为身份参考', '不继承参考图的画风'),
            'references/quality-review.md': ('唯一角色设定图', '默认无眼镜', '视角排列'),
        }
        for name, tokens in docs.items():
            body = (ROOT / name).read_text(encoding='utf-8')
            for token in tokens:
                with self.subTest(file=name, token=token):
                    self.assertIn(token, body)
        self.assertEqual(list((ROOT / 'assets' / 'characters').iterdir()),
                         [ROOT / 'assets' / 'characters' / 'zhijunio-character-reference.png'])

    def test_palette_catalog_and_contrast(self):
        palette = (REF / 'palettes.md').read_text(encoding='utf-8')
        lines = [line for line in palette.splitlines() if re.match(r'^\| `[a-z0-9-]+` \|', line)]
        rows = {}
        roles = ('primary', 'secondary', 'accent', 'text', 'surface', 'background')
        def luminance(hex_color):
            rgb = [int(hex_color[i:i+2], 16)/255 for i in (1, 3, 5)]
            linear = [c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in rgb]
            return sum(c*w for c,w in zip(linear, (.2126,.7152,.0722)))
        def contrast(a, b):
            low, high = sorted((luminance(a), luminance(b)))
            return (high+.05)/(low+.05)
        for line in lines:
            parts = [part.strip() for part in line.strip('|').split('|')]
            self.assertEqual(len(parts), 9)
            id_ = parts[0].strip('`')
            self.assertNotIn(id_, rows)
            colors = [c.strip('`') for c in parts[2:8]]
            for c in colors:
                self.assertRegex(c, r'^#[0-9A-F]{6}$')
            rows[id_] = dict(zip(roles, colors))
            with self.subTest(palette=id_):
                for bg in ('background','surface'):
                    self.assertGreaterEqual(contrast(rows[id_]['text'], rows[id_][bg]), 4.5, bg)
        self.assertEqual(len(rows), 30)
        self.assertEqual(set(rows), {'zhijunio','morandi','macaron','cream','dopamine','memphis-colors','earth','forest','sage','sea-salt','klein-blue','business-blue-gray','ice-blue','neon-green','cyber-purple','black-gold','monochrome','black-white-red','black-yellow','blue-orange','red-green','terracotta','vintage-ink','kraft','traditional-chinese','blue-green-landscape','wabi-sabi-colors','amber','sunset','peach'})
        brand = (REF / 'brand-profiles.md').read_text(encoding='utf-8')
        brand_colors = dict(re.findall(r'^\| `([a-z]+)` \| [^|]+ \| `(#[0-9A-F]{6})` \|', brand, re.M))
        self.assertEqual(rows['zhijunio'], brand_colors)
        self.assertFalse(set(rows) & self.catalog('styles'))
        self.assertFalse(set(rows) & self.catalog('scenarios'))
        self.assertIn('(references/palettes.md)', (ROOT / 'SKILL.md').read_text(encoding='utf-8'))
        for token in ('palette: style', 'palette: auto', 'palette: none', 'appearance: auto', '角色独立', '角色固有肤色'):
            self.assertIn(token, palette)

    def test_educational_manga_and_panel_guidance(self):
        self.assertIn('educational-manga', self.catalog('styles'))
        family = (REF/'styles/animation-comics.md').read_text(encoding='utf-8')
        style = family.split('## educational-manga — 日系轻漫画风', 1)[1]
        for token in ('赛璐璐', '默认个人 IP', '独立色板', '无字', '单幅', '四格', '不强制出现'):
            self.assertIn(token, style)
        for file, tokens in {
            'visual-design.md': ('漫画分镜与角色叙事', '气泡尾部指向正确说话者', '不增加文字、空白气泡'),
            'workflows.md': ('跨格角色身份', '只要求故事板时'),
            'prompt-engineering.md': ('按格编号', '无字任务不生成对话气泡'),
            'quality-review.md': ('漫画（适用时）', '气泡归属'),
            'creative-presets.md': ('`educational-manga`',),
        }.items():
            body = (REF/file).read_text(encoding='utf-8')
            for token in tokens:
                self.assertIn(token, body)
        self.assertIn('不把日系轻漫画风绑定四格或知识科普', (ROOT/'SKILL.md').read_text(encoding='utf-8'))

if __name__ == '__main__':
    unittest.main()
