# dribbling / 技能机制

2026-12-20 第一轮筛查。证据：各行链接的 eFootball Explained 独立技能页面及其[目录](https://efootballexplained.com/skills/)。来源自述 Android 11.1.1 (2026-10) 代码审计；作者、样本量、独立复现、当前国际服版本适用性未知。每项稳定 ID 为 skill-<英文slug>-001；全部 partial / 历史候选。除明确补充细节的条目外，仅筛查摘要，未逐项核实完整公式。定位 Short version / How it works / When it applies；精确输入层、叠加、未列条件和上限一律未知，不进入正式优化器。中文名为辅助识别，英文为主。

| ID | 技能 | 条件与效果 | 来源 |
|---|---|---|---|
| skill-scissors-feint-001 | 剪刀脚假动作 | 专用动作；盘球+20另加2.5播放百分点，基础剪刀脚不扣20；80盘球时119.8%对112.2%。自动选择时朝向±100°内可优先技能版。 | [scissors-feint](https://efootballexplained.com/skills/scissors-feint/) |
| skill-flip-flap-001 | 牛尾巴 | 与双触共享指令；指定侧34–79°仅有牛尾巴必出，两者都有或都无则各半；盘球±20。镜像方向40%空动画为未实测代码异常。 | [flip-flap](https://efootballexplained.com/skills/flip-flap/) |
| skill-marseille-turn-001 | 马赛回旋 | 转身指令0–34°基础回旋；34–124°仅有马赛则回旋，仅有急转则急转，两者都有或无按速度：10–19km/h回旋，>19急转，<10随机；124–169°仅马赛仍回旋，无马赛通常急转，两者都有按速度；>169°不转。技能盘球+20，无技能−20另扣10播放百分点；原始控球≥85额外接球动作，10m内部分转身射门。 | [marseille-turn](https://efootballexplained.com/skills/marseille-turn/) |
| skill-sombrero-001 | 挑球过人 | 两次挑球判定控球+10，封顶99；增加接球挑球动画。 | [sombrero](https://efootballexplained.com/skills/sombrero/) |
| skill-cut-behind-turn-001 | 向后切球并转身 | 切球指令斜后方增加专用动作及停球转身，局部盘球+20。 | [cut-behind-turn](https://efootballexplained.com/skills/cut-behind-turn/) |
| skill-scotch-move-001 | Scotch Move | 切球指令近前方增加专用动作，局部盘球+20。 | [scotch-move](https://efootballexplained.com/skills/scotch-move/) |
| skill-sole-control-001 | 脚底控球 | 基础切球盘球+20对−20；镜像侧34–79°且最近对手在前方30°内、4m内可触发脚底双触，即使没有双触技能。三技能组合扩大脚底双触覆盖，超过约79°例外；速度由双触技能决定。与No Look Pass组合另有接球动画。 | [sole-control](https://efootballexplained.com/skills/sole-control/) |
| skill-double-touch-001 | 两次触球 | 盘球+20对−20，80时播放117.3%对107.1%；与牛尾巴共享指令，指定侧34–79°仅双触必出，两者都有或无各半；自动花式选择仅向持有者提供双触。不能推导手游智能模式全局角度分区或结束脚。 | [double-touch](https://efootballexplained.com/skills/double-touch/) |
| skill-chop-turn-001 | 急转弯 | 转身指令侧向优先急转，盘球技能动画速度约高16–18%；与马赛互斥选择见marseille-turn。 | [chop-turn](https://efootballexplained.com/skills/chop-turn/) |
| skill-tap-trick-001 | Tap Trick | 切球指令侧向约56–124°解锁动作；读取正常盘球，不加20。 | [tap-trick](https://efootballexplained.com/skills/tap-trick/) |
| skill-heel-trick-001 | 脚跟绝技 | 脚跟传射准确性+5；脚跟传球距离7→10m；解锁近门一脚脚跟射门。 | [heel-trick](https://efootballexplained.com/skills/heel-trick/) |
| skill-rabona-001 | 插花脚 | 特定传球、传中、轻射解锁插花脚动作；无准确性加成。 | [rabona](https://efootballexplained.com/skills/rabona/) |
| skill-momentum-dribbling-001 | 旋风盘带 ST | 持球且越过中线18m时盘球、紧密控球、速度、加速各+6；离开条件失效。 | [momentum-dribbling](https://efootballexplained.com/skills/momentum-dribbling/) |
| skill-acceleration-burst-001 | Acceleration Burst ST | 持球锐角触球15.5–120°，主要低速带上限约16km/h（普通约11）；特定持球状态<20km/h加速度乘1.025，触球间隔减0.006s（另一模式约0.01s）；状态对应操作未知，不加面板加速。 | [acceleration-burst](https://efootballexplained.com/skills/acceleration-burst/) |
| skill-magnetic-feet-001 | 磁力脚 ST | 持球时每个5m内对手使盘球、紧密控球、身体接触、平衡各+2，最多4人即+8。 | [magnetic-feet](https://efootballexplained.com/skills/magnetic-feet/) |

## 交互与验证缺口

多数花式的盘球±20只作用于动画播放；控球±20只作用于特定触球时间窗口。180cm为速度图参考，≤165cm约+2.6播放百分点，≥195cm约−2.6。短冲刺储备≤80%时盘球−25、耗尽−50；满储备高速持球>22km/h约0.6s进入惩罚、2.8s耗尽，区别于整场体能。平衡、速度、加速、紧密控球不直接参与这些花式选择与播放速度计算。来源：Double Touch / Marseille Turn / Scissors Feint 的 The maths。不同动画播放倍率不能直接换算总动作时间。手游Smart模式如何映射到底层指令仍未知，不能把马赛与双触的不同指令角度混为一谈。
