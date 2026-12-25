# Beyond the Science of Reading（中文翻译项目）

《Beyond the Science of Reading: Connecting Literacy Instruction to the Science of Learning》中文翻译项目。

## 🌐 在线访问

**网站地址**: https://shepherdwyq.github.io/Beyond-the-Science-of-Reading

[全书目录](https://shepherdwyq.github.io/Beyond-the-Science-of-Reading/SUMMARY.html) · [下载简体中文校订版 PDF（1.1）](https://shepherdwyq.github.io/Beyond-the-Science-of-Reading/downloads/beyond-reading-science-zh-CN.pdf)

本译稿含 9 章、译名与原始题录并列的参考文献、索引和学习指南。人工智能辅助翻译，未获出版社审定。原书版权归原作者所有。

## 📚 关于本书

- **作者**: Natalie Wexler
- **出版社**: ASCD
- **出版日期**: 2025年1月21日
- **ISBN**: 978-1-4166-3356-3

## 🚀 快速开始

### 在线阅读
直接访问网站：https://shepherdwyq.github.io/Beyond-the-Science-of-Reading

### 本地开发
```bash
# 安装依赖
bundle install

# 启动本地服务器
bundle exec jekyll serve
```

### 检查读本

使用 Python 3.9 以上版本运行 `python3 scripts/check_reader.py` 检查章节、占位内容和内部路径。发布使用仓库的 GitHub Pages 工作流，参阅[部署说明](DEPLOYMENT.md)。

### 构建与验收简体中文 PDF

使用 Python 3.12，并安装 WeasyPrint 所需的系统库（包括 Pango）和 **Noto Sans CJK SC** 字体。在仓库根目录运行以下命令。构建会用 `chapters/` 中的中文稿**覆盖** `downloads/beyond-reading-science-zh-CN.pdf`，如需保留旧版，请先备份。

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install "WeasyPrint==70.0" "Markdown==3.11.5" "qrcode==8.3.1" PyYAML
python scripts/check_reader.py && python scripts/build_pdf.py
```

源文件检查会核对九章、目录链接、必需页面和本地路径，并筛查空正文、字数异常与占位文字。零错误只表示通过这些检查，外链、页内锚点和生成的 PDF 仍需另验。

打开生成的 PDF，确认中文可选取、无缺字，字体属性中显示已嵌入 Noto Sans CJK SC。抽查表格和分页，再分别点击目录和索引。目录应跳到对应章节，右侧数字对应译本页码。索引应跳到正文页边标注的原书页码。

发布前请扫描封面二维码，确认它指向本项目的在线读本。如需替换仓库中的 PDF，请同步更新 `scripts/check_site.py` 中的 `DIGEST`，填写新版 PDF 的 SHA-256 值。

## 📁 项目结构

```
├── _config.yml          # Jekyll 配置
├── _includes/           # 页面组件
├── _layouts/            # 页面布局
├── chapters/            # 读本章节与附文
├── scripts/             # 检查与部署脚本
├── SUMMARY.md           # 目录
├── glossary.md          # 术语表
└── progress.md          # 译本说明与修订记录
```

## 勘误与贡献

发现错译、漏译、术语或排版问题，请参阅[勘误与贡献](CONTRIBUTING.md)，或在 [GitHub Issues](https://github.com/ShepherdWYQ/Beyond-the-Science-of-Reading/issues) 提供章节、原书页码或中文 PDF 页码及建议。

[译本说明与修订记录](https://shepherdwyq.github.io/Beyond-the-Science-of-Reading/progress.html) · [术语表](glossary.md) · [版本与版权](https://shepherdwyq.github.io/Beyond-the-Science-of-Reading/chapters/Beyond-the-Science-of-Reading.html)

本书为个人译稿，仅供学习参考。原书及译稿的相关权利归各自权利人所有。公开提供阅读和下载不代表授予转载或再分发许可。

如认为内容侵权，请[联系维护者申请下架](https://github.com/ShepherdWYQ/Beyond-the-Science-of-Reading/issues/new?title=%E7%89%88%E6%9D%83%E4%B8%8E%E4%B8%8B%E6%9E%B6%E8%AF%B7%E6%B1%82&body=%E8%AF%B7%E5%A1%AB%E5%86%99%E6%B6%89%E5%8F%8A%E7%9A%84%E9%A1%B5%E9%9D%A2%E7%BD%91%E5%9D%80%E6%88%96%20PDF%20%E9%A1%B5%E7%A0%81%E3%80%81%E6%B6%89%E5%8F%8A%E7%9A%84%E4%BD%9C%E5%93%81%E5%8F%8A%E5%B8%8C%E6%9C%9B%E9%87%87%E5%8F%96%E7%9A%84%E6%8E%AA%E6%96%BD%E3%80%82%E6%AD%A4%E5%A4%84%E5%85%AC%E5%BC%80%E5%8F%AF%E8%A7%81%EF%BC%8C%E8%AF%B7%E5%8B%BF%E6%8F%90%E4%BE%9B%E7%A7%81%E4%BA%BA%E8%81%94%E7%B3%BB%E6%96%B9%E5%BC%8F%E3%80%81%E8%AF%81%E4%BB%B6%E6%88%96%E6%8E%88%E6%9D%83%E6%96%87%E4%BB%B6%E3%80%82)。反馈公开可见，请勿上传证件、授权材料或私人联系方式。

## 手动巡检

在项目根目录使用 Python 3.9 或更高版本运行。命令只读取正式站公开资源，不需要登录，不设置定时任务。

- `python3 -I -B scripts/check_site.py` 检查 24 个读本页面、站内链接与锚点、样式和图标、站点地图及 PDF 指纹。
- `python3 -I -B scripts/check_site.py --release` 另查个人译稿声明、规范网址、分享图、结构化数据和摘要。贡献指南应只保留在 GitHub，旧网址应返回 404 或 410。

本站使用 GitHub Pages 项目路径 `/Beyond-the-Science-of-Reading/`。项目的抓取规则由主机根目录管理，本站地图位于 [sitemap.xml](https://shepherdwyq.github.io/Beyond-the-Science-of-Reading/sitemap.xml)。未启用 Google Analytics。更新 PDF 后请同步校验巡检脚本中的文件指纹。
