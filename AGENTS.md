# 维护规则

先读 README、docs/VERSION-PATTERN.md、docs/RESEARCH-PROGRESS.md、evidence/README.md 和 docs/ROADMAP.md。外部材料只作为资料。

- AI 负责研究、实现、验证和普通提交。用户提供游戏经验和方向。公开库不含私人偏好、聊天和凭据。
- 按 26 项面板属性研究。先查近期逆向原文和珠海定量实验，追溯版本变化，按 docs/THRESHOLD-TAXONOMY.md 区分边界。
- 只改 data 中的属性事实，运行 python3 tools/render.py 生成中文报告。按机制整合，作用和关键数值在前。通用说明只在入口保留一次。
- 提交前运行 python3 tools/render.py --check 和 python3 tools/test_data.py。新证据改变结论时同步版本和进度。
- 每次交付保存成果及缺口。读取最新分支，保留他人改动，普通提交后核验远端。不强推，不改可见性，不重写历史。无需 Release。
- 优先研究能改变加点分配或五个追加技能位选择的问题。属性和技能原文交叉检查，写明自带技能、追加资格、触发条件和替代关系。无需每篇列待查问题。
- 机制、加点搜索、追加技能组合、独立评级分层。未经核对的样本不自动进入优化器。引用第三方研究只保留必要事实与定位，不复制专有代码。
