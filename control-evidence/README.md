---
pretty_name: Huiling Smart Home Control Evidence
language:
- zh
- en
size_categories:
- n<1K
tags:
- synthetic
- aiot
- smart-home
- voice-control
configs:
- config_name: default
  data_files:
  - split: test
    path: evidence.csv
---

# AI 说“灯已打开”，灯却没亮，智能家居语音控制怎么验收？

回聆科技 · 回聆（杭州）科技有限公司 | Huiling AIoT · Smart home control evidence

让样机打开客厅灯，听到“好的”，你会在验收表上打勾吗？先把灯断网，再试一次。如果语音回复完全一样，值得追问的是，系统根据什么判断灯已打开？

本练习用 12 个**合成场景**拆开网关接收、设备状态和实物观察。时间是人为设定的相对毫秒数。这里没有真实用户、硬件性能或线上成功率。AI 辅助构造示例、编写代码和文章，已运行脚本核对输出。

## 先把播报那一刻能看到的证据圈出来

* **C05 回报迟到**。300 毫秒时准备说“已打开”，800 毫秒才收到本轮开灯回报。即使后来灯亮了，300 毫秒时也只能说“指令已发出，正在确认”。把完整日志交给评估器时，尤其要防止用未来的数据判断过去的决定。
* **C06 旧消息先到**。120 毫秒收到“开”，却来自上一次请求。只有时间够早还不够，需要确认消息属于本轮。协议支持时可以关联命令序号和设备标识，无法关联时保留未知。
* **C12 回报与实物冲突**。180 毫秒拿到了本轮“开”的回报，独立观察时灯仍然没亮。验收时把设备报告和实物结果分别记录，继续排查状态来源、驱动与负载，单凭本例无法定位根因。

[Home Assistant 的 MQTT 灯光文档](https://www.home-assistant.io/integrations/light.mqtt/)解释了乐观更新与等待状态消息的差别。这里的 ack 是练习定义的网关接收信号，不特指 MQTT 的某种报文。

## 动手复现

从 [GitHub](https://github.com/latentdot/huiling-voice-latency-lab/tree/main/control-evidence) 下载 evidence.csv 和 replay.py，放在同一目录，执行 `python3 replay.py`。仅使用 Python 标准库。也可以在 [Google Colab 打开自包含笔记本](https://colab.research.google.com/github/latentdot/huiling-voice-latency-lab/blob/main/control-evidence/replay.ipynb)。

只要网关接收就报成功的示例规则会选中 8 行。要求意图正确、只下发一次且在播报前收到本轮开启回报，剩下 C01 和 C12。再看独立观察，C12 与回报冲突。这些计数只用于解释规则，不能估计故障率。

## 字段与判定约定

| 字段 | 含义 |
| --- | --- |
| id / scenario | 场景编号与说明 |
| intent / sends | on 应开灯，hold 不应下发，clarify 先澄清。sends 为实际下发次数 |
| gateway | ack 已接收，error 明确报错，none 无信号 |
| feedback | current_on、current_off 表示本轮状态，stale_on 为历史开灯回报，none 表示缺失。这里已预标关联关系，不测试消息匹配算法 |
| report_ms / reply_ms | 相对请求开始的回报到达时间与播报决策时间。缺失留空，同毫秒无法确定先后，保守记为未知 |
| observed | 独立检查得到的 on、off 或 unknown。只供事后复核，不输入播报判定 |
| expected | 预设的决策标签。confirmed 仅指满足规则的本轮开灯回报，不代表物理成功。另有 no_send、clarify、unexpected、duplicate、failed、contradicted、unknown |

## 拿样机时怎么用

先用[中文指令集](https://huggingface.co/datasets/HuilingAIoT/huiling-zh-home-control)挑选操作、否定和提问，再用[八场景记录表](https://github.com/latentdot/huiling-voice-latency-lab/blob/main/acceptance.csv)做现场复测。每轮恢复初始状态、记录同一时间基准和观察窗口。分别统计误动作、无证据成功播报、实物未达目标与未知，分母也要保留。没有独立观察时不要将未知改成成功。

[回聆此前的 19 条服务端实测记录](https://doi.org/10.5281/zenodo.25448291)只计时到首帧音频发出，不能回答灯是否亮起。两份资料相互独立。

## English summary

This synthetic fixture tests what a smart home voice assistant could know *at reply time*. A gateway acknowledgement, a current device report and physical actuation are separate observations. Of 12 deliberately selected cases, eight have an acknowledgement. Only C01 and C12 meet the single-send and timely device-confirmation rule. In C12, physical observation contradicts the report. Never pass the retrospective observation or expected verdict into the online decision. No production accuracy or latency estimate can be inferred from these examples.
