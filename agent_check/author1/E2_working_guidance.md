# E2 author1 执行约定

本文件只是执行提醒，shared/criteria/ 和用户计划为准。不得在全体 S3 完成冻结前打开 E2/ROB 条目。

1. 每个给定 item_id 独立定位 mas_arm/backbone/benchmark/version/split/subset/condition。相同研究可复用已核对的源表，但不能忽略组间模型、题集或条件差异。
2. 先读方法、提示和成本资料，列出同模型同题集的全部单代理候选；异构臂允许各成员模型单独运行。记录原表名称；不能按准确率选配对。
3. 在读准确率值前，按成本接近、明确主基线、相同提示/示例数、常规配置次序选择。可先生成遮蔽准确率的表再定位行名。记录选择理由和出处。没有报告成本时不能把调用数想当然写成1。
4. 四级仍等价保留全部并列；selection_level=tied，config/name 分号列表同顺序。相同 baseline_config 的不同命名/实例不能在层级无法区分时任取一个。
5. 然后读准确率，填全部候选的 accuracy，另找 strongest_sa（仅用于独立记录）。百分比/分数转换仅作单位换算时要在 location/notes 说明；不能由 F1、AUC、胜率或近邻条件臆造准确率。
6. E2_baselines 是每组每个单代理配置一行，不能因 schema 对正式提取的扩展上限删掉本核查任务要求的候选。纯 MAS 不是单代理主比较候选。
7. 没有匹配 SA 候选时如实用 baseline_config=none、名称NR、数值NR占位；choice 同样 none/NR、level4并在notes明确无可选SA，绝不捏造。若原文/组无法定位，明确写入notes，不把NR描述为已找不到的研究没有报告。
8. 只读取 shared/ 与 author1/，只写 author1/；不能读取其他核查者、key、原综述或 E1。E1仅在用户正式交付后启动。所有数字和排除/缺失判断要有原文出处。
