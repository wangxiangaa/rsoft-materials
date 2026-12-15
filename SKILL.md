---
name: rsoft-materials
description: 创建、修改或检查 RSoft CAD、DiffractMOD 的 .ind 模型及其生成脚本时使用。为光栅、波导及镀膜建立 Material Editor 命名材料，按材料分色，绑定 Segment 顶点属性，核对折射率、消光系数和仿真结果。适用于材料名称空白、结构同色等问题。
---

# RSoft 材料与显示

用户希望在 CAD 里根据颜色分辨材料，并能在 Material Editor 与 Properties for Segment 中直接追溯材料名称。处理 RSoft 新模型或模型生成脚本时默认落实这一点。仅要求解释或检查时只读。

## 先确认材料和几何

读取当前 .ind、生成脚本和材料数据，确认实际使用的文件、软件版本、长度单位、背景、波长、各段两端的光学参数和材料来源。优先保留用户指定的材料、色散、几何、偏振和边界条件。颜色仅作显示。转换前保留可回退副本，并记录可比较的原始结果。

## 在 CAD 中建立可见的关联

以下语法已在 Windows RSoft 2020.03 的均匀各向同性段验证。其他版本优先对照安装目录中的 examples/DiffractMOD/tutorial/tut12/wgp.ind 与 docs/rsoftcad.pdf 第 4.A.4、8.A 节。

- 在独立的 material 块中用唯一编号和简明 ASCII 名称建材。optical 中 nr 为实部，ni 为消光系数，沿用 RSoft 约定。保留已有材料的其他属性。空气背景可设 background_material = Air，并令 background_index = nreal($background_material)、background_alpha = nimag($background_material)。仅在实际背景为空气时使用。
- 默认 SiC 蓝 9，SiO2 绿 10，Ag 红 12，Air 白色背景。其他材料选不同的清晰颜色，同材质跨段一致。用户指定配色优先。
- 对均匀段，在 segment 内使用段级 mat_name 和 color，保留原有 begin/end 坐标、宽度和几何关系。两端共享同一材料。核实材料等价后才移除冲突的 begin.delta、end.delta、begin.alpha、end.alpha。渐变、各向异性或两端材料不同的段应保留其物理变化，按对应版本示例处理。

典型写法如下。ag_n、ag_k 必须在模型中已有定义，示例段的坐标应沿用原模型。

```text
material 3
    name = Ag
    optical
        nr = ag_n
        ni = ag_k
    end optical
end material

segment 3
    color = 12
    mat_name = Ag
    begin.x = 0
    begin.z = 0
    begin.width = 0.15
    end.x = 0
    end.z = 0.1
    end.width = 0.15
end segment
```

## 光学参数与批处理

使用项目给定的数据或本机 products/rsoftcad/materials/rsoft/ 下匹配的光学常数文件，确认波长单位、数据范围和列顺序。处理色散时检查 rcwa_material_dispersion 与波长依赖。在 2020.03 中过长的表达式可能使 dfmod 异常退出，可拆为短符号并复测。三波长插值只适用于经过核实的采样范围。不要把某个 SiC 算例的固定折射率或银膜数据套到其他材料。

若项目由脚本生成模型，同步修改生成逻辑，重新生成并检查实际交付文件，避免下次运行覆盖手工设置。检查脚本是否按模型内容区分缓存。若任务涉及已有交付包，保持包内文件版本同步。

## 验证

1. 对上述显式均匀材料模型运行 `python scripts/check_materials.py 模型.ind`（脚本路径相对本技能目录）。检查材料定义、引用、颜色和端点覆盖。其他格式按对应版本人工核查。
2. 在可用的 RSoft CAD 中检查配色和 Materials 列表。每种材料抽查一段的 Properties for Segment → Starting Vertex → Material Properties 和 Ending Vertex 的实际关联或继承。只看到 CAD 总图时说明属性窗口尚未核实。
3. 对保持物理参数的变更，用相同求解设置复算代表条件，覆盖适用波长和偏振。对比目标级次及总反射、总透射，出现差异时检查单位、色散、背景和段覆盖。区分静态检查、CAD 显示和实际求解，报告已验证范围、限制和更新路径。

