# Document Parser

Engineer LLM Wiki 的 Ingest / Update 与 Engineer Wiki Web 的 DeepQuery 共用独立的 Python 包，避免每个 Skill 或 Worker 自己解包 Office 文件、重复实现解析逻辑。

唯一实现位于 [engineer-wiki-document](https://github.com/SwartzMss/engineer-wiki-document)。该组件独立于 engineer-llm-wiki 和 engineer-wiki-web：终端 Skill 使用 CLI，Web DeepQuery Worker 使用同一包的 Python API。

## 能力检查与提前告知

Init 轻量发现 DOCX 后就检查解析能力，并告知用户是否可用及受影响功能。终端直接调用 Ingest、Update、DeepQuery 或文档 Evidence 核验且没有有效的初始化检查结果时，在使用前补做检查。

在实际执行 Skill 的 Python 环境中检查：

~~~bash
python --version
engineer-wiki-document --version
python -c "import engineer_wiki_document; print(engineer_wiki_document.__version__)"
python -m engineer_wiki_document --help
~~~

Python 需为 3.11 或更新版本。若命令不在 PATH，使用该环境的 Python 模块入口：

~~~bash
python -m engineer_wiki_document parse path/to/design.docx
~~~

Web DeepQuery 使用 Worker 的 Python 环境和同一解析包；应由 Worker 的实际 Python 解释器检查 engineer_wiki_document 是否可导入。无需安装或导入 engineer_wiki_web.document_parser。

文档读取仅支持 DOCX。PDF 和旧版 DOC 不在支持范围，轻量发现时告知用户相关文件未读取，无需检查或安装它们的解析依赖。

已有 Wiki Markdown 的 Query 不需要 DOCX 解析能力。缺失时报告安装指引及 DOCX 未读取的范围，继续可用工作。能力检查不解析文档正文，也不隐式安装依赖或其他 Skill。

## 安装

在线环境可直接从 Git 仓库安装：

~~~bash
python -m pip install git+https://github.com/SwartzMss/engineer-wiki-document.git
~~~

也可以克隆仓库后安装源码：

~~~bash
python -m pip install ./engineer-wiki-document
~~~

pip 会根据包元数据自动安装 python-docx 及其依赖（包括 lxml），并注册 engineer-wiki-document 命令。不需要单独安装 python-docx，也不需要 Web 仓库提供解析脚本。

### 内网离线安装

在可联网机器上，使用与目标机器相同的操作系统、CPU 架构和 Python 主次版本构建 wheelhouse：

~~~bash
python scripts/build_offline.py
~~~

构建产物包含解析器 Wheel、python-docx、lxml 和其他运行时依赖。将整个离线目录复制到内网机器，在目标 Python 环境中执行：

~~~bash
python -m pip install --no-index --find-links=/path/to/wheelhouse engineer-wiki-document
~~~

Windows 示例：

~~~powershell
py -3.11 -m pip install --no-index --find-links=D:\packages\wheelhouse engineer-wiki-document
~~~

lxml 是平台相关的二进制 Wheel，Windows 和 Linux 的 wheelhouse 不可混用；Python 主次版本也应匹配。仓库 CI 会生成 Windows / Linux、Python 3.11 / 3.12 / 3.13 的离线包，可从 GitHub Actions Workflow Artifacts 下载。

Ingest / Update 使用安装环境中的 CLI。Web DeepQuery 必须在 Worker 实际运行的 Python 环境安装同一包；如果 Skill 与 Worker 使用不同虚拟环境，需要分别安装到对应环境。安装完成后，解析过程不访问网络。

## 使用

先搜索定位，再按需要解析全文：

~~~bash
engineer-wiki-document search path/to/design.docx "startup"
engineer-wiki-document parse path/to/design.docx
~~~

输出为 UTF-8 JSON。可使用 --output result.json 将完整解析结果写入文件；默认输出到 stdout。

Python API：

~~~python
from engineer_wiki_document import parse_document_bytes, parse_document_path, search_document

parsed = parse_document_path("design.docx")
matches = search_document(parsed, "startup")
~~~

## 支持范围

| 格式 | 提取内容 | 原文 Locator | 限制 |
|---|---|---|---|
| DOCX | 正文段落、标题样式、表格单元格、页眉 / 页脚 | paragraph:N、table:N/row:N/cell:N、section Locator | 不提取图片 OCR；复杂嵌套对象可能不完整 |

## 输出与 Evidence

每份解析结果包含：

- source.filename、source.format、原始字节数和原始文件 SHA-256。
- parser_version 与实际解析后端。
- blocks[]：每个内容块包含稳定的 locator、kind 和 text。

Evidence 必须同时绑定 Source、不可变 Revision、原始文件路径、原始文件 SHA-256 和 Locator。统一写法为 document.block(<source-relative-path>#<block-locator>)，并增加 file_sha256=<64 位小写摘要> 与 parser_version=<版本> 字段。解析后的文本行号不能冒充 DOCX 段落号。

DeepQuery 不会预先解析整个来源：搜索时只解析命中的文档候选；Agent 请求读取后，Worker 才将结构化 JSON 放入本轮隔离目录，并在服务端验证原始 SHA-256、解析摘要和 Locator。Agent 必须引用 JSON block 的原文 Locator。

## 失败处理

- PDF、旧版 DOC 和其他不支持的扩展名应跳过并说明原因。DOCX 损坏或超过大小 / 内容块限制时，报告解析失败。
- 解析失败的文档必须列入 Ingest / Update / DeepQuery 的未读取或未核验范围。
