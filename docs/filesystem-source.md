# 普通文件与目录来源契约（filesystem）

本 Adapter 是由 Skill / 宿主文件读取、枚举及 SHA-256 能力实现的逻辑契约，不需要 Git、服务、数据库或专用解析器。遵循 [Source Model](source-model.md) 的 Manifest v4 / Evidence v2 / Page-Source Map v2；本节仅定义 Adapter 专属数据。Git 来源仍使用 Git Adapter。

## 1. 选择与身份

- 输入可为单个普通文件、普通目录、Git 仓库，或多个来源的组合。用户无需指定 Adapter。对实际 Git 来源默认使用 git；普通文件 / 目录使用 filesystem。用户明确要求分析当前未提交文件时，可将其作为独立 filesystem Source，不得将工作区内容归因于 Git commit。
- 明确授权根、实际分析范围及排除范围。单文件以其父目录为定位根、仅该文件为范围；目录以该目录为根。稳定 Source ID 首次分配后从 Manifest 复用；位置变化需确认同一逻辑来源，不从路径或摘要自动推导新身份。不得将同一 ID 静默改绑其他 Adapter 或根。
- 不读取范围外文件、符号链接 / junction / reparse point、特殊文件、设备、Git 内部目录或 Wiki 输出与 Registry；不自动跨越嵌套来源边界。明确记录排除项、不可读路径、权限限制；不持久化秘密值或不安全的路径。已知敏感材料不复制、不摘录，必要时排除并披露覆盖限制。若无法安全枚举或读取，缩小经授权的范围并报告，不得宣称原范围完整。
- 普通文件支持由宿主实际可读取的格式决定；二进制、Word、PDF、图片等仅在宿主可读取并能复核定位时形成 Evidence。不要求额外安装解析器。

## 2. 版本与 Manifest

在声明范围内枚举普通文件并对原始字节计算 SHA-256（不是 mtime、文件名、渲染文本或 Git SHA）。Init 只需确定范围、版本与轻量导航，不进行语义解析。对大型目录可按用户目标选择较小范围并披露，不为未检查范围声称覆盖。

对每个文件记录授权根相对路径（正斜杠、无前导斜杠、无空 / . / .. 段，保留大小写和原始 Unicode；禁止绝对路径、驱动器、UNC 或反斜杠，拒绝重复或平台解析歧义）和小写 64 位十六进制摘要。按路径的 UTF-8 字节升序排列，序列化为 UTF-8 紧凑 JSON 数组，每项严格为 [path, sha256]，不转义非 ASCII 字符、无额外空白、无末尾换行；对该序列化字节计算 SHA-256。Revision ID 为 `sha256:<inventory-digest>`。JSON 必须按标准转义控制字符、引号和反斜杠；拒绝无法无歧义编码的路径。宿主无法可靠计算时报告 BLOCKED，不能伪造摘要。

Manifest 的 Adapter 专属元数据示例（摘要使用实际值）：

```yaml
adapter: filesystem
adapter_metadata:
  workspace_path: <authorized-root-or-portable-mapping>
  revision_inventories:
    "sha256:<inventory-digest>":
      scopes:
        - include: ['.'] # 根目录，或声明的相对文件 / 目录路径
          exclude: [] # 声明的相对排除路径
      files:
        - path: design/overview.md
          sha256: <64-lowercase-hex>
```

每个 scopes 条目记录明确的 include / exclude 路径列表（目录递归，`.` 仅用于表示根范围；排除目录包含其后代）。安全边界强制排除项同样记录；单文件来源 include 仅为文件路径。比较范围时必须使用同一声明范围及排除规则；不同范围不得被当作完整可比版本。保留仍被引用版本的清单；相同摘要对应相同文件路径及内容，若相同摘要被用于不同范围则报告范围差异而非扩大原有覆盖。可在同一版本记录多个已声明范围（不得覆盖旧范围）。文件清单本身不含原始内容。空目录可登记为空清单，但不能产生实质性 Evidence。枚举失败或文件无法完整读取时，不得把不完整清单当作整个请求范围；可登记明确缩小、完整可读的子范围并报告 PARTIAL。

初次读取、每次读取 / 解析和写入候选前均核对来源身份与字节摘要；对当前 selected 版本在分析与门禁时重新枚举声明范围并比较清单（包括新增、删除）。解析应使用已核验的同一字节缓冲或隔离只读副本；不能确保读到相同字节、路径解析发生变化或检测到并发写入时停止受影响范围，重新建立版本。不得默默切到当前版本或将不同版本混入同一观察。

## 3. Locator 与复核

支持以下原生 Locator（均需文件存在于该 Revision 的清单，并与清单摘要一致）：

- `filesystem.line_range`：value 为 {path, start_line, end_line}，可选 encoding；文本按明确的编码解码（默认 UTF-8，其他编码须记录在 locator.value 的可选 encoding 字段并可重复解码），行分隔仅 LF、CRLF 或 CR，最后未终止行计一行，末尾换行不额外创建空行；空文件没有行。行号为整数、从 1 开始的闭区间，拒绝布尔值、字符串、反向、越界、range 别名或无法无损解码的文本。
- `filesystem.file`：value 为 {path}，只证明整个文件级观察，不得用于声称未经检查的细节。
- `filesystem.section`：value 为 {path, selector, extraction}，selector 必须唯一定位实际检查的原生章节、页、表格单元或结构单元；extraction 记录工具、版本、配置及复现所需上下文。只有宿主能从相同原始字节重开同一单元时才允许使用；不支持时报告限制，不猜测。

每次重开先检查 Manifest 中 Source / Revision、清单摘要及路径合法性，确认目标位于授权根且不经链接逃逸，读取并验证原始字节后再解析 Locator。历史版本可从仍匹配的当前文件或经授权的只读历史副本重开；即使目录中其他文件已改变，只要目标文件与历史清单完全一致即可复核该历史 Evidence（不能因此声称整个历史范围可读）。默认不复制原文、不创建历史快照；Hash 是身份而不是备份。旧字节已不存在时，报告 inaccessible / unverified 或 stale；不得用新内容替代。结构错误 FAIL，必要来源能力缺失 PARTIAL / BLOCKED，不能 Lint PASS。

## 4. 查询、更新与门禁

- Query 默认只查发布 Wiki；需要源级核验时按记录的版本重开指定 Locator，只读且不新建 Manifest 或修改 Wiki。无法核验时明确区分历史知识与当前事实。
- Update 先建立当前声明范围的完整新清单；在同一范围下比较路径与摘要识别新增、修改、删除，移动按删除 + 新增处理，保留历史版本。使用 Evidence / Page-Source Map 识别受影响知识；无法比较或范围变化时扩大安全复核范围并披露，不得宣称无变化。未受影响知识仍可绑定历史版本；不得静默改绑旧 Evidence。
- Ingest / Update / Lint 在实际依赖的源版本和 Locator 上执行上述校验；确定性检查通过后才进入同上下文 AI Review。人工批准和发布绑定既有 Wiki 候选快照机制，不改变 Git-backed Wiki 发布契约。若依赖来源已变化且无法复核精确候选证据，停止并重新验证；不修改既有批准或历史记录。
- 禁止写入来源，包括为普通目录执行 git init；不修改源文件、生成源侧索引或默认复制源材料。所有元数据只写入获授权的 Wiki 工作区。