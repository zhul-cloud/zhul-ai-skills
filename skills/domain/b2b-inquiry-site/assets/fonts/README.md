# 字体

自托管的开源字体，共 11 个文件，360 KB。负责人 2026-12-23 同意后下载放入。样式文件是 `css/fonts.css`，每种风格在 `css/styles.css` 里把对应的字体排在最前，后面跟着系统字体作为退路。

## 规则

- 字体只用自托管的文件，随站点一起发布。不从第三方字体服务加载。
- 只收开源许可的字体，许可文本和字体文件放在一起。Optima、Century Gothic、Arial Black 这类随系统或软件授权的字体不能放进来，也不能随站点分发；它们只作为系统字体的名字留在退路里。
- 每个文件登记来源、版本和校验值，换版本要重新核对并更新安装器里的固定值。
- 文件原样使用，不改名、不再取子集、不改内容。

## 清单

全部是 SIL Open Font License 1.1，许可文本在 [licenses/](licenses/)，每个字体家族一份。九份许可里都没有声明保留字体名。文件来自 Fontsource 的发布包，经 jsDelivr 取得，只含拉丁字符子集；下载时逐个核对了发布包登记的 SHA-256 和文件大小。

| 字体 | 用在 | 发布包与版本 | 文件 | 字节 | SHA-256 |
|---|---|---|---|---|---|
| Inter | 全部风格的正文；深蓝、极地的标题 | `@fontsource-variable/inter` 5.3.2 | `inter-latin-wght-normal.woff2` | 48,368 | `7607354f1c7c3affaa83d5efbc70b35528d5f4a9d2976f5537c21a5ffc9caa90` |
| JetBrains Mono | 蓝图的标题 | `@fontsource-variable/jetbrains-mono` 5.3.1 | `jetbrains-mono-latin-wght-normal.woff2` | 40,404 | `18be452724bfdc236c074ca94a249a7f41a86752c7d04ab258ce9ed5651f6a7e` |
| Barlow Condensed | 锻造的标题 | `@fontsource/barlow-condensed` 5.3.1 | `barlow-condensed-latin-700-normal.woff2` | 22,444 | `3787a5a419171630e6890cfa47c4da067474d005cd0ff8dc11ec090fdc3ee2b8` |
| Source Serif 4 | 工坊的标题，含斜体 | `@fontsource-variable/source-serif-4` 5.3.2 | `source-serif-4-latin-wght-normal.woff2` | 50,936 | `382475f38242c52d42a3e5ff8dc69b5d73f10d0d21e4550b5fe232984688779a` |
| Source Serif 4 | 工坊的标题，含斜体 | `@fontsource-variable/source-serif-4` 5.3.2 | `source-serif-4-latin-wght-italic.woff2` | 51,576 | `b4f56ddc9873487f1c9a3ad5bbce31982fe89b951f57e4604f62b4c8a540fb19` |
| Nunito | 原野的标题 | `@fontsource-variable/nunito` 5.3.1 | `nunito-latin-wght-normal.woff2` | 39,128 | `ba344451eab25b217a165363b1982048a5e5830a0daf36577973955a04cac793` |
| Space Grotesk | 碳黑的标题 | `@fontsource-variable/space-grotesk` 5.3.1 | `space-grotesk-latin-wght-normal.woff2` | 22,288 | `0640890476fc1198ab4de571fb658de443c4d85b66466ec09534a8737ab1ce9d` |
| Alegreya Sans | 陶土的标题和导语 | `@fontsource/alegreya-sans` 5.3.1 | `alegreya-sans-latin-500-normal.woff2` | 23,928 | `55b61d22cc7afd0bca94d17a84f0e92963b8f5216dbfbde56b2f6cf530c9b2dd` |
| Alegreya Sans | 陶土的标题和导语 | `@fontsource/alegreya-sans` 5.3.1 | `alegreya-sans-latin-700-normal.woff2` | 23,976 | `5acd19a588614d23e52b741a21dd8555178ab4932c3195c6d8fb4b296f84acae` |
| Archivo Black | 信号的标题 | `@fontsource/archivo-black` 5.3.1 | `archivo-black-latin-400-normal.woff2` | 18,604 | `25f33e61cf995abd6be62931cf03bf427286259177b43618cc410ee0157cfd30` |
| Jost | 木紫的标题 | `@fontsource-variable/jost` 5.3.1 | `jost-latin-wght-normal.woff2` | 26,576 | `7726a5cd6f3c0e876c028ea2a643d45f7aad4b0f164b70966c669f4a4668f4b9` |

## 怎么用

- 把本目录的 `.woff2` 文件和 `licenses/` 复制到站点的 `assets/fonts/`，在页面里把 `assets/css/fonts.css` 排在 `base.css` 之前引入。
- 浏览器只会下载页面实际用到的字体，所以全部复制也不会让访客多下载。想让产物更小，可以只留本站风格用到的文件，并删掉 `fonts.css` 里其余的段落。
- 不引入 `fonts.css` 时，样式自动退回系统字体，页面照常可用。

## 限制

- 只有拉丁字符。西欧语言的带音标字母多数在内；中欧语言、俄语、阿拉伯语等不在内，这些文字会退回系统字体，需要时另取子集。
- 中文站不在此列。中文字体文件很大，默认用系统字体。
- “陶土”“信号”“木紫”用的 Alegreya Sans、Archivo Black、Jost 与原先设想的 Optima、Arial Black、Century Gothic 只是气质接近，不是同一种字。
- Barlow Condensed 只放了 700 一个字重，Alegreya Sans 只放了 500 和 700，Archivo Black 只有一个字重；其余是可变字体，字重可以连续取值。
- 字体加载完成前先显示系统字体，换字时标题宽度会有一次变化。没有测过这对版面跳动的影响。
