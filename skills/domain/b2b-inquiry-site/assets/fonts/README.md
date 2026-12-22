# 字体

状态：**还没有放入字体文件。** `styles.css` 现在用系统字体，同一种风格在不同设备上的标题字形会不一样。

## 规则

- 字体只用自托管的文件，随站点一起发布。不从第三方字体服务加载。
- 只收开源许可的字体，许可文本和字体文件放在一起。Optima、Century Gothic、Arial Black 这类随系统或软件授权的字体不能放进来，也不能随站点分发。
- 每个文件登记来源、版本和内容固定值，换版本要重新核对。

## 计划放入的字体

都是 SIL Open Font License 1.1，来自 Fontsource 的发布包，只取拉丁字符子集。合计约 360 KB。等负责人同意下载后放入，并同时补上 `css/fonts.css` 和 `styles.css` 里的字体名。

| 字体 | 用在 | 发布包与版本 | 文件 | 大小 |
|---|---|---|---|---|
| Inter | 全部风格的正文；深蓝、极地的标题 | `@fontsource-variable/inter` 5.3.2 | `inter-latin-wght-normal.woff2` | 48 KB |
| JetBrains Mono | 蓝图的标题 | `@fontsource-variable/jetbrains-mono` 5.3.1 | `jetbrains-mono-latin-wght-normal.woff2` | 40 KB |
| Barlow Condensed | 锻造的标题 | `@fontsource/barlow-condensed` 5.3.1 | `barlow-condensed-latin-700-normal.woff2` | 22 KB |
| Source Serif 4 | 工坊的标题 | `@fontsource-variable/source-serif-4` 5.3.2 | `source-serif-4-latin-wght-normal.woff2`、`source-serif-4-latin-wght-italic.woff2` | 51 KB、52 KB |
| Nunito | 原野的标题 | `@fontsource-variable/nunito` 5.3.1 | `nunito-latin-wght-normal.woff2` | 39 KB |
| Space Grotesk | 碳黑的标题 | `@fontsource-variable/space-grotesk` 5.3.1 | `space-grotesk-latin-wght-normal.woff2` | 22 KB |
| Alegreya Sans | 陶土的标题 | `@fontsource/alegreya-sans` 5.3.1 | `alegreya-sans-latin-500-normal.woff2`、`alegreya-sans-latin-700-normal.woff2` | 24 KB、24 KB |
| Archivo Black | 信号的标题 | `@fontsource/archivo-black` 5.3.1 | `archivo-black-latin-400-normal.woff2` | 19 KB |
| Jost | 木紫的标题 | `@fontsource-variable/jost` 5.3.1 | `jost-latin-wght-normal.woff2` | 27 KB |

版本、许可和大小于 2026-12-23 从发布包的元数据核对，没有下载文件。

## 限制

- 只有拉丁字符。西欧语言的带音标字母多数在内，中欧、俄语、阿拉伯语等需要另取子集。
- 中文站不在此列。中文字体文件很大，默认用系统字体。
- 替换的三种字体（陶土、信号、木紫）与原先设想的 Optima、Arial Black、Century Gothic 只是气质接近，不是同一种字。
