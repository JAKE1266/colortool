# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-28

### 新增
- `parse_color()`:#rrggbb / #rgb 简写 / rgb() 函数 / 逗号元组 / 18 个 CSS 命名色,越界与非法明确报错
- `rgb_to_hsl()` / `hsl_to_rgb()`:整数量化互转(往返每通道误差 ≤ 1),越界校验
- `relative_luminance()` / `contrast_ratio()`:WCAG 2.x 公式,白对黑 21.00,AAA/AA/AA Large 分级
- `best_text_color()`:黑/白文字建议(取对比度高者);阈值语义:黑白覆盖全域,4.5 下必有可读方
- `lighten()` / `darken()`:HSL 亮度百分比调整,±100 钳位
- CLI:convert / contrast / text / lighten / darken,`--json` 全支持
- 24 个单元测试;GitHub Actions 构建真实 wheel 后于三系统 × 三 Python 版本 CI

### 修复
- CLI 标准流统一 UTF-8,旧编码控制台(如英文 Windows 的 cp1252)下中文输出不再崩溃

### 改进
- CI 构建真实 wheel 并离线安装,在仓库外运行已安装冒烟与全部测试;新增 cp1252 控制台回归测试
- sdist 包含更新日志与测试文件
