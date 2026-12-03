# 录制与发音

<a id="studio-cards"></a>
## Studio 问题卡文案

以下是构造原生工具输入时可使用的文案。每次只用当前界面的语言。根据实际任务挑选待决定的问题，一题放两到三个互斥选项。给每个选项一行说明，让用户知道选择会怎样改变成品。有明确推荐理由时，将推荐项排在前面，使用工具支持的推荐标记或本地化标签；沿用宿主自带的“其他”输入。工具只接受单题时逐张调用，所有必答题提交完成后再开工。

| 决定什么 | Lumi 中文 | Lumina English |
| --- | --- | --- |
| 可以怎样处理原文 | **台词** · 这段文字可以怎样处理？<br>**逐字读** · 保留每个词，只调整停顿。<br>**改成口语** · 保留事实，拆开难读的长句。 | **Script** · How closely should the recording follow your text?<br>**Read verbatim** · Keep every word and adjust the pauses.<br>**Adapt for speech** · Keep the facts and break up long sentences. |
| 选择表达方式 | **语气** · 你希望听众听到什么感觉？<br>**娓娓道来** · 像对一位听众讲故事，转折处稍停。<br>**清楚利落** · 重点靠前，句子之间留短停顿。 | **Delivery** · How should the narrator sound?<br>**Conversational** · Tell the story to one listener and pause at each turn.<br>**Crisp and direct** · Lead with the key point and keep pauses short. |
| 已有完整需求 | **制作方案** · 按 30 秒、单人、逐字朗读制作试听吗？<br>**按此方案开始** · 先做一段试听。<br>**调整方案** · 先修改这次制作要求。 | **Production plan** · Make a preview for a 30-second, single-speaker, verbatim read?<br>**Start with this plan** · Create a short preview first.<br>**Adjust the plan** · Change the brief before recording. |
| 已有一条真实试听 | **试听确认** · 用试听 A 的声音和节奏录制全文吗？<br>**采用试听 A** · 按这次试听的设置制作。<br>**调整后再听** · 修改演绎，再生成一段试听。 | **Voice preview** · Use the voice and pacing from Preview A for the full recording?<br>**Use Preview A** · Record with these settings.<br>**Revise the preview** · Adjust the delivery and listen again. |

有多条试听时，用同一句台词生成可比较的样本，在会话内展示实际音频或可访问链接。若卡片支持音频，直接关联到相应选项；否则先展示带有 A、B 等编号的音频，再用相同编号发卡。每个选项写清具体可听差异，例如“A · 句尾轻收，停顿短”或“B · 句子间留白更长”。制作时使用该编号绑定的实际设置。自定义答案若描述一种尚未试听的声音，先生成新试听，再让用户确认。

## 把屏幕上的字变成耳朵能懂的话

保留展示文字和实际读法之间的对应关系。同一串字符有不同读法，例如活动年份“2026”读作“二零二六”，数量“2026 人”读作“两千零二十六人”。“3:05”先判断是钟点、比赛成绩还是音视频位置。缩写、外文名与品牌词优先沿用用户的读法，确有歧义且会影响听者理解时再询问。

配音台词只放要读出的字。“轻声”“笑一下”“停半拍”等写入独立的表演提示栏。普通文本引擎用分句和标点控制节奏；引擎明确支持发音词典或 SSML 时，按该工具的字段传入。逐字稿保留原文，读音转换另存为朗读层，便于核对。

## 给演员或合成器的提示

描述说话人对谁说、希望对方有什么反应、哪几个词承担信息。“先接住对方的疑问，说到地点时放慢，时刻之间留一拍”比堆叠“亲切、专业、自然”更容易执行。两人对话先分别定声，再用一问一答连听。若一个演员兼多个角色，同样保留独立的角色记录。

## 估时与翻配

有代表性试音时，用同角色、同语言的试读速度估时，再计入换人和留白。中文按实际读出的字词估算，英文按读出的词估算，混合语种分开估。统一单位。目标时窗为 6 秒、实测为 7.4 秒时，先判断是否允许改词。可改写就删冗词、重新试读；逐字稿则试调自然停顿或语速。仍有冲突时，给出实测差值，让用户决定放宽时窗还是授权改文。

翻配时保留段号、说话人及源时间窗，译文尽量让动作提示、笑点和关键信息落到相应位置。已经过审的数字、术语和限制条件逐项复核。每个语种分别测量成音时长。

## 复用工作单

复制[工作单清单](../assets/voice-session/session.json)及同目录的 `src/` 作为新任务起点。里面是一段虚构的双人播报，替换其中的数据即可。

- [lines.tsv](../assets/voice-session/src/lines.tsv) 按行存放段号、角色、原文、朗读文本、表演提示及源时间窗。只有朗读文本送入纯文本合成字段。时间值以秒为单位，空白表示未提供。
- [roles.tsv](../assets/voice-session/src/roles.tsv) 保存角色音色与表演方向。工具返回真实音色标识或用户指定标识后再填写。
- [pronunciations.tsv](../assets/voice-session/src/pronunciations.tsv) 记录本项目容易读错的词及适用语境。多语项目按语言区分读法。

工作流参考 [OpenMontage 的配音资产制作流程](https://github.com/OpenMontageInc/OpenMontage/blob/main/skills/pipelines/explainer/asset-director.md)与[本地化配音流程](https://github.com/OpenMontageInc/OpenMontage/blob/main/pipeline_defs/localization-dub.yaml)。
