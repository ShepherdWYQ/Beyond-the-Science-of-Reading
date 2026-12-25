# GitHub Pages 项目站

目标地址为 https://shepherdwyq.github.io/Beyond-the-Science-of-Reading/ 。保留大小写和末尾斜杠。

## 切换前

1. 核对项目所在账号是否设置了继承到项目的自定义域名。若默认地址仍重定向到个人域名，请先确认原因，勿更改其他仓库。
2. 在 DNS 服务商处移除旧读本站子域名指向 GitHub Pages 的记录，确认公共 DNS 已生效。保留主域及其他子域记录。
3. 在本项目 Settings → Pages 中移除 Custom domain，核对默认地址和 HTTPS。不要提交 CNAME 文件。

## 构建与回读

使用本仓库现有的 GitHub Actions Pages 工作流。它会读取 Pages 返回的 base_path，因此在自定义域名解除后重新构建。发布分支须符合 Pages 环境许可。保留默认分支保护，临时许可用后恢复。

避免运行旧的域名选择、清理或部署脚本，它们仍包含旧域名设置。不要将配置备份作为当前配置。

发布后从仓库根目录运行以下命令。

```bash
python3 -I -B scripts/check_reader.py
python3 -I -B scripts/check_site.py --release
```

检查默认网址直接返回 200、目录和章节可导航、下载文件指纹一致、分享和规范网址使用项目路径，旧贡献页不再生成。确认旧子域名不再公开提供全文。
