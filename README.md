# Huiling AIoT Voice Latency Lab · 智能家居语音控制验收

[回聆（杭州）科技有限公司](https://huilingaiot.com/)（回聆科技） · [原数据 DOI](https://doi.org/10.5281/zenodo.25448291) · [32 条中文合成指令](https://huggingface.co/datasets/HuilingAIoT/huiling-zh-home-control)

**新增 · [AI 说“灯已打开”，灯却没亮，怎么验收？](control-evidence/README.md)**　[在 Colab 运行 12 条模拟场景](https://colab.research.google.com/github/latentdot/huiling-voice-latency-lab/blob/main/control-evidence/replay.ipynb)　·　[在线分析 19 条真实时延记录](https://huggingface.co/spaces/HuilingAIoT/voice-latency-lab)

**智能家居语音控制回复越快，设备动作就越快吗？** 这个离线小工具展示了一个容易忽略的情况。某些请求很快就进入语音合成队列，因为工具返回了业务错误。单看回复快慢，无法判断设备是否执行。

## 两分钟复现

下载 index.html 后在本地浏览器打开，无需安装依赖，无需上传日志。切换 B 组全部、正常返回和业务错误，再展开样本明细。网页内嵌 Zenodo v1.0 的 19 行匿名数据，按列排序求中位数。原始文件与 Python 独立复算程序见 [Zenodo](https://zenodo.org/records/25448291)。

| 样本 | 条数 | 工具返回至语音入队中位数（ms） | 服务端对话开始至首帧发出中位数（ms） |
|---|---:|---:|---:|
| B 组全部 | 13 | 420 | 3165 |
| B 组正常返回 | 7 | 512 | 3225 |
| B 组业务错误 | 6 | 1 | 2819 |
| A 组正常返回 | 6 | 498.5 | 3511.5 |

2026 年 5 月 13 日测试使用本地应用框架与云端语言模型。24 条中有 4 条缺少工具执行时间，另有 1 条零时长记录无法匹配工具结果。保留异常长耗时和业务错误。两组用例没有配对，不能推断硬件优劣、线上成功率或实际灯具动作速度。

## 给样机评审人员

1. 使用独立的 32 条合成文本检查否定、提问与操作的差别。这些文本与 19 条时延数据没有逐条对应关系。
2. 用 acceptance.csv 记录实机复测。表中是待测场景，结果列留空。每轮先恢复初始状态。记录相对毫秒时间时使用同一时钟，无法观测的字段留空，勿记为零。
3. 分开记录命令是否该发、实际是否发出、设备是否回报、物理动作是否符合预期、播报是否符合证据。没有状态回报时单列未知。用无个人信息的本地测试编号关联记录。
4. 分别报告不应动作却执行的次数及其分母、应执行却未完成的次数及其分母，以及无证据却播报成功的次数。小样本仅用于排查。

## Reproduction and attribution

Open index.html in a browser and filter by tool outcome. The median tool-return-to-speech-queue delay in group B changes from 420 ms overall to 512 ms for normal returns. Six application errors have a median of 1 ms. The server trace stops at the first outgoing audio frame, before playback. Physical actuation requires separate evidence.

Data by 回聆（杭州）科技有限公司, Smart Home Voice Control, v1.0, [DOI 10.5281/zenodo.25448291](https://doi.org/10.5281/zenodo.25448291), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Numeric observations are embedded as arrays for local filtering. AI assisted with post-processing, code and writing. The checklist is a proposed test protocol, not measured results.
