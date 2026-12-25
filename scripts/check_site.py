"""Manual one-shot public site check. No credentials, writes or third-party URLs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from html.parser import HTMLParser
import json
import re
from time import monotonic
from urllib.parse import urljoin, urlsplit, unquote
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, build_opener
from xml.etree import ElementTree

BASE = "/Beyond-the-Science-of-Reading"
ROOT = "https://shepherdwyq.github.io" + BASE
PDF = "/downloads/beyond-reading-science-zh-CN.pdf"
DIGEST = "10e6c91a7677c49129b4179162842ecb1c0ed4c9c616a4bbe9222165c8aa7cdd"
BOOK = ("About-the-Author Acknowledgments Beyond-the-Science-of-Reading Dedication "
        "End-Matter Index Introduction Praise References Resources Study-Guide").split()
PAGES = {"/", "/SUMMARY.html", "/glossary.html", "/progress.html"}
PAGES.update("/chapters/" + part + ".html" for part in BOOK + [
    f"Chapter-{n}" for n in range(1, 10)])
ASSETS = {"/assets/book.svg", "/assets/leaves.svg", "/assets/reader.css"}
OLD = "/CONTRIBUTING.html"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def fetch(path):
    start = monotonic()
    try:
        with build_opener(NoRedirect).open(ROOT + path, timeout=15) as r:
            data = r.read(10_000_001)
            if r.status != 200 or not data or len(data) > 10_000_000:
                raise ValueError("响应异常或超过 10 MB")
            return data, r.headers.get("X-Robots-Tag", ""), monotonic() - start
    except HTTPError as exc:
        if path == OLD and exc.code in (404, 410):
            return b"removed", "", monotonic() - start
        return None, str(exc), monotonic() - start
    except Exception as exc:
        return None, str(exc), monotonic() - start


class Page(HTMLParser):
    def __init__(self, body):
        super().__init__()
        self.links, self.ids, self.meta, self.canon = [], set(), {}, []
        self.feed(body)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "meta":
            self.meta[a.get("name", a.get("property"))] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canon.append(a.get("href"))
        for k in ("href", "src"):
            if a.get(k):
                self.links.append(a[k])


def main():
    parser = argparse.ArgumentParser(description="检查正式站响应、索引、页面、内部链接及译本 PDF")
    parser.add_argument("--release", action="store_true", help="同时要求新版 SEO、声明和贡献页移除")
    args = parser.parse_args()
    expected = PAGES | ASSETS | {PDF, "/sitemap.xml"}
    if args.release:
        expected.update({"/assets/reader-share.png", OLD})
    errors, pages, descriptions = [], {}, set()
    with ThreadPoolExecutor(5) as pool:
        results = dict(zip(sorted(expected), pool.map(fetch, sorted(expected))))
    for path, (data, header, elapsed) in results.items():
        if not data:
            errors.append(f"{path} {header}")
            continue
        try:
            if path == OLD and data != b"removed":
                errors.append("贡献指南仍可公开访问")
            elif path == PDF:
                if not data.startswith(b"%PDF-") or sha256(data).hexdigest() != DIGEST:
                    errors.append("PDF 文件头或 SHA-256 与当前译稿不符")
            elif path == "/sitemap.xml":
                locations = {e.text for e in ElementTree.fromstring(data).findall(".//{*}loc")}
                for url in sorted({ROOT + p for p in PAGES | {PDF}} - locations):
                    errors.append("站点地图缺少 " + url)
                if args.release and ROOT + OLD in locations:
                    errors.append("站点地图仍包含贡献指南")
            elif path in PAGES:
                body = data.decode()
                pg = pages[path] = Page(body)
                meta = pg.meta
                if not all(x in body for x in ("<h1", "<main", "<title>", "</html>")):
                    errors.append(path + " 页面结构不完整")
                if re.search(r"\b(noindex|none)\b", " ".join([
                        header, meta.get("robots", ""), meta.get("googlebot", "")]), re.I):
                    errors.append(path + " 禁止索引")
                if args.release:
                    if OLD in body or "侵权联系与下架" not in body or "个人译稿" not in body:
                        errors.append(path + " 请检查页脚与版权说明")
                    desc = meta.get("description")
                    if not desc or desc in descriptions:
                        errors.append(path + " 摘要缺失或重复")
                    descriptions.add(desc)
                    if pg.canon != [ROOT + path] or meta.get("og:url") != ROOT + path:
                        errors.append(path + " 规范网址或分享地址异常")
                    if meta.get("og:image") != ROOT + "/assets/reader-share.png":
                        errors.append(path + " 分享封面异常")
                    schema = re.search(r'<script type="application/ld\+json">(.*?)</script>', body, re.S)
                    if not schema or json.loads(schema[1]).get("@type") != (
                            "Book" if path == "/" else "BreadcrumbList"):
                        errors.append(path + " 结构化数据异常")
            elif path.endswith(".png") and not data.startswith(b"\x89PNG\r\n\x1a\n"):
                errors.append(path + " PNG 格式异常")
            elif path.endswith(".svg") and not ElementTree.fromstring(data).tag.endswith("svg"):
                errors.append(path + " SVG 格式异常")
            elif path.endswith((".css", ".js")) and b"<html" in data.lower():
                errors.append(path + " 返回了 HTML")
        except (ValueError, ElementTree.ParseError, AttributeError) as exc:
            errors.append(f"{path} 解析失败 {exc}")
    total = 0
    for path, pg in pages.items():
        for link in pg.links:
            url = urlsplit(urljoin(ROOT + path, link))
            if url.netloc != urlsplit(ROOT).netloc:
                continue
            total += 1
            if not url.path.startswith(BASE + "/"):
                errors.append(f"{path} 引用缺少项目路径 {url.path}")
                continue
            target = unquote(url.path[len(BASE):])
            if target == OLD:
                if args.release:
                    errors.append(path + " 仍指向已移除的贡献页")
                continue
            if target not in results:
                errors.append(f"{path} 未纳入检查的站内路径 {target}")
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                errors.append(f"{path} 找不到锚点 {link}")
    slow = max(results, key=lambda p: results[p][2])
    print(f"响应符合预期 {sum(bool(v[0]) for v in results.values())}/{len(results)}，"
          f"页面 {len(pages)}/{len(PAGES)}，站内引用 {total}，最慢 {slow} {results[slow][2]:.2f}s")
    for e in sorted(set(errors)):
        print("错误", e)
    print(f"共 {len(set(errors))} 项问题。本次抽测不代表持续可用率、Google 收录。")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
