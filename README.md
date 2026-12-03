# Voice Production Studio

[下载 Skill ZIP · Download the Skill](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/voice-production-studio.zip) · [中文使用说明](#中文使用说明) · [English guide](#english-guide)

把主题、文稿或录音做成可朗读的台词、多人录制单或配音。Voice Production Studio 在 Lumi / Lumina AI Studio 中安排两次关键选择：先确认怎么做，需要新配音时再试听并选定声音。

## 中文使用说明

1. **导入。** 下载上方的 `voice-production-studio.zip`，保持压缩状态。在托管智能体的自定义 Skills 管理页上传这个文件，再将 `voice-production` 添加到供 AI Studio 使用的 Agent。使用火山方舟北京区时，可从[技能管理页](https://console.volcengine.com/ark/region:cn-beijing/managed-agents/skills)进入。
2. **开始任务。** 在已启用该 Skill 的 Agent 对话里给出主题、台词或参考录音，说明想拿到口播稿、录制单、音频还是字幕。指定作品语言；有逐字朗读、时长、角色或专名读法要求时一并写明。
3. **提交方案。** 在原生问题卡里确认或调整方案，点击提交后开始制作。Lumi 默认用中文提问，Lumina 默认用英文提问。即使卡片是英文，也可以制作中文配音。
4. **试听并交付。** 需要新配音时，先播放短样本，再在选声卡里选择要使用的声音，或要求调整后再听。提交后才合成正式音轨。只要台本或录制单的任务在方案确认后直接出稿。

可以直接在 Studio 试用这段请求：

> 请用 Voice Production Studio 把下面的通知做成一段普通话双人播报。主持人提问，向导回答。保留地点和时间。先让我确认方案，再给我两种向导声线试听，选好后输出完整音频。通知原文：试听会在 A3 录音室举行，下午两点开门，两点半开始。

原生问题卡由 Studio 的交互工具提供。会话缺少该工具时，流程会在确认处暂停。生成试听和成音需要 Agent 已接入语音合成工具。录制单可直接交给真人配音；需要定时字幕时，以最终音轨对时。

## English guide

1. **Import the Skill.** Download `voice-production-studio.zip` using the link above. Upload the ZIP as a custom Skill in your managed agent's Skills settings, then attach `voice-production` to the agent you use in AI Studio.
2. **Give the agent a brief.** Provide a topic, a script, or a reference recording. Specify the output language and what you want back: a spoken script, a recording sheet, audio, or captions. Include any timing, pronunciation, or verbatim-reading requirements.
3. **Submit the plan.** Review the native question card and submit your choices. Cards default to Chinese in Lumi and English in Lumina. The script and recording follow the language you request.
4. **Choose a take.** For new audio, listen to the short previews, then use the voice card to pick a take or request a revision. The agent proceeds to the full recording after submission. Script-only tasks finish after the brief is approved and the script is written.

Example request:

> Use Voice Production Studio to make a two-speaker announcement in English. A host asks where the listening session is, and a guide answers. Keep these details: Studio A3, doors at 2 p.m., session starts at 2:30. Let me approve the plan and audition two voices for the guide before recording the full announcement.

Your Studio agent needs its native question tool to display the cards and a connected text-to-speech tool to produce previews and audio. If the question tool is unavailable, the Skill pauses at the approval step.

## Source files

- [Skill instructions](voice-production/SKILL.md)
- [Recording and pronunciation guide](voice-production/references/recording-guide.md)
- [Review and delivery guide](voice-production/references/review-and-delivery.md)
- [Two-speaker recording sheet and supporting files](voice-production/assets/voice-session/)

The production workflow draws on [OpenMontage](https://github.com/OpenMontageInc/OpenMontage).
