<div align="center">

# 🍊 水豚噜噜 · 芒果橘子全家桶 (Antigravity Theme)

**纯正黄橘噜噜色 4 套主题（2 浅 + 2 深，零紫色）**  
**48 帧动态 Home 壁纸 · 柔和护眼 Chat 伴读背景 · 3D 盲盒级全身 Q 弹对话框桌宠**

[![Version](https://img.shields.io/badge/version-4.3.0-FA8A24?style=flat-square)](./plugin.json)
[![Themes](https://img.shields.io/badge/themes-2%20Light%20%2B%202%20Dark-FFB627?style=flat-square)](#-4-套纯正黄橘主题一览)
[![Zero Purple](https://img.shields.io/badge/palette-Zero%20Purple-C24C06?style=flat-square)](#-亮点特色)
[![Size](https://img.shields.io/badge/bundle-~1.76%20MiB-55943C?style=flat-square)](#-仓库结构)

![水豚噜噜主题预览](./docs/preview.png)

</div>

---

## ✨ 亮点特色

- **纯正黄橘噜噜色（零紫色）**：以奶油黄、芒果黄、橘子橘、焦糖棕为主调，搭配少量橘叶绿与柿子红作为成功/报错语义色，界面与代码语法高亮均通过 WCAG AA 护眼高对比度校核。
- **48 帧循环动态 Home 壁纸**：每套主题配备独立 WebP 动画（眨眼、咖啡热气、阳光浮尘、琥珀落雨与暖灯呼吸），底部渐隐无缝衔接主题底色。
- **柔和护眼 Chat 伴读背景**：对聊天区域做柔光模糊与中心阅读区提纯 veil，长时间看代码与长对话依然清爽清晰。
- **抖音官方风格 5 动作 3D 盲盒全身对话框桌宠**：自带浅/深双模式 SVG 挂件，锚定在对话框上方右侧边沿；**招手打招呼 / 抱大橘子笑 / 鼓腮叉腰哼 / 瘫坐吃香蕉 / 张嘴露大牙** 5 种同模动作随 **3.5 秒** Q 弹节拍无缝轮播，光洁无鼻孔、双脚完整、深色底零白边，支持 `prefers-reduced-motion` 无障碍减动效。
- **轻量自包含**：核心插件文件仅约 **1.76 MiB**，不含多余原图与外部资源引用。

---

## 🎨 4 套纯正黄橘主题一览

| 主题名称 | 模式 | 配色风格 | Home 动态壁纸 (48 帧) | Chat 伴读背景 | 正文 / 主色对比度 |
| :--- | :---: | :--- | :--- | :--- | :---: |
| **水豚噜噜 · 芒果上班计** | 浅色 Light | 奶油底 `#FFF9E8` · 芒果侧栏 `#FDEAB8` · 橘棕主色 `#C24C06` | `home-work.webp`（眨眼+热气+光尘） | `chat-work.webp` | `13.88:1` / `4.85:1` |
| **水豚噜噜 · 橘子晴天** | 浅色 Light | 暖白底 `#FFF8E6` · 蜜橘侧栏 `#FCE1BC` · 甜橘主色 `#C64D06` | `home-sunny.webp`（月牙眨眼+金尘） | `chat-sunny.webp` | `14.25:1` / `4.70:1` |
| **水豚噜噜 · 暖灯听雨** | 深色 Dark | 焦糖夜 `#1E1710` · 琥珀侧栏 `#2A2015` · 暖金主色 `#F5A623` | `home-rainy.webp`（琥珀落雨+暖灯呼吸） | `chat-rainy.webp` | `15.96:1` / `8.94:1` |
| **水豚噜噜 · 橘灯加班夜** | 深色 Dark | 烘焙棕 `#21160E` · 咖啡侧栏 `#2E1F13` · 橘灯主色 `#FA8A24` | `home-nightwork.webp`（暖灯加班+柔弧眨眼） | `chat-nightwork.webp` | `16.13:1` / `7.70:1` |

---

## 🚀 安装方式

### 方式一：一条命令一键安装（推荐）

**Windows (PowerShell)：**
```powershell
irm https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/install.ps1 | iex
```

**macOS / Linux：**
```bash
curl -fsSL https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/install.sh | bash
```

### 方式二：使用 Antigravity CLI (`agy`) 安装

```bash
git clone https://github.com/XiaoyiYin/Antigravity-capybara-lulu-theme.git
agy plugin validate --strict ./Antigravity-capybara-lulu-theme
agy plugin install ./Antigravity-capybara-lulu-theme
```

### 方式三：手动下载 ZIP 解压

1. 点击本页右上角 **Code → Download ZIP** 并解压。
2. 将解压后的文件夹（确认里面直接包含 `plugin.json`、`themes/`、`assets/`）重命名为 `capybara-lulu-theme`，放入全局插件目录：
   - **Windows**：`%USERPROFILE%\.gemini\config\plugins\capybara-lulu-theme\`
   - **macOS / Linux**：`~/.gemini/config/plugins/capybara-lulu-theme/`

> 注意：UI 主题插件必须安装在全局 `~/.gemini/config/plugins/` 下，放入单个项目的 `.agents/plugins/` 不会注册到全局外观预设。

---

## 🎛️ 如何切换主题 / 恢复默认

1. 安装完成后，如桌面端未立即刷新出新插件，**重启一次 Antigravity**。
2. **切换方式 A（插件页）**：打开 **Customizations / Plugins → 水豚噜噜 · 芒果橘子全家桶 → Themes**，点击任意主题卡片上的 **Apply**。
3. **切换方式 B（系统设置）**：打开 **Settings → Appearance → Preset**：
   - 切到 **Light** 可选择「芒果上班计」「橘子晴天」；
   - 切到 **Dark** 可选择「暖灯听雨」「橘灯加班夜」；
   - 随时选择 **`Default`** 即可恢复默认主题。
4. **查看动态壁纸与桌宠**：点击 **New chat**（Home 页）查看 48 帧动态壁纸；进入任意对话页即可看到对话框右上边沿的 3D 噜噜桌宠。
5. **卸载**：在插件页点击 **Uninstall**，或直接删除上述 `capybara-lulu-theme` 文件夹。

---

## 📁 仓库结构

```text
Antigravity-capybara-lulu-theme/
├── plugin.json                  # 插件清单（含 author / repository / suggestedPrompts）
├── install.ps1                  # Windows 一键安装脚本
├── install.sh                   # macOS / Linux 一键安装脚本
├── docs/
│   └── preview.png              # 仓库高清预览头图
├── themes/                      # 4 套纯黄橘主题配置 JSON
│   ├── 01-lulu-work.json
│   ├── 02-lulu-sunny.json
│   ├── 03-lulu-rainy.json
│   └── 04-lulu-nightwork.json
└── assets/                      # 动态壁纸、伴读背景与 3D 桌宠 SVG（~1.73 MiB）
    ├── logo.png
    ├── home-*.webp
    ├── chat-*.webp
    ├── chat-column-lulu.svg
    └── chat-column-lulu-dark.svg
```

---

## English Quick Start

A warm, **zero-purple** Capybara Lulu UI theme bundle for Google Antigravity featuring **4 themes (2 Light + 2 Dark)**, **48-frame animated Home wallpapers**, soft **Chat reading backdrops**, and a **5-pose Douyin-style matte 3D clay mascot** (`chatColumn` SVG: waving, hugging orange, pouting on hips, banana slump, and big-tooth grin) synced to a 3.5s bounce beat beside the chat column.

- **Windows:** `irm https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/install.ps1 | iex`
- **macOS / Linux:** `curl -fsSL https://raw.githubusercontent.com/XiaoyiYin/Antigravity-capybara-lulu-theme/main/install.sh | bash`
- **Apply:** Restart Antigravity if needed, then pick any preset under **Settings → Appearance → Preset** (or click **Apply** on the plugin card).

---

## 🙏 鸣谢与版权声明

- 壁纸视觉灵感与原图参考源自抖音创作者 **「水豚噜噜⭕️」** 与 **「@最爱噜噜」**。
- 本仓库仅用于个人桌面美化与非商业学习交流；请勿将其中角色形象及素材用于任何商业用途。
- 如有任何版权或授权异议，请在 [Issues](https://github.com/XiaoyiYin/Antigravity-capybara-lulu-theme/issues) 中联系作者，核实后将第一时间移除相关内容。
