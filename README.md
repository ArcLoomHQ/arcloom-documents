# arcloom-documents

为本地文档问答提供 Profile、检索工具和引用检查。

**Python 3.9+** · [版本 0.1.0](pyproject.toml) · [源码](src/) · [ArcLoom 内核](https://github.com/ArcLoomHQ/arcloom) · [Apache-2.0](LICENSE)

## 安装

在 [ArcLoomHQ](https://github.com/ArcLoomHQ) 下检出以下依赖仓库，与本仓库放在同一级目录。安装命令包含下方示例和测试所需的本地组件。

[arcloom](https://github.com/ArcLoomHQ/arcloom)、[arcloom-single-tool](https://github.com/ArcLoomHQ/arcloom-single-tool)

激活虚拟环境，在本仓库根目录执行。

```shell
python -m pip install ../arcloom ../arcloom-single-tool .
```

## 快速开始

要求模型给出有出处的退货期限。将以下代码保存到临时目录下的 `demo.py`，用当前环境执行 `python demo.py`。

```python
from dataclasses import replace
from arcloom.contracts import Task
from arcloom_documents import DOCUMENT_PROFILE, REQUIRE_CITATION

profile = replace(DOCUMENT_PROFILE, finish_checks=(REQUIRE_CITATION,))
result = profile.build().run(Task("d", "Can I return unopened items?"))
print(result.tool_calls, "returns#1" in result.answer)
```

预期输出

```text
1 True
```

## 使用说明

本地文档检索与引用检查。`DOCUMENT_PROFILE` 配置了单工具工作流，`REQUIRE_CITATION` 可检查提交答复中引用的资料编号。

## 测试与验证

在仓库根目录运行[测试用例](tests/)。

```shell
python -m unittest discover -s tests -v
```

上面的快速示例和回归测试不需要远程模型凭据。提交问题时请附上 Python 版本、最小输入和预期结果，并删去本地凭据与用户数据。

## 许可证

本项目采用 [Apache License 2.0](LICENSE)，SPDX 标识为 `Apache-2.0`。
