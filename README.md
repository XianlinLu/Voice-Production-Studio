# Voice Production Studio · 语音制作

把一段台词写成 SeedAudio 1.5 可以使用的语音提示词。在 Lumina Canvas 里，先挑一句最难念的原话试听，选好停顿和重音，再录完整旁白。也可以只取提示词，交给自己的语音工具。

**[下载语音 Skill ZIP](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/voice-production-studio-audio.zip)** · [查看 SKILL.md](voice-production-studio/SKILL.md) · [实操教程](#实操教程) · [English guide](#english-guide)

需要从剧本、分镜做到剪辑和交付？[下载影视版 ZIP](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/film-production-studio.zip) · [影视版使用说明](docs/film-production-studio.md)

## 成片对照

点击画面播放，**点扬声器打开声音**。左边是 Genmedia 原片，右边是 Lumina 使用语音 Skill 制作的版本。两版的画面、脚本和片长也有差异，建议按下方的时间点听一句完整的旁白。

### 宇宙大爆炸 · 长术语在哪里换气？

听右侧 **00:57–01:04**。留意“身边”之后的停顿，再听“宇宙微波背景辐射”这八个字能否一口气听清。

<table>
<tr><th width="50%">Genmedia 原片 · 1:51</th><th width="50%">Lumina + Skill · 1:36</th></tr>
<tr>
<td>

https://github.com/user-attachments/assets/8fe3c222-3242-40bb-a48e-4473b0051d1d

[下载原片 · 1080p](docs/media/cosmos-genmedia.mp4)

</td>
<td>

https://github.com/user-attachments/assets/b6e64657-d72c-40af-b134-a4215801ee3f

[下载配音版 · 1080p](docs/media/cosmos-lumina.mp4)

</td>
</tr>
</table>

### 界面动效 · 怎样听出动作和反馈？

听右侧 **00:20–00:27**。先听“卡片展开”怎样接到“详情页”，再听“按钮按下”怎样接到“指令已经被接收”。两次操作之间有一次清楚的换气。

<table>
<tr><th width="50%">Genmedia 原片 · 5:28</th><th width="50%">Lumina + Skill · 2:31</th></tr>
<tr>
<td>

https://github.com/user-attachments/assets/6eecde2c-0291-4f3b-ae32-3357d019ace0

[下载原片 · 1080p](docs/media/motion-genmedia.mp4)

</td>
<td>

https://github.com/user-attachments/assets/7b966fb8-4459-477b-9257-b0b648894e7e

[下载配音版 · 1080p](docs/media/motion-lumina.mp4)

</td>
</tr>
</table>

## 实操教程

### 1. 在画布中选择 Skill

在 Lumina 打开 **Canvas → Skill → My Skills**。已有 **Voice Production Studio** 时，在当前对话中选中它即可。首次使用按以下步骤导入。

1. 下载 [voice-production-studio-audio.zip](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/voice-production-studio-audio.zip)，保持 ZIP 格式。
2. 点 **Create Skill**，名称填 `Voice Production Studio`，简介可填“为旁白、口播和对白编写语音提示词”。
3. 点 **Upload**，选择 ZIP。确认编辑区出现 `SKILL.md` 后点 **Save**，回到画布，在当前对话的技能菜单中引用它。

准备好逐字稿、说话人和使用场景。需要配合镜头时，再给出能说话的时间范围。只写提示词就能开始练习，生成可播放的声音还需要当前 Agent 接入文生音频工具。

### 2. 用一句台词试音

**练习一 · 先看提示词**

> 请用 Voice Production Studio 为「宇宙－古光」写一份普通话纪录片旁白提示词。保留原句“这束最古老的光，今天仍在我们身边，它就是宇宙微波背景辐射。”像邀请观众一起看夜空，在“身边”后换气，最后的术语连读。只给提示词，暂不生成音频。

一份可以直接提交的提示词如下。

```text
普通话纪录片旁白。单人近讲，声音沉稳，语速中慢，保留自然呼吸，无配乐和环境声。
只朗读引号中的原句：“这束最古老的光，今天仍在我们身边，它就是宇宙微波背景辐射。”
前半句轻声引导。说完“身边”停半拍，再引出概念。完整连读“宇宙微波背景辐射”，平稳收尾。
```

**练习二 · 直接要一段音频**

> 请用 Voice Production Studio 生成「动效－操作反馈」的普通话旁白，返回可播放的音频。逐字读“卡片展开，你立刻知道它变成了详情页；按钮按下，你确信指令已经被接收。”像在给同事演示操作。每个动作紧接它的反馈，在第二个动作前换气。单人近讲干声，无配乐。

核对时把引号里的话单独读一遍。原词、顺序和重复字都要保留。再看引号外的提示，确认能听出在哪个词停、从哪里接着说。

### 3. 生成音频，放回画面试听

第一条练习确认后，可以接着发“请按刚才的提示词生成「宇宙－古光」，按片段名返回音频。”如果只收到文字，请检查当前 Agent 是否具备文生音频能力，音频仍待生成。

- **先只听声音。** 对照逐字稿，核对数字、专名、中英文混读和重复字。
- **再看画面。** 概念出现时有没有听清术语？按钮按下时，旁白是否已经讲到了下一步？
- **最后量时长。** 已有镜头时，可用 `[1.0s:3.0s]` 标明发声窗口。把实际音频放回时间线，按真实起止点检查剪辑。

### 4. 只重做有问题的句子

| 听到的问题 | 可以直接发送的修改要求 |
| --- | --- |
| 长术语被拆成两截 | 只改「宇宙－古光」。把换气移到“身边”后面，连读“宇宙微波背景辐射”。原词和声线保持不变。 |
| 两次操作听成一串 | 只改「动效－操作反馈」。第一组说到“详情页”再换气，从“按钮按下”开始第二组。 |
| 自然语速下超出镜头 | 保留原稿，告诉我实际超出几秒。我来决定延长镜头，还是先确认一版短稿。 |

试听新旧片段的接缝。交付时把片段名、最终台词、音频文件和实测时长放在一起，方便剪辑时找到对应的版本。

### 换成双人对白

把声音特征写在角色名后，把每次接话的时机放在台词外面。

> 小禾（声音清亮）轻声问：“你，你到了？”第一个“你”后略停。等她说完，阿远再回答：“刚到。”尾字短收。只读角色台词。

先听两个“你”是否都在，再听阿远有没有抢话。用同样的方法试好下一段里最容易听混的一句，再沿用确认过的读法。

**适用范围**　这个版本使用文本描述。要参考已有视频，请提供逐字稿、声音描述和时间窗。真实音色复刻、自动对口型和人声分离需要另行处理。

## English guide

[Download the voice Skill](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/voice-production-studio-audio.zip) and import the ZIP in **Lumina Canvas → Skill → Create Skill → Upload**. Check that `SKILL.md` appears, save, then select **Voice Production Studio** in the current conversation. Lumi defaults to Chinese and Lumina to English for instructions. Specify the language of the recording separately.

1. Pick a line with a difficult term or two actions that could run together. Provide the exact words, speaker, intended delivery and any timing constraints.
2. Ask for a SeedAudio 1.5 prompt, or request playable audio if the agent has a text-to-audio tool. Keep directions outside the spoken line.
3. Listen once against the script, then against the picture. Revise only the affected line and check the duration of the new take.

> Create a dry English voiceover for “Card expansion”. Read exactly “The card opens into a detail page. Press the button and the check mark appears.” Speak like a designer demonstrating the interface. Keep each action close to its result and take a breath between the two examples. Return the prompt only.

In the [video comparisons](#成片对照), unmute the right-hand players. Listen for the long term at **00:57** in the first film and the two action–response pairs at **00:20** in the second. Each player has a separate 1080p download link.

## 版本与下载

| 版本 | 导入包 | 适用任务 |
| --- | --- | --- |
| Voice Production Studio | [语音版](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/voice-production-studio-audio.zip) · [兼容下载地址](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/voice-production-studio.zip) | 语音提示词、试音、旁白和对白。两个链接提供同一份包。 |
| Film Production Studio | [影视版](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/film-production-studio.zip) · [使用说明](docs/film-production-studio.md) | 剧本、分镜、素材、剪辑与交付。影视版保留原技能标识 `voice-production`。 |
