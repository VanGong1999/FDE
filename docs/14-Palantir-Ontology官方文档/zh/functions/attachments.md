<!--
  本文件为 Palantir 官方文档的中文翻译。
  原文链接: https://www.palantir.com/docs/foundry/functions/attachments/
  原文标题: Documentation | Functions on objects > Attachments
  所属栏目: functions
  抓取时间: 2026-12-02
-->
# 附件

:::callout{theme="warning"}
TypeScript v1 函数在内存限制严格的环境中执行。处理文件数据时，可能会很快超出这些内存限制；我们建议仅处理小于 20MB 的附件。Python 和 TypeScript v2 函数的默认限制为 1GB，可在本体管理器中进行调整。
:::

附件是类似于对象属性的文件。附件以临时文件形式上传，并通过[操作附加到对象](/docs/foundry/action-types/upload-attachments/)。附件附加到对象后会被持久化，其访问方式与其他属性类似。

## 函数中的附件

附件可以通过操作作为输入传入函数，也可以作为对象上的属性进行访问。您还可以在函数中创建并返回附件。

使用 Python 时，可通过 [API Gateway](/docs/foundry/api/ontologies-v2-resources/attachments/attachment-basics/) 管理附件。Python OSDK 中提供了一种附件类型；请参阅[附件](/docs/foundry/ontology-sdk/python-osdk/#attachments)。

以下是按语言划分的附件导入语法：

```typescript tab="TypeScript v1"
import { Attachment } from "@foundry/functions-api";
```

```typescript tab="TypeScript v2"
import { Attachment } from "@osdk/functions";
```

```python tab="Python"
# For convenience, the OSDK Attachment type is re-exported from the Python functions `functions.api` package.
from functions.api import Attachment
```

## 读取附件数据

附件提供了一个读取方法，用于读取其原始数据。该方法的签名如下：

```typescript tab="TypeScript v1"
// Blob is a standard JavaScript type, representing a file-like object of immutable, raw data.
// https://developer.mozilla.org/en-US/docs/Web/API/Blob
readAsync(): Promise<Blob>;
```

```typescript tab="TypeScript v2"
// Response interface is part of the Fetch API, and is provided by `undici` in the TypeScript v2 environment.
// https://developer.mozilla.org/en-US/docs/Web/API/Response
fetchContents(): Promise<Response>;
```

```python tab="Python"
# BytesIO is a standard Python type, representing a binary stream.
# https://docs.python.org/3/library/io.html#io.BytesIO
def read(self) -> BytesIO: ...
```

处理复杂文件类型时，您可能需要使用相关库或编写自定义代码。例如，PDF 必须使用合适的库进行解析。[详细了解如何向函数仓库添加依赖项](/docs/foundry/functions/add-dependencies/)。

### 从附件解析 Excel 文件

若要批量创建或更新本体对象，请将 Excel 文件作为附件参数接收，并解析其中的各行。

```typescript tab="TypeScript v1"
import { Attachment, OntologyEditFunction, Edits } from "@foundry/functions-api";
import { MyObjectType } from "@foundry/ontology-api";
import * as XLSX from "xlsx";

interface ExcelRow {
    [key: string]: string | number | null;
}

@OntologyEditFunction()
@Edits(MyObjectType)
public async processExcelUpload(file: Attachment): Promise<void> {
    // Read the file as a Blob
    const blob: Blob = await file.readAsync();

    // Convert Blob to ArrayBuffer
    const arrayBuffer = await blob.arrayBuffer();

    // Parse the Excel file using SheetJS
    const workbook = XLSX.read(arrayBuffer, { type: 'array' });

    // Get the first sheet
    const firstSheetName = workbook.SheetNames[0];
    const worksheet = workbook.Sheets[firstSheetName];

    // Convert worksheet to JSON rows
    const data = XLSX.utils.sheet_to_json(worksheet, { defval: null }) as ExcelRow[];

    // Process each row to create or update objects
    for (const row of data) {
        // Create or update ontology objects based on row data
    }
}
```

```python tab="Python"
from io import BytesIO
import pandas as pd

from functions.api import function, Attachment, OntologyEdit
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import MyObjectType


@function(edits=[MyObjectType])
def process_excel_upload(excel_file: Attachment) -> list[OntologyEdit]:
    client = FoundryClient()
    ontology_edits = client.ontology.edits()

    # Read the uploaded Excel file
    sheet_data: BytesIO = excel_file.read()
    df = pd.read_excel(sheet_data)

    # Process each row to create or update objects
    for _, row in df.iterrows():
        new_obj = ontology_edits.objects.MyObjectType.create(str(row["id"]))
        new_obj.property_a = row["column_a"]
        new_obj.property_b = row["column_b"]

    return ontology_edits.get_edits()
```

对于多个文件上传，请将 `Attachment[]` (TypeScript) 或 `list[Attachment]` (Python) 用作参数类型。对于 `xlsx` (SheetJS) 或 `pandas` 等库，请参阅[添加依赖项](/docs/foundry/functions/add-dependencies/)。

### TypeScript v1 中的文件解析

TypeScript v1 函数不提供文件系统支持。用于解析文件数据的依赖项通常会依赖 `fs` 模块，而该模块在函数环境中不可用。此限制可能会导致编译和执行期间出现 `fs` 模块错误。要绕过此限制，可以引入对内存文件系统的依赖（例如 `memfs`）。然后，将该依赖项别名为 `fs`。

下面是在 `package.json` 文件中使用 NPM 依赖项 `memfs` 的示例：

```json
"fs": "npm:memfs@^x.x.x"
```

## 创建附件

函数还可用于创建附件并将其附加到对象。若要持久保存函数中创建的附件，函数必须执行一次[本体编辑](/docs/foundry/functions/api-ontology-edits/)，将附件链接到对象。

:::callout{theme="warning"}
未附加到对象的附件只能由上传者查看，并会在一定时间后自动删除。 <br><br>
TypeScript v2 函数不支持创建附件。
:::

若要创建附件，请对附件调用上传函数。各语言中上传函数的签名如下：

```typescript tab="TypeScript v1"
import { Attachments, Attachment } from "@foundry/functions-api";

// On Attachments:
uploadFile(filename: string, blob: Blob): Promise<Attachment>;
```

```python tab="Python"
from ontology_sdk import FoundryClient
from foundry_sdk_runtime.attachments import AttachmentMetadata

# On FoundryClient:
def upload(file_path: str, attachment_name: str) -> AttachmentMetadata: ...
# `file_path` is a local file to be uploaded.
```

以下示例展示了上传文件并将生成的附件分配给对象的过程。

```typescript tab="TypeScript v1"
import { Attachments, Attachment, OntologyEditFunction } from "@foundry/functions-api";

@OntologyEditFunction()
public async updateMaintenanceLog(aircraft: Aircraft): Promise<void> {
    const aircraftMaintenanceLogData: Blob = await aircraft.maintenanceLog.readAsync();
    const completedMaintenanceLogData: Blob = await completedMaintenanceLog.readAsync();

    // You will likely need to rely on libraries or custom code to create the `Blob` object, which is
    // passed as a parameter into the `uploadFile` method.

    // Compare the current aircraft logs and completed logs and create a new maintenance log.
    const updatedMaintenanceLogData: Blob;

    aircraft.maintenanceLog = await Attachments.uploadFile("maintenance-log.txt", updatedMaintenanceLogData);
}
```

```python tab="Python"
from io import BytesIO

from functions.api import function, Attachment, OntologyEdit
from ontology_sdk import FoundryClient
from ontology_sdk.ontology.objects import Aircraft


@functions(edits=[Aircraft])
def update_maintenance_log(
    aircraft: Aircraft,
    completed_maintenance_log: Attachment
) -> list[OntologyEdit]:
    client = FoundryClient()
    ontology_edits = client.ontology.edits()

    maintenance_log_data: BytesIO = aircraft.maintenance_log.read()
    completed_maintenance_log_data: BytesIO = completed_maintenance_log.read()

    # Compare the current aircraft logs and completed logs and create a new maintenance log
    updated_maintenance_log_data: BytesIO = get_updated_maintenance_log(
        maintenance_log_data,
        completed_maintenance_log_data
    )

    editable_aircraft = ontology_edits.objects.Aircraft.edit(aircraft)

    with open("updated-maintenance-log.txt", "wb") as f:
        f.write(updated_maintenance_log_data.getbuffer())

    editable_aircraft.maintenance_log = client.ontology.attachments.upload(
        "updated-maintenance-log.txt",
        "my_attachment"
    )

    return ontology_edits.get_edits()
```
