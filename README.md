<div align="center">

# 🍊 水豚噜噜 · 芒果橘子全家桶 (Antigravity Theme v5.1)

**2 组原生明暗自动配对（4 套零紫色纯黄橘主题）**  
**100% AI 原创 4 场景 48 帧动态壁纸 · 4 套专属 8 动作 3D 盲盒全身桌宠 & 徽章 Logo**

[![Version](https://img.shields.io/badge/version-5.1.0-FA8A24?style=flat-square)](./plugin.json)
[![CI Passing](https://github.com/XiaoyiYin/Antigravity-capybara-lulu-theme/actions/workflows/validate.yml/badge.svg)](https://github.com/XiaoyiYin/Antigravity-capybara-lulu-theme/actions/workflows/validate.yml)
[![MIT License](https://img.shields.io/badge/license-MIT-F5A623?style=flat-square)](./LICENSE)
[![Zero Purple](https://img.shields.io/badge/palette-Zero%20Purple-C24A05?style=flat-square)](#-亮点特色)
[![Bundle Size](https://img.shields.io/badge/bundle-2.37%20MiB-55943C?style=flat-square)](#-仓库结构)

![水豚噜噜 v5.1 动态演示](./docs/demo.gif)

![水豚噜噜 v5.1 全家福总览](./docs/preview.png)

</div>

---

## ✨ 亮点特色

- **2 组原生明暗自动配对（4 套零紫色纯黄橘主题）**：遵循同一 `label` 自动配对 `light` / `dark` 变体——在 **摸鱼日常**（温润奶油纸浅 / OLED 焦糖深黑）与 **橘子时光**（清透暖白元气浅 / 烘焙琥珀暖灯夜）两组预设间无缝随系统明暗切换。所有色值经脚本自动化检测：**零紫色色相**（HSL `S > 0.12` 时 `H` 绝不落入 `240°–335°`）。
- **护眼高对比度（实测全项达标）**：正文、卡片、主控按钮、代码高亮、链接、语义状态色及 18 项 Prism 语法 token 全部通过 `scripts/validate_plugin.py` 实测校验（浅色最小对比度 `>= 4.65:1`，深色最小对比度 `>= 6.65:1`）。
- **全套 100% AI 原创视觉资产**：全套 4 场景壁纸 + 8 动作 3D 桌宠 + 3D 徽章 Logo 均由 AI 100% 原创绘制，严格零紫色、光洁无鼻孔、双脚完整。
- **48 帧动态 Home 壁纸 & 护眼 Chat 伴读背景（100% AI 原创 3D 场景）**：4 张 16:9 抖音同风哑光粉雾黏土场景（芒果上班奶油木桌工位 / 橘子晴天暖木露台 / 暖灯听雨深焦糖木窗 / 橘灯加班 OLED 焦糖深夜书房），严格零冷蓝墙/蓝杯/青灰夜空；经网格坐标实测精确定位自然眨眼、暖白咖啡热气上升、日光金尘飘动、仅窗玻璃精准遮罩的琥珀落雨与台灯呼吸微动画，并配套贴合各主题底色（`#FAF2DE` / `#FFF9EB` / `#1E1710` / `#140F0A`）的护眼 Chat 伴读柔雾 veil。
- **4 套主题专属 8 动作抖音风 3D 盲盒全身桌宠 & 3D 徽章 Logo（100% AI 原创绘制）**：摒弃旧版共享挂件，现由 4 份独立 `chatColumn` SVG（`chat-column-work.svg` / `nightwork` / `sunny` / `rainy`）分别匹配专属首帧动作与氛围漂浮特效；**招手打招呼 / 抱大橘子笑 / 鼓腮叉腰哼 / 瘫坐吃香蕉 / 张嘴露大牙 / 软塌塌趴地摸鱼 / 佛系捧暖橘杯发呆 / 呆萌元气小蹦跳** 8 种同模 3D 动作随节拍轮播，哑光粉雾黏土质感、光洁无鼻孔、双脚完整、深色底零白边，支持 `prefers-reduced-motion` 无障碍减动效。
- **工程化与自动化门禁**：内置零依赖 Python 校验器 `scripts/validate_plugin.py` 与 GitHub Actions CI 工作流，自动校验清单白名单、SemVer、图片魔数/体积、SVG 安全与无外链、对比度、零紫色、Shell 脚本 LF 换行与 PowerShell AST 零错误。

---

## 🎨 2 组明暗自动配对主题一览（实测 WCAG 对比度）

> 以下对比度数值由 `python scripts/validate_plugin.py` 对当前 `themes/*.json` 实测得出（4 套主题均通过零紫色检测与全 18 项 Prism 语法 token 校核）。

| 配对组 (`label`) | 主题 ID | 模式 | 配色风格 | 正文 `fg/bg` | 卡片 `fg/card` | 主控 `pFg/pri` | 主色 `pri/bg` | 代码 `code/bg` | 注释 `cmt/bg` | 最低语法对比 |
| :--- | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **水豚噜噜 · 摸鱼日常** | `01-lulu-work` | 浅色 Light | 奶油纸 `#FAF2DE` · 橘棕 `#BA4805` | `13.64:1` | `14.45:1` | `5.23:1` | `4.69:1` | `5.54:1` | `4.78:1` | `4.69:1` |
| **水豚噜噜 · 摸鱼日常** | `04-lulu-nightwork` | 深色 Dark | OLED 焦糖 `#140F0A` · 橘灯 `#FA8A24` | `17.03:1` | `15.61:1` | `7.92:1` | `7.91:1` | `12.71:1` | `7.19:1` | `7.00:1` |
| **水豚噜噜 · 橘子时光** | `02-lulu-sunny` | 浅色 Light | 暖白 `#FFF9EB` · 甜橘 `#C24A05` | `14.38:1` | `14.84:1` | `4.91:1` | `4.68:1` | `5.34:1` | `4.83:1` | `4.68:1` |
| **水豚噜噜 · 橘子时光** | `03-lulu-rainy` | 深色 Dark | 烘焙琥珀 `#1E1710` · 暖金 `#F5A623` | `15.96:1` | `13.64:1` | `8.94:1` | `8.74:1` | `10.76:1` | `6.75:1` | `6.65:1` |

---

## 🐾 4 套专属 8 动作 3D 盲盒桌宠

每套主题自带专属 `chatColumn` SVG（严格 8 个内嵌 `<image>`，无外链、无 DTD、无 `class`+`transform` 冲突、含 `prefers-reduced-motion`）：

| 主题 | 专属 SVG 挂件 | 首帧招牌动作 | 专属漂浮氛围特效 |
| :--- | :--- | :--- | :--- |
| **摸鱼日常 · 浅** | `assets/chat-column-work.svg` | 佛系捧暖橘杯发呆 | 暖白咖啡热气上升 + 芒果金星 + 小橘子 |
| **摸鱼日常 · 深** | `assets/chat-column-nightwork.svg` | 软塌塌趴地摸鱼 | 暖橘台灯光球呼吸 + 漂浮 `Zzz` + 金色微尘 |
| **橘子时光 · 浅** | `assets/chat-column-sunny.svg` | 抱大橘子笑 | 阳光四芒星闪烁 + 暖光气泡 + 飘动鲜橘子与绿叶 |
| **橘子时光 · 深** | `assets/chat-column-rainy.svg` | 瘫坐吃香蕉 | 柔光琥珀小雨滴斜落 + 暖灯柔晕气泡 + 微光点 |

---

## 🚀 安装与卸载

### 一键安装 / 平滑升级（自动检测旧版本并重试下载）

**Windows (PowerShell 5.1 & 7+)：**
```powershell
irm https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/install.ps1 | iex
```

**macOS / Linux：**
```bash
curl -fsSL https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/install.sh | bash
```

> 安装脚本会自动识别已安装旧版本（输出 `Upgrading vX.Y.Z -> v5.1.0`），网络异常时最多自动重试 3 次，并干净替换 `plugin.json`、`themes/` 与 `assets/`（自动清理旧版废弃文件）。

### 一键卸载

**Windows (PowerShell)：**
```powershell
irm https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/uninstall.ps1 | iex
```

**macOS / Linux：**
```bash
curl -fsSL https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/uninstall.sh | bash
```

### 使用 Antigravity CLI (`agy`) 安装 / 本地校验

```bash
git clone https://github.com/XiaoyiYin/Antigravity-capybara-lulu-theme.git
python3 ./Antigravity-capybara-lulu-theme/scripts/validate_plugin.py --root ./Antigravity-capybara-lulu-theme --repo-mode
agy plugin install ./Antigravity-capybara-lulu-theme
```

### 手动下载 ZIP 安装

1. 点击右上角 **Code → Download ZIP** 并解压。
2. 将包含 `plugin.json`、`themes/`、`assets/` 的文件夹重命名为 `capybara-lulu-theme`，放入全局插件目录：
   - **Windows**：`%USERPROFILE%\.gemini\config\plugins\capybara-lulu-theme\`
   - **macOS / Linux**：`~/.gemini/config/plugins/capybara-lulu-theme/`

> 注意：UI 主题插件必须安装在全局 `~/.gemini/config/plugins/` 下，放入单个项目的 `.agents/plugins/` 不会注册到全局外观预设。

---

## 🎛️ 如何切换主题 / 恢复默认

1. 安装或升级后，如桌面端未立即刷新，请**重启一次 Antigravity**。
2. **推荐方式（系统设置）**：打开 **Settings → Appearance → Preset**：
   - 选择 **「水豚噜噜 · 摸鱼日常」**：随系统浅色/深色自动切换「奶油纸护眼浅 / OLED 焦糖深黑」；
   - 选择 **「水豚噜噜 · 橘子时光」**：随系统浅色/深色自动切换「清透暖白元气浅 / 烘焙琥珀暖灯夜」；
   - 随时选择 **`Default`** 即可恢复默认主题。
3. **插件页方式**：打开 **Customizations / Plugins → 水豚噜噜 · 芒果橘子全家桶 → Themes**，点击任意卡片的 **Apply**。

---

## 📁 仓库结构

```text
Antigravity-capybara-lulu-theme/
├── .github/workflows/validate.yml  # CI 自动化校验工作流
├── scripts/validate_plugin.py      # 零依赖主题与资产校验脚本
├── docs/
│   ├── demo.gif                    # 动态壁纸 + 3D 桌宠循环演示
│   └── preview.png                 # 全家福总览图
├── themes/                         # 2 组明暗自动配对（4 套主题 JSON）
│   ├── 01-lulu-work.json           # 摸鱼日常 · Light
│   ├── 02-lulu-sunny.json          # 橘子时光 · Light
│   ├── 03-lulu-rainy.json          # 橘子时光 · Dark
│   └── 04-lulu-nightwork.json      # 摸鱼日常 · Dark
├── assets/                         # 3D Logo、动态壁纸、伴读背景与 4 套专属 8 动作 SVG（核心总包 2.37 MiB）
│   ├── logo.png
│   ├── home-*.webp
│   ├── chat-*.webp
│   ├── chat-column-work.svg
│   ├── chat-column-nightwork.svg
│   ├── chat-column-sunny.svg
│   └── chat-column-rainy.svg
├── plugin.json                     # 插件清单（v5.1.0）
├── .gitattributes                  # 跨平台行尾与二进制媒体规则
├── install.ps1 / uninstall.ps1     # Windows 安装与卸载脚本（纯 ASCII）
├── install.sh / uninstall.sh       # macOS / Linux 安装与卸载脚本（严格 LF）
├── CHANGELOG.md                    # 版本变更记录
├── LICENSE                         # MIT License
└── README.md
```

---

## English Quick Start

A warm, **zero-purple** Capybara Lulu UI theme bundle for Google Antigravity (**v5.1.0**), featuring **2 native Light/Dark auto-paired presets (4 themes)** and a **100% AI-original visual suite**: 4 Douyin-style matte 3D clay 48-frame animated Home wallpapers (with precisely positioned blinking, coffee steam, window-masked amber rain, golden sun motes, and warm lamp breathing), eye-care **Chat reading backdrops**, a high-res **3D badge logo**, and **4 theme-exclusive 8-pose 3D blind-box mascots** (`chatColumn` SVG with per-theme floating effects and `prefers-reduced-motion`).

- **Install (Windows):** `irm https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/install.ps1 | iex`
- **Install (macOS / Linux):** `curl -fsSL https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/install.sh | bash`
- **Uninstall (Windows):** `irm https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/uninstall.ps1 | iex`
- **Uninstall (macOS / Linux):** `curl -fsSL https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/uninstall.sh | bash`
- **Switch:** Open **Settings → Appearance → Preset** and select **水豚噜噜 · 摸鱼日常** or **水豚噜噜 · 橘子时光** (auto-follows Light/Dark mode), or select **Default** to restore.

---

## 🙏 鸣谢与版权声明

- **全套视觉资产（4 场景 48 帧动态壁纸 + 4 套 Chat 伴读背景 + 8 动作 3D 盲盒全身桌宠 + 3D 徽章 Logo）**：100% AI 原创绘制，致敬抖音创作者 **「水豚噜噜⭕️」** 哑光粉雾黏土风格美学（严格零紫色、光洁无鼻孔、双脚完整）。
- 本仓库代码与配置以 [MIT License](./LICENSE) 开源（Copyright © 2026 XiaoyiYin）；角色形象及衍生壁纸素材仅限个人桌面美化与非商业学习交流使用，请勿用于任何商业用途。
- 如有任何版权或授权异议，请在 [Issues](https://github.com/XiaoyiYin/Antigravity-capybara-lulu-theme/issues) 中联系作者，核实后将第一时间处理。
