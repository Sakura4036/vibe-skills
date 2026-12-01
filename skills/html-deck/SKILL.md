---
name: html-deck
description: "Build teaching-style HTML slide decks with speaker notes and a presenter view. Use for training, tech talks or explainers for newcomers to a topic. Keywords: slides, deck, presentation, 幻灯片, 演示稿, 技术分享, 培训, 科普."
---

# html-deck

在 `_parts/*.html` 写页面，用 `build.py` 生成可在浏览器放映的 `index.html`。幻灯片呈现观众需要看的例子、过程和判断依据，讲者的解释写进每页的 notes。

## 工作流程

### 1. 读资料，定一个贯穿的例子

先确定听众已经知道什么，以及听完能回答哪个问题或完成哪个动作。例如，认识浏览器地址栏的听众，最后能从两行响应头判断再次访问时是否需要联网。再读各页涉及的官方文档、规范、源码、论文或用户提供的文件，核对名字、步骤和数字。

如果需要例子，全篇跟踪同一个虚拟项目、网址或场景，素材放进 deck 的 `_data/`。在页脚说明文件是实测记录、原文节选还是教学样本，实测记录附获取条件。

### 2. 写大纲

从开场的问题倒推最后一页如何回答。讲流程时，先让观众看清全程，再沿同一个例子讲每一步拿到什么、怎么判断、交给下一步什么。每页记下结论或问题、内容关系、版式、出现顺序和来源。用户要分轮讨论时先确认大纲；已有定稿或用户要求直接出稿时，沿用约定继续制作。

内容关系决定版式：

| 内容关系 | 版式 |
| --- | --- |
| 概念和例子、规则和真实文件 | 两栏，按方向键同步高亮 |
| 几个同级的东西 | 卡片网格，一次出现 |
| 多维比较 | 表格 |
| 判断和分支 | 树状图 / 流程图，标“是 / 否” |
| 过程 | SVG 动画，循环播放 |
| 数据 | 图表，图例完整 |
| 对话、交互 | 自动播放的聊天气泡 |

### 3. 生成 deck

默认生成可试讲的 12 页示例《同一张首页，第二次还要下载吗？》。命令在目标项目运行，先把 `SKILL_DIR` 换成本机安装的 skill 目录。

```bash
SKILL_DIR="/path/to/html-deck"
python3 "$SKILL_DIR/scripts/new_deck.py" ./browser-demo
```

制作自己的演示时，从带标题的封面开始。章节名按逗号分隔，正文页用 `data-part` 从 0 起对应章节。

```bash
python3 "$SKILL_DIR/scripts/new_deck.py" ./my-talk --no-demo --title "标题" --parts "开场,第一部分,第二部分,收尾"
```

```
<deck>/
├── _parts/00-head.html    标题、data-parts（章节名）
├── _parts/10-*.html       页面，按文件名顺序拼接；每个 part 顶部 <style> 放专用组件
├── _parts/99-tail.html    钩子（动画脚本）
├── _data/                 例子用到的真实文件，用 <!--FILE:_data/x.md--> 嵌进编辑器
├── img/                   截图
├── deck.css  deck.js      通用样式和运行时，一般不改
└── build.py  deck_html.py 拼接页面、嵌入素材并检查 notes
```

不要直接改 `index.html`，它每次构建都会被覆盖。

### 4. 做页面

每页按这个顺序：读这一页的资料 → 选版式 → 写标题 → 放内容 → 决定出现方式 → 写 notes → 写来源。

写之前先看 `references/patterns.md` 找对应的示例页和骨架。核心规则（完整清单和理由在 `references/rules.md`）：

- **浅色、克制**：白底黑字，品牌蓝只用来强调；颜色只用 `deck.css` 变量并按语义用（绿=对，红=错，琥珀=判断，灰=中性）；不用渐变色块、发光、侧边色条。
- **标题**：内容页一行，说结论或问题，`<em>` 标一个关键词。封面可断行，目录和章节页用短名称。标题后不加 info 图标。
- **骨架**：正文在标题下的剩余空间里，内容不满时上下居中；出处写页脚 `.src`；每页有 `<aside class="notes">`，口语完整句子。
- **字少**：不写口号、不在每块下面放说明段；补充信息放 `.info` tooltip。去掉说明文字后，布局和层级本身要能讲清楚。
- **卡片跟着内容走**：不把卡片拉高填空；两栏只用 `.body.eq / .mid / .top` 三种对齐；几块内容要有主次。
- **出现方式**：并列的一次出现（`.r`），要分开讲的逐步出现（`data-s`），过程循环播放（`seq`），对话自动播放（`chat`）。同一元素不同时用 `.r` 和 `data-s`。动画和钩子细节见 `references/motion.md`。
- **真实文件**：用浅色 `.vsl` 编辑器，内容用 `<!--FILE:…#步=行-->` 从 `_data/` 嵌入，配 `edhl` 逐步高亮；截图用 `.pin` 编号标注看哪里。
- **CSS**：part 专用 class 加统一前缀，避免和别的 part 互相覆盖；JS 里颜色用 `tok()`。

### 5. 构建和机械检查

```bash
python3 ./my-talk/build.py && python3 "$SKILL_DIR/scripts/check_deck.py" ./my-talk
```

`check_deck.py` 查得出的：缺 notes、标题带 info、`.r` 和 `data-s` 同用、对话加了 `data-s`、两栏没写对齐、写死的色值、渐变和侧边色条、跨 part 的 class 冲突、过长的标题。ERROR 必须清零，WARN 逐条判断。

### 6. 浏览器自查

```bash
cd ./my-talk && python3 -m http.server 8811 --bind 127.0.0.1
```

打开 `http://127.0.0.1:8811/index.html`，用 1600×900 的视口检查。可用 `Deck.show(页序号从 0 开始, 步)` 定位。顺着讲稿按方向键走过每次揭示与高亮，再倒退一步，看顺序、两栏对应和状态标签是否正确。对话和过程至少看完一轮，试用目录、复制、悬停等实际控件，检查遮挡、溢出和控制台错误。若交付 PDF，核对页数、顺序及动画最终状态。查完恢复视口并关闭本次启动的临时服务。

### 7. 独立审查

开一个新的子 agent，用 `references/review.md` 里的提示词逐页审查。它没有你写页面时的上下文，更接近第一次看的观众。FAIL 就改，把修改清单发回同一个子 agent 复审，直到 PASS。

## 讲的时候

← → 翻步翻页 · F 全屏 · S 讲者视图（新窗口：notes、计时、下一页，和主窗口同步）· N 底部备注 · D 深色（只给特殊场地用）· `#/5` 跳页 · `?full` 每页直接显示到最后一步。打印成 PDF：浏览器打印，每页 1920×1080，所有逐步内容都会显示。

## 换品牌色

默认的晓鹜蓝为 `#3572FF`。浅色主题的品牌色由 `deck.css` 的 `:root` 控制：`--blue` 为主色，`--blue-h` 为悬停色，`--blue-d`、`--blue-s`、`--blue-s2` 分别用于深色文字、浅底和浅描边。也要支持夜间投影时，一并检查 `.slide.night` 下对应的颜色。

## 参考文件

- `references/rules.md`：完整页面规则和每条的理由。做页面和审查都以它为准。
- `references/patterns.md`：版式和组件的骨架代码，对应示例页。
- `references/motion.md`：出现方式、内置钩子、怎么画过程动画、怎么写新钩子。
- `references/review.md`：独立审查和复审的提示词。
