# 静态输出约定 v0.1.0

[B2B 询盘站](../SKILL.md) 的产物须满足以下约定。约定只规定结果，不规定用什么工具生成。[站点 SEO/GEO 检查](../../site-seo-geo-audit/references/scoring-rubric.md) 按同一口径评分。

## 目录与路由

- 路径 `/a/b/` 对应文件 `dist/a/b/index.html`；首页为 `dist/index.html`。
- `dist/404.html` 存在。未知路径应由托管环境返回真正的 404。
- 产物目录可随时重建，不直接手改；内容的来源是事实表和路由清单。

## 路由清单

`routes.json`，与产物一同交付：

```json
[
  {"path": "/", "kind": "home"},
  {"path": "/products/", "kind": "listing"},
  {"path": "/products/ax-100/", "kind": "product"},
  {"path": "/about/", "kind": "about"},
  {"path": "/contact/", "kind": "contact"},
  {"path": "/thank-you/", "kind": "thank-you", "indexable": false}
]
```

`indexable` 省略时为 true。导航、canonical 和 sitemap 都由这份清单生成。

## 每个应收录的页面

- 原始 HTML 中包含完整正文，不依赖脚本渲染。
- `<html lang>`、viewport、唯一的 `<title>` 和 meta description。
- 一个指向自身正式网址的绝对 canonical。
- 恰好一个 `<h1>`，小标题层级合理。
- Open Graph 的标题、描述和图片。
- 与页面真实内容一致的 JSON-LD：首页含组织实体（名称、网址，有官方资料页时加 sameAs）；非首页含面包屑；产品页含 Product 的名称和描述。没有真实数据的字段不输出，不为了标记而虚构价格、评价或评分。
- 站内链接使用真实路径的 `<a href>`，不使用 hash 路由。
- 图片有 alt、宽和高。

## 不应收录的页面

感谢页、草稿、占位和预览页带 `noindex`，且不进入 sitemap 和主导航。

## 站点级文件

- `robots.txt`：含 Sitemap 行，并写明对 AI 搜索爬虫和 AI 训练爬虫的处理。允许还是禁止由用户决定，默认做法是允许搜索类、训练类交用户选择，并在交付说明中写明。
- `sitemap.xml`：只列应收录页面的正式网址，使用绝对地址。

## 内容

- 产品页给出买家决策需要的事实：规格、适用范围、交付与起订信息等，以表格或列表呈现，数字带单位。
- 每页首段用一两句话直接说明这一页是什么、适合谁。
- 资料缺失处用统一、可搜索的占位标记，并列入交付清单。
- 多语言各有独立路径和译文；不存在对应页面时不输出 hreflang。

## 询盘

- 每个产品页有通向询盘的入口。
- 表单写明提交地址和方法；提交成功后进入感谢页。
- 页面源码中不出现密钥、令牌或内部地址。
