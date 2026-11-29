# 用好电脑 {#using-a-computer}

> [零基础入门](../) › 用好电脑

键盘与打字、操作系统界面、文件与目录、安装软件与常用快捷键。

## 这一章能判断什么 {#_1}

每天要做的是打字、找文件、安装工具、在窗口之间切换。这些基本功熟了以后，学命令行和写代码时才可以把注意力放在要做什么，而不是怎么点。前置是 [认识计算机](../01-what-is-a-computer/)。[Linux 与 Shell](../../cs-basics/03-linux-shell/) 会用命令行做这里在图形界面里做的事。

## 适用条件 {#_2}

图形界面里，文件名中的空格和中文通常能打开。到了命令行，空格要加引号，有些工具还会出错，所以学习编程时文件名只用英文字母、数字、`-` 和 `_`。Windows 默认隐藏扩展名；在资源管理器里打开「文件扩展名」，才能看出 `报告.pdf.exe` 这类伪装。安装时优先软件官网和系统自带的应用商店。搜索结果里的「高速下载」常常捆绑广告软件。要重复安装或升级时，用包管理器从官方仓库装，而不是从搜索页下载。

## 知识要点 {#_3}

### 键盘与打字 {#_4}

- **基准键位**：左手食指放 `F`、右手食指放 `J`（这两个键上有小凸起），其余手指依次排开，每个手指负责固定的一列。
- **先准后快**：前两周只追求不看键盘、不出错，速度自然会上来。
- **程序员常用符号**要专门练：`{ } [ ] ( ) < > ; : " ' / \ | _ - = + * & ^ % $ # @ !`，写代码时它们和字母一样多。
- 中文输入法要会快速切换中英文（常见是 `Shift` 键），写代码时一律用英文标点，中文全角符号 `，；（）` 会让程序报错。

### 文件、目录与路径 {#_5}

文件系统是一棵树：最顶层是根，下面是一层层的目录（文件夹），文件挂在目录里。

| 系统 | 根 / 起点 | 用户目录示例 | 分隔符 |
|------|-----------|--------------|--------|
| Windows | 盘符 `C:\` | `C:\Users\alice\Documents` | `\` |
| macOS | `/` | `/Users/alice/Documents` | `/` |
| Linux | `/` | `/home/alice/Documents` | `/` |

- **绝对路径**从根开始写全，在哪儿用都指向同一个位置。
- **相对路径**从「当前所在目录」出发：`.` 表示当前目录，`..` 表示上一级。例如当前在 `Documents`，`../Downloads` 就是同级的 `Downloads`。
- **扩展名**（`.txt`、`.jpg`）告诉系统用什么程序打开文件。Windows 默认隐藏扩展名，建议在资源管理器「查看」里打开「文件扩展名」，否则容易被 `报告.pdf.exe` 这类伪装文件骗到。
- 给文件和目录起名时，学习编程阶段建议只用英文字母、数字、`-` 和 `_`，不要用空格和中文，后面在命令行里会省很多麻烦。

### 安装与卸载软件 {#_6}

- **优先官方渠道**：软件官网、系统自带应用商店（Microsoft Store、Mac App Store）。搜索引擎里的「高速下载」按钮常常捆绑广告软件。
- **常见安装包**：Windows 的 `.exe`、`.msi`；macOS 的 `.dmg`（打开后把应用拖进「应用程序」）、`.pkg`；Linux 用发行版的软件包。
- **卸载**走系统设置（Windows「设置 → 应用」、macOS 把应用拖到废纸篓），不要直接删安装目录。
- **包管理器**用一条命令安装软件，是程序员的常用方式：

```bash
# Windows 10 / 11（winget，在 PowerShell 或终端中运行）
winget install --id Git.Git -e

# macOS（需要先按 brew.sh 的说明安装 Homebrew）
brew install git

# Debian / Ubuntu Linux
sudo apt install git
```

### 压缩包 {#_7}

`.zip` 是各系统都能直接打开的压缩格式；`.7z`、`.rar` 需要额外软件；`.tar.gz` 在 Linux 和 macOS 上常见。解压前先看清楚会解到哪个目录，避免把几百个文件撒在桌面上。

### 常用快捷键 {#_8}

| 功能 | Windows | macOS |
|------|---------|-------|
| 复制 / 剪切 / 粘贴 | `Ctrl` + `C` / `X` / `V` | `Cmd` + `C` / `X` / `V` |
| 撤销 / 重做 | `Ctrl` + `Z` / `Ctrl` + `Y` | `Cmd` + `Z` / `Cmd` + `Shift` + `Z` |
| 全选 / 保存 / 查找 | `Ctrl` + `A` / `S` / `F` | `Cmd` + `A` / `S` / `F` |
| 切换应用 | `Alt` + `Tab` | `Cmd` + `Tab` |
| 打开文件管理器 | `Win` + `E` | 在 Dock 点「访达」 |
| 全局搜索 | `Win`（直接输入） | `Cmd` + `Space` |
| 截图 | `Win` + `Shift` + `S` | `Cmd` + `Shift` + `4` |
| 锁屏 | `Win` + `L` | `Ctrl` + `Cmd` + `Q` |

> [!TIP]
> 每周只刻意练 3 个新快捷键，用一周后就会变成肌肉记忆。浏览器里的 `Ctrl` / `Cmd` + `L`（跳到地址栏）、`T`（新标签页）、`W`（关闭标签页）也非常常用。

### 备份 {#_9}

重要文件至少有两份，放在不同地方（例如电脑 + 云盘或移动硬盘）。常说的「3-2-1 原则」是：3 份副本、2 种介质、1 份异地。写代码的文件以后用 [Git](../../cs-basics/04-git/) 管理并推送到 GitHub，也是一种备份。

## 常见误区 {#_10}

- **把所有文件都放在桌面或「下载」里**：时间一长找不到东西。按「项目 / 年份 / 类型」建目录，下载后立即归档。
- **在文件名里用空格和中文**：图形界面没问题，到了命令行要处处加引号，有些工具还会出错。
- **一路点「下一步」安装**：很多安装程序默认勾选了附带软件，注意看每一页。
- **用 `Ctrl` + `C` / `V` 却不会撤销**：误操作后第一反应应该是 `Ctrl` / `Cmd` + `Z`，而不是手动修复。

## 实践任务 {#_11}

1. 在 TypingClub 或 Monkeytype 上做一次测速，记下起点速度；之后每天练 15 分钟，两周后再测一次。
2. 打开文件扩展名显示，在「文档」下建立 `learning/getting-started/` 目录，写下它的绝对路径。
3. 用包管理器（winget、Homebrew 或 apt）安装一个软件，例如 Git 或 VS Code，再用系统设置卸载一个不用的软件。
4. 把一个文件夹压缩成 `.zip`，发给自己（邮件或网盘），再下载解压到另一个目录。
5. 在「我的电脑说明书」里补充：常用软件清单、目录整理规则、你最常用的 10 个快捷键。

## 资料索引 {#_12}

- [Windows 中的键盘快捷方式](https://support.microsoft.com/zh-cn/windows/windows-%E7%9A%84%E9%94%AE%E7%9B%98%E5%BF%AB%E6%8D%B7%E6%96%B9%E5%BC%8F-dcc61a57-8ff0-cffe-9796-cb9706c75eec) — 微软官方快捷键大全（中文）
- [Mac 键盘快捷键](https://support.apple.com/zh-cn/102650) — Apple 官方快捷键说明（中文）
- [LearnFree: Windows Basics](https://www.learnfree.org/series/windows-basics) 和 [macOS Basics](https://www.learnfree.org/series/macos-basics) — GCFGlobal 的免费系统入门：桌面、文件、设置（英文）
- [使用 WinGet 安装和管理应用程序](https://learn.microsoft.com/zh-cn/windows/package-manager/winget/) — 微软官方 winget 文档（中文）
- [TypingClub](https://www.typingclub.com/) — 免费的分级打字课程，适合从指法学起
- [Monkeytype](https://monkeytype.com/) — 简洁的打字测速网站，可练标点和数字

## 检查 {#_13}

先独立作答，再展开参考答案核对。

1. 【单选】当前目录是 `/home/alice/Documents`，相对路径 `../Downloads` 指向：
    - A. `/home/alice/Documents/Downloads`
    - B. `/home/alice/Downloads`
    - C. `/home/Downloads`
    - D. `/Downloads`
2. 【简答】为什么建议在 Windows 上打开「显示文件扩展名」？

<details markdown><summary>参考答案</summary>

1. B — `..` 回到上一级 `/home/alice`，再进入 `Downloads`。
2. 能看清文件的真实类型，避免把 `xxx.pdf.exe` 这类伪装的可执行文件当成文档打开。

</details>
---

← [上一节：认识计算机](../01-what-is-a-computer/) · [返回 零基础入门](../) · [下一节：互联网常识](../03-internet-basics/) →
