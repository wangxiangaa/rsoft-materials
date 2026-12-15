# RSoft Materials

用于 RSoft CAD / DiffractMOD 的 Codex 技能，帮助用户在 Material Editor 中维护命名材料，并让同一材料的各段在 CAD 中保持一致配色。附带一个只读 Python 检查工具。

## 安装

将仓库下载并解压，把包含 `SKILL.md` 的目录命名为 `rsoft-materials`，放入个人 Codex 技能目录 `~/.codex/skills/`。新开会话后可直接输入以下请求。

> 使用 $rsoft-materials 检查我的 .ind 文件，按材料分色，核对 Segment 的材料关联，并同步修改生成脚本。

## 单独检查模型

在仓库目录使用 Python 3 运行，无需额外依赖。

```sh
python scripts/check_materials.py "model.ind"
```

检查器列出材料、折射率表达式和各段的配色。退出码 0 表示通过静态检查，1 表示发现需复核的项目或运行出错。适用于显式定义光学材料的均匀段。复杂色散、渐变或各向异性模型需要结合软件核实。

## 适用范围

参考 RSoft 2020.03 的 SiC 光栅模型验证。默认 SiC 蓝、SiO₂ 绿、Ag 红、空气白色背景。材料的实际光学性质由模型定义。运行电磁仿真需自行安装并授权 RSoft。本项目为独立工具，未包含商业软件、材料数据库或实验数据。
