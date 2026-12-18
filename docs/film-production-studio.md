# Film Production Studio · 专业影视制作

将一个创意、一批素材或一条参考片，推进到能审、能改、能交付的影片。适用于 Lumi 和 Lumina AI Studio 的剧情短片、预告片、品牌片、纪录片、动画及已有素材剪辑。也可以只委托一项，例如出分镜、做纸上剪辑或审查粗剪。

**[下载可导入的影视版 ZIP](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/film-production-studio.zip)** · [查看 Skill 入口](../voice-production/SKILL.md) · [English guide](#english-guide)

## 在 AI Studio 使用

1. 下载上方的 `film-production-studio.zip`。在方舟 Agent 的 Skills 管理页上传这个压缩包，并在目标 Studio Agent 上启用该 Skill。首次安装可新建，已有版本时使用当前环境提供的更新入口。影视版沿用技能标识 `voice-production`。需要单独制作旁白时，可使用[语音版](../README.md)。
2. 在会话里给出要做的片子、用途和已有素材。区分“允许剪进片子”的素材和“只借鉴手法”的参考片。可以指定片长、比例、作品语言、预算或先交哪一步。Lumi 默认用中文沟通，Lumina 默认用英文沟通。
3. 先在 Studio 原生问题卡上选导演方案。审看剧本、分镜、候选素材或样片后，提交选择才能推进相应步骤。可以选修改并说明要改的镜号或时间码。宿主需向 Agent 开放原生提问能力，实际选项和分页样式由 Studio 渲染。生成素材和渲染成片还需相应工具和可用的项目素材。

**创作示例** “把我上传的车站夜景和两条人物素材剪成 45 秒品牌短片。先给三个结尾，保留车门提示音。方案确认后做分镜；出横版母版和一个竖版结尾。”

**单项示例** “这次只要 30 秒预告片的分镜。附件 A 是定稿，B 只参考剪辑节奏。每个镜头列明时长、构图、动作和声音切点。”

## 制作与交付

电影主流程依次完成**调研、提案、剧本、分镜、素材、剪辑、合成和交付**。参考片驱动的项目在提案确认后先审一段可播放的代表性样片。剪辑阶段保留源时间码和版本。合成阶段完成项目约定的调色、声音和字幕，再对导出的实际文件做技术检查与声画审看。纪录片以真实选材和纸上剪辑为核心，角色动画另审角色设计和动作计划。完整映射覆盖 OpenMontage 的 12 条片种流程。[片种表](../voice-production/references/production-routes.md) · [导演与制片手册](../voice-production/references/directing.md) · [剪辑与验收](../voice-production/references/postproduction.md)

包内包含按帧填写的镜头表、JSON 时间线和可选的 Python 剪辑工具。有 FFmpeg / ffprobe 的环境可用它从现有素材导出 H.264 直切粗剪并检查成片规格。配音、复杂合成、音乐及视频生成使用宿主已有的能力。当前验证范围包括本地压缩包、实际媒体拼接与解码检查；Lumi / Lumina 的原生卡及渲染仍待有权限的 Studio 会话联测。

## English guide

Download the **[importable ZIP](https://raw.githubusercontent.com/XianlinLu/Voice-Production-Studio/main/film-production-studio.zip)**, upload it to the agent’s Skills library and enable it for the target Studio agent. The package keeps the existing skill ID `voice-production`. Lumi uses Chinese for project decisions and Lumina uses English. Specify dialogue, caption and delivery languages separately.

Start with a brief and identify which footage may appear in the film. For example, “Cut a 45-second station drama from my rushes. Let us hear the doors close before we see the train leave. Show me three treatments first. Deliver a captioned review cut and a clean master.” For a partial commission, specify the stopping point, such as an approved shooting script or storyboard.

The cinematic route moves through research, proposal, screenplay, shot planning, assets, edit, finishing and delivery. Reference-led films include a short playable look test after treatment approval. Documentary and animation projects follow their own production order. The agent requests creative decisions through the host’s native question cards, waits for submission and tracks revisions against the approved version. The host must expose an interactive question tool and the media capabilities required for each job.

The optional [edit kit](../voice-production/assets/edit-kit) assembles straight-cut picture references from local clips with an optional premixed track. Its QC command decodes the export and checks dimensions, frame rate, total frames and audio-track presence. Final picture, sound and subtitle review is part of delivery. The package and local media path have been checked. Native cards and rendering inside the two Studios await an authorized deployment test.

## 流程来源 / Workflow reference

本项目依据 OpenMontage 的制作阶段和审查节点编写适合 Studio 的工作指令。ZIP 包含本仓库的技能、模板和剪辑工具。项目用到的生成模型与渲染服务由宿主提供。[OpenMontage 制作流程](https://github.com/OpenMontageInc/OpenMontage/tree/ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745/pipeline_defs) · [电影制作清单](https://github.com/OpenMontageInc/OpenMontage/blob/ba0f204eabf9e9e7ecbc7ad2f14a0c4988e39745/pipeline_defs/cinematic.yaml)
