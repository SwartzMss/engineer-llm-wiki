# Document Parser

Engineer LLM Wiki 的 Ingest / Update 与 Engineer Wiki Web 的 DeepQuery 共用同一套文档解析实现，避免每个 Skill 自己解包 Office 文件或生成不可复核的纯文本。

解析器实现位于 [engineer-wiki-web](https://github.com/SwartzMss/engineer-wiki-web) 的 `backend/engineer_wiki_web/document_parser.py`，命令入口为 `engineer-wiki-document`。

## 能力检查与提前告知

Init 轻量发现 DOCX 后就检查解析能力，并告知用户是否可用及受影响功能。终端直接调用 Ingest、Update、DeepQuery 或文档 Evidence 核验且没有有效的初始化检查结果时，在使用前补做检查。

在选定的 `engineer-wiki-web` Python 环境中检查依赖和模块入口：

```bash
python --version
python -c "import docx; import engineer_wiki_web.document_parser"
python -m engineer_wiki_web.document_parser --help
```

Python 需为 3.11 或更新版本；如计划使用命令入口，再检查 `engineer-wiki-document --help`。模块可用而命令不在 PATH 时，直接使用该环境的模块入口即可。只安装 `python-docx` 不会注册 `engineer-wiki-document`，该命令由 `engineer-wiki-web` 提供。

轻量发现 PDF 时在该环境执行 `python -c "import pypdf"`；发现旧版 DOC 时检查 `soffice --version` 或 `libreoffice --version`。对 DOC、DOCX、PDF 按实际来源格式提前说明能力和限制，复用 Web Worker 环境中的对应检查结果。

Web DeepQuery 复用 Worker 的解析环境和能力信息；已有 Wiki Markdown 的 Query 不需要 DOCX 解析能力。缺失时报告安装指引及 DOCX 未读取的范围，继续可用工作。此检查不解析文档正文，也不隐式安装依赖或其他 Skill。

## 安装

在 `engineer-wiki-web` 仓库根目录安装 Python 项目：

```bash
python -m pip install -e .
```

Windows：

```powershell
py -3.11 -m pip install -e .
```

这会安装 `python-docx` 和 `pypdf`，并注册 `engineer-wiki-document` 命令。DOCX 解析依赖的 `lxml` 会由 `python-docx` 自动安装，不需要单独调用解析脚本。

旧版 `.doc` 还需要在运行解析器的机器上安装 LibreOffice，并确保 `soffice` 或 `libreoffice` 位于 PATH。DOCX 和 PDF 不需要 LibreOffice。

如果命令不在 PATH，但 Web 项目使用独立虚拟环境，可以直接调用该环境中的 Python 模块：

```powershell
<engineer-wiki-web>\.venv\Scripts\python.exe -m engineer_wiki_web.document_parser parse path\to\design.docx
```

Linux / macOS：

```bash
<engineer-wiki-web>/.venv/bin/python -m engineer_wiki_web.document_parser parse path/to/design.docx
```

Ingest / Update Skill 应使用已安装的 Web 项目 Python 环境；不要为了让命令可用而把依赖安装到系统 Python。

依赖安装完成后，解析过程本身不访问网络。内网部署应在联网环境预先准备 Python wheels，再按现有 Python 离线安装流程安装。

## 使用

先搜索定位，再按需要解析全文：

```bash
engineer-wiki-document search path/to/design.docx "startup"
engineer-wiki-document parse path/to/design.docx
```

输出为 UTF-8 JSON。可使用 `--output result.json` 将完整解析结果写入文件；默认输出到 stdout。

## 支持范围

| 格式 | 提取内容 | 原文 Locator | 限制 |
|---|---|---|---|
| DOCX | 正文段落、标题样式、表格单元格、页眉 / 页脚 | `paragraph:N`、`table:N/row:N/cell:N`、section Locator | 不提取图片 OCR；复杂嵌套对象可能不完整 |
| DOC | LibreOffice 转换后提取段落、表格 | 转换后保留的段落 / 表格 Locator | 不保证与原 Word 页码一致；需要 LibreOffice |
| PDF | 每页可提取文本 | `page:N` | 不执行 OCR；扫描件可能没有可提取文本；复杂表格不保证结构化 |

## 输出与 Evidence

每份解析结果包含：

- `source.filename`、`source.format`、原始字节数和原始文件 SHA-256。
- `parser_version` 与实际解析后端。
- `blocks[]`：每个内容块包含稳定的 `locator`、`kind` 和 `text`。

Evidence 必须同时绑定 Source、不可变 Revision、原始文件路径、原始文件 SHA-256 和 Locator。统一写法为 `document.block(<source-relative-path>#<block-locator>)`，并增加 `file_sha256=<64 位小写摘要>` 与 `parser_version=<版本>` 字段。解析后的文本行号不能冒充 DOCX 段落号或 PDF 页码。

DeepQuery 不会预先解析整个来源：搜索时只解析命中的文档候选；Agent 请求读取后，Worker 才将结构化 JSON 放入本轮隔离目录，并在服务端验证原始 SHA-256、解析摘要和 Locator。Agent 必须引用 JSON block 的原文 Locator。

## 失败处理

- 不支持的扩展名、损坏文件、加密 PDF、超过大小 / 页数 / 内容块限制时，返回明确错误。
- 缺少 LibreOffice 时，旧版 DOC 解析失败并说明依赖，不会静默退化成乱码文本。
- PDF 无可提取文本时，不能据此宣称扫描件已读取；需要 OCR 时应作为独立能力另行设计。
- 解析失败的文档必须列入 Ingest / Update / DeepQuery 的未读取或未核验范围。
