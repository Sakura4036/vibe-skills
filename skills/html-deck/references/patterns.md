# 版式和组件

`assets/template/_parts/10-demo.html` 里每种版式各有一页能跑的示例。照着改比从零写快，也不容易违反规则。下面按“内容关系 → 示例页 → 骨架”列出。

## 页面外壳

```html
<section class="slide" data-title="唯一的页名" data-part="1">
  <h2 class="t r">结论或问题，<em>关键词</em></h2>
  …正文…
  <div class="src">来源：…</div>
  <aside class="notes">讲者口语，完整句子。</aside>
</section>
```

- `data-title` 必须唯一，`data-jump` 和讲者视图靠它找页。
- `data-part` 是 `<body data-parts>` 里的序号，决定左上进度。
- `data-hook="名字"` 挂钩子，多个用空格：`data-hook="seq edhl"`。
- `data-steps="n"` 覆盖步数（钩子按步做事但页面里没有 `data-s` 时要写）。
- `data-cover` 隐藏左上进度和页码，只给封面用。

## 版式

| 内容关系 | 示例页（data-title） | 要点 |
| --- | --- | --- |
| 封面 | 封面 | `.cover-s` + `<canvas>` + `data-hook="cover"` |
| 目录 | 目录 | `.toc` 列表，`data-jump` 跳章节页 |
| 章节页 | 01 首次连接 | `.secl` + `.num` + `.subs` 卡片，`data-hook="flow"` |
| 几个同级的东西 | 四个角色 | `.grid.g3/.g4` 卡片网格，`.r` 一次出现 |
| 过程 | 握手时序 | SVG + `.seq` + `data-t`，循环播放 |
| 数据 | 往返次数 | 图例完整；条形图用 CSS 宽度，复杂图用 SVG + `tok()` |
| 多维比较 | 协议对比 | `.tbl`，同类列等宽，表头短 |
| 规则和真实文件 | 响应头 | `.glist` + `.vsl` + `edhl`。示例左侧为短列表，用 `.body.mid` 居中；两侧都需要等高时用 `.body.eq` |
| 判断和分支 | 缓存判断 | 节点 `.node.q`，连线上标“是 / 否”，按分支 `data-s` |
| 对话 | 自己验证 | `.chatbox` + `data-hook="chat"`，其他内容 `data-s="1"` |
| 收尾 | 回顾 | 3 张卡片并列结论，不写口号 |

### 规则和真实文件（edhl）

```html
<section class="slide" data-title="…" data-hook="edhl" data-steps="2">
  <h2 class="t r">…</h2>
  <div class="body eq">
    <div class="glist f1 r" style="margin:auto 0">
      <div data-g="1"><b>规则一</b><span>一句话</span></div>
      <div data-g="2"><b>规则二</b><span>一句话</span></div>
    </div>
    <div class="vsl wrap f1 r">
      <div class="vbar"><i></i><i></i><i></i><span>spec.md — 项目名</span></div>
      <div class="vtabs"><div class="vtab"><b>M↓</b>spec.md</div></div>
      <div class="vcrumb">docs › spec.md</div>
      <div class="vcode"><!--FILE:_data/spec.md#1=3-4;2=9--></div>
    </div>
  </div>
</section>
```

`#步号=行号` 让 build.py 给对应行加 `data-g`，按方向键时规则和文件里的行一起高亮，编辑器自动滚到高亮行。一行属于多步时写多次。

带资源管理器的编辑器：

```html
<div class="vsl">
  <div class="vbar"><i></i><i></i><i></i><span>项目名</span></div>
  <div class="vmain">
    <div class="vexp"><div class="vexh">EXPLORER</div>
      <div class="ti" style="--d:0">docs</div>
      <div class="ti md cur" style="--d:1">spec.md</div>
    </div>
    <div class="vpane">
      <div class="vtabs"><div class="vtab"><b>M↓</b>spec.md</div></div>
      <div class="vcode"><!--FILE:_data/spec.md--></div>
    </div>
  </div>
</div>
```

节选：中间省略的地方放一行 `<div class="vl fold"><span class="fd">⋯ 省略 20 行</span></div>`（不能用 FILE 时手写 `.vl` 行）。

### 截图加标注

```html
<div class="shot zoom" style="width:900px;height:560px">
  <img src="img/xxx.png" alt="">
  <span class="pin" style="left:120px;top:80px" data-s="1">1</span>
</div>
```

编号和旁边的说明列表对应，逐步出现。`.zoom` 点击放大。

### 悬停联动

```html
<div class="body mid linked">
  <div class="col"><div class="card lift" data-link="a">左边的 A</div></div>
  <div class="col"><div class="card" data-link="a">右边对应 A</div></div>
</div>
```

### 判断和分支

用 CSS grid 排节点（见示例页“缓存判断”），连线和“是 / 否”标签写在节点之间。分支多、要画斜线时改用 SVG，线用 `stroke:var(--ink4)`，标签用 `.yes` / `.no-lbl`。

### 对话

```html
<section class="slide" data-title="…" data-hook="chat" data-steps="1">
  <h2 class="t r">…</h2>
  <div class="body mid">
    <div class="chatbox r" style="width:820px;flex:none;height:510px">
      <div class="msg me">问题</div>
      <div class="msg ai">回复</div>
      <div class="msg sys">⎿ 工具调用：结果</div>
      <div class="msg done">结论</div>
    </div>
    <div class="col f1" data-s="1">…按键后出现的内容…</div>
  </div>
</section>
```

`.chatbox` 用了 `contain:size`，必须给高度（`height:100%` 或具体像素）。

## 组件速查

| 组件 | class | 说明 |
| --- | --- | --- |
| 卡片 | `.card` · `.card.blue` · `.card.bad` · `.lift` | 强调用 `.blue`；失败用 `.bad` |
| 卡片文字 | `.k` 标题 · `.s` 一句话 · `.n` 编号 · `.chips > .chip` 例子 | |
| 命令 | `.cmd` | 点击复制，`data-copy` 可覆盖复制内容 |
| 标签 | `.tag.ok/.no/.am/.gr/.bl` | 语义色 |
| 补充信息 | `.info > .tip`，`.below` `.left` 改方向 | 不放在 `.t` 里 |
| 出处 | `.src` | 页脚，`.notes` 前面 |
| 表格 | `.tbl`，`.c` 居中，`tr.gon` 高亮 | |
| 节点 | `.node` · `.node.q` 判断 · `.node.go` 结果 | |
| 截图 | `.shot` · `.shot.contain` · `.zoom` · `.pin` | |
| 网格 | `.grid.g2/.g3/.g4` | |
| 两栏 | `.body.eq/.mid/.top`，列用 `.col` `.f1` | |
| 编辑器 | `.vsl` · `.wrap` · `.big` | |
| 对话 | `.chatbox > .msg.me/.ai/.sys/.done` | |
| 线条动画 | SVG `path.draw`（进场描线），`path.draw[data-s]`（按步描线） | |

## 键盘

← → 翻步和翻页 · Home/End · F 全屏 · N 底部备注 · S 讲者视图（新窗口，显示 notes、计时、下一页，和主窗口同步）· D 深色 · Esc 关闭。URL `#/5` 跳到第 5 页，`?full` 打开时每页显示到最后一步（截图检查用）。
