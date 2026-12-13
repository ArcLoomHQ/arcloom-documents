# arcloom-documents

本地文档检索与引用检查。`DOCUMENT_PROFILE` 配置了单工具工作流，`REQUIRE_CITATION` 可检查提交答复中引用的资料编号。

## 安装和验证

Python 3.9+。在当前仓库根目录运行。下列命令假设依赖仓库已按原名检出到同级目录。

```shell
python -m pip install ../arcloom ../arcloom-single-tool .
python -m unittest discover -s tests -v
```

[ArcLoom 核心](https://github.com/LittleBlacky/arcloom)
