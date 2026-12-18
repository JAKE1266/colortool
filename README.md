> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit colortool** — 本仓库保留为历史参考。

# colortool

零依赖的颜色换算与 WCAG 对比度命令行工具:hex/rgb/hsl 三表示互转、相对亮度与对比度(白对黑恰 21)、文字用色建议(黑/白)、明暗调整。只依赖 Python 标准库。

## 特性

- **宽容解析** — `#ff8800` / `#f80` 简写 / `rgb(255,136,0)` / `255,136,0` / 命名色(`orange`、`navy` 等 18 个常用 CSS 色,大小写不敏感);越界通道与非法格式明确报错
- **三表示互转** — hex ↔ rgb ↔ hsl(整数量化:色相 0-360、饱和度/亮度 0-100),往返误差每通道 ≤ 1
- **WCAG 对比度** — 按 WCAG 2.x 相对亮度公式,白对黑恰为 21.00;对比度≥7 AAA、≥4.5 AA、≥3 AA Large,不足则"不合格"
- **文字用色建议** — 给背景色挑黑或白(取对比度更高者),同时给出双向比值;黑白覆盖全域,4.5 阈值下总有一方可读
- **明暗调整** — `lighten` / `darken` 按 HSL 亮度百分比移动,`±100` 钳位纯白/纯黑,越界报错
- **零依赖** — 仅标准库(colorsys / re / argparse)

## 安装

```bash
pip install .        # 本地安装
# 或直接运行
python -m colortool --help
```

## 使用

```bash
# 三种表示一起看
colortool convert #ff8800
colortool convert orange

# 对比度与 WCAG 等级
colortool contrast #ffffff #000000     # → 21.00(AAA)
colortool contrast gray silver         # → 不合格

# 背景上文字用黑还是白?
colortool text #ff8800                 # → black
colortool text navy                    # → white

# 明暗调整
colortool darken #ff8800 20
colortool lighten #ff8800 100          # → #ffffff

# JSON 供脚本消费
colortool convert #ff8800 --json
colortool contrast #fff #000 --json
```

### 输出示例

```text
$ colortool convert #ff8800
hex:#ff8800
rgb:rgb(255, 136, 0)
hsl:hsl(32, 100%, 50%)

$ colortool text #ff8800
背景 #ff8800 → 文字用 black(白 2.47 / 黑 8.49)

$ colortool contrast #ffffff #000000
#ffffff × #000000:对比度 21.00(WCAG AAA;AA 正文需 ≥ 4.5)
```

### API

```python
from colortool import (parse_color, rgb_to_hex, rgb_to_hsl, hsl_to_rgb,
                       contrast_ratio, best_text_color, lighten, darken)

rgb = parse_color("#f80")                       # (255, 136, 0)
rgb_to_hsl(rgb)                                 # (32, 100, 50)
contrast_ratio((255, 255, 255), (0, 0, 0))      # 21.0
best_text_color((255, 136, 0))                  # "black"
lighten((255, 136, 0), 100)                     # (255, 255, 255)
```

- `parse_color(text)` — 不识别或通道越界抛 `ValueError`
- `contrast_ratio(a, b)` — 无方向性,取亮暗排序;`best_text_color(bg, *, threshold=4.5)` — 黑白都低于阈值才抛 `ValueError`(4.5 下理论不可能,阈值可调)
- `lighten/darken(rgb, amount)` — amount ∈ [-100,100](取绝对值按方向应用),先校验再钳位

## 测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

24 个单元测试:七种解析形态与非法输入、hex/hsl 锚定值(#ff8800 → hsl(32,100%,50%))、HSL 往返容差、亮度锚定(白 1 / 黑 0)、对比度 21 与同色 1、黄底黑字/深蓝底白字、灰底阈值语义(4.5 必有一方可读,6 才双不达标)、明暗钳位 + CLI 端到端(convert/contrast/text/lighten/darken/JSON/错误处理、非 UTF-8 终端)。

## CI

GitHub Actions 构建 wheel/sdist 后,在 ubuntu-24.04 / windows / macos × Python 3.9 / 3.11 / 3.13 的九个组合中离线安装真实 wheel,并于仓库外运行已安装冒烟与全部测试。

## License

MIT

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
