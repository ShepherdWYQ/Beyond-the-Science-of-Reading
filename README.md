# Beyond the Science of Reading（中文翻译项目）

《Beyond the Science of Reading: Connecting Literacy Instruction to the Science of Learning》中文翻译项目。

## 🌐 在线访问

**网站地址**: https://beyond-reading-science.wangyongqing.com

[全书目录](https://beyond-reading-science.wangyongqing.com/SUMMARY.html) · [下载简体中文 PDF](https://beyond-reading-science.wangyongqing.com/downloads/beyond-reading-science-zh-CN.pdf)

本译稿含 9 章、译名与原始题录并列的参考文献、索引和学习指南。人工智能辅助翻译，未获出版社审定。原书版权归原作者所有。

## 📚 关于本书

- **作者**: Natalie Wexler
- **出版社**: ASCD
- **出版日期**: 2025年1月21日
- **ISBN**: 978-1-4166-3356-3

## 🚀 快速开始

### 在线阅读
直接访问网站：https://beyond-reading-science.wangyongqing.com

### 本地开发
```bash
# 安装依赖
bundle install

# 启动本地服务器
bundle exec jekyll serve
```

### 检查读本

使用 Python 3.9 以上版本运行 `python3 scripts/check_reader.py` 检查章节、占位内容和内部路径。发布使用仓库的 GitHub Pages 工作流。

### 构建与验收简体中文 PDF

使用 Python 3.12，并安装 WeasyPrint 所需的系统库（包括 Pango）和 **Noto Sans CJK SC** 字体。在仓库根目录运行以下命令。构建会用 `chapters/` 中的中文稿**覆盖** `downloads/beyond-reading-science-zh-CN.pdf`，如需保留旧版，请先备份。

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install "WeasyPrint==70.0" "Markdown==3.11.5" PyYAML
python scripts/check_reader.py && python scripts/build_pdf.py
```

源文件检查会核对九章、目录链接、必需页面和本地路径，并筛查空正文、字数异常与占位文字。零错误只表示通过这些检查，外链、页内锚点和生成的 PDF 仍需另验。

打开生成的 PDF，确认中文可选取、无缺字，字体属性中显示已嵌入 Noto Sans CJK SC。抽查表格和分页，再分别点击目录和索引。目录应跳到对应章节，右侧数字对应译本页码。索引应跳到正文页边标注的原书页码。

## 📁 项目结构

```
├── _config.yml          # Jekyll 配置
├── _includes/           # 页面组件
├── _layouts/            # 页面布局
├── chapters/            # 翻译章节
├── scripts/             # 部署脚本
├── SUMMARY.md           # 目录
├── glossary.md          # 术语表
└── progress.md          # 翻译进度
```

## 🤝 参与贡献

查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何参与翻译。

## 📄 许可证

本翻译项目遵循原书的许可证条款，仅供学习交流使用。
