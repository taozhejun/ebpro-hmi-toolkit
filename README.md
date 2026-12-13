# EasyBuilder Pro HMI 技能包

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

当前最新版本为 **v1.0.6**。

用 I/O 点表或 YAML 规格生成威纶通 HMI 工程。可通过命令行、Python SDK 或支持 MCP 的 AI 客户端调用。

## 支持的功能

| 工作内容 | 用法 |
| --- | --- |
| 从点表生成画面 | `from-iotable` 读取 CSV、JSON 或 XLSX，按点位生成总览、控制、趋势和报警画面。 |
| 按规格构建工程 | `build` 读取 JSON 或 YAML，生成包含窗口、导航、按钮、指示灯和数值控件的工程。可配置 PLC 地址、主题、报警和采样。 |
| 查看和修改已有工程 | `inspect` 查看工程概要，`export-spec` 导出可编辑的规格。需要保留原工程细节时，可用 Python SDK 修改指定对象并另存。 |
| 检查工程 | `lint` 检查控件越界、重叠、文本布局和资源引用，支持严格模式和 JSON 输出。 |
| 编译与模拟 | `verify` 调用本机 EasyBuilder Pro 打开并编译工程。`simulate` 运行模拟器，支持坐标点击和 PNG 截图。 |
| 生成交付包 | `deliver` 汇总工程、规格、点表和离线 HTML 报告。启用验证和模拟后可附编译产物和截图。 |
| 查询可用资源 | `models`、`drivers`、`themes`、`icons` 和 `glyphs` 列出机型、驱动、主题、工业图标和按钮图形。 |
| 接入 AI 助手 | `install-ai` 安装操作指南并输出 MCP 配置。`mcp` 启动本地标准输入输出服务。 |

## 安装

需要 Python 3.10 或更高版本。在 PowerShell 中运行以下命令，安装工具包及点表、YAML 和截图依赖。

```powershell
python -m pip install "emtp-toolkit[sim,yaml,xlsx] @ https://github.com/taozhejun/ebpro-hmi-toolkit/releases/download/v1.0.6/emtp_toolkit-1.0.6-py3-none-any.whl"
python -m emtp_toolkit install-ai --target agents
python -m emtp_toolkit --help
```

Claude 用户可将安装目标改为 `claude`，Antigravity 用户可使用 `antigravity`。需要 MCP 时，将安装命令输出的配置添加到客户端。

## 从点表开始

将下面两行保存为 UTF-8 编码的 `points.csv`。

```csv
name,address,kind,units,writable
Tank level,LW-100,analog,%,no
```

```powershell
python -m emtp_toolkit from-iotable points.csv -o station.emtp
python -m emtp_toolkit inspect station.emtp
python -m emtp_toolkit lint station.emtp
```

编译和模拟需要 Windows、本机安装的 EasyBuilder Pro 及 PATH 中的 `agent-desktop`。将 `EBPRO_DIR` 设置为 EasyBuilder Pro 安装目录后运行：

```powershell
python -m emtp_toolkit verify station.emtp
python -m emtp_toolkit simulate station.exob --screenshot-dir shots --clicks "240,30;400,30"
```

Windows 下，`simulate` 和 `deliver --simulate` 默认在隐藏桌面运行。需要观察窗口时可使用 `--visible` 或设置 `EMTP_SIM_VISIBLE=1`。如果系统拒绝创建隐藏桌面，工具会发出警告并在当前桌面继续运行。

## 许可证

本次仅更新许可、版本标识和文档，功能保持不变。Wheel 已声明 `License-Expression: MIT` 和 `License-File: LICENSE`，许可全文位于 `emtp_toolkit-1.0.6.dist-info/licenses/LICENSE`。

本仓库及发布的工具包中由 taozhejun 持有版权的代码采用 [MIT 许可证](LICENSE)。允许商用、修改和再分发。分发软件副本或实质性部分时，请保留版权声明和许可声明。第三方组件及原厂软件遵循各自的许可条款。
