---
name: xhs-fitness-note-publisher
description: "Use when the user asks for 小红书素材、笔记、发布、封面、生图 prompt、动作分镜、错误动作图、肌肉透视图 or muscle-force diagrams for fitness movements such as push-ups, squats, Bulgarian split squats, stretches, bodyweight drills, dumbbell/kettlebell progressions, or exercise form education."
---

# 健身动作小红书发布

用这个 skill 产出一套可发布的健身动作小红书素材：资料来源、草稿、纯文本发布稿、中文生图 prompt、统一风格图片、封面、轻标注发布图，并在用户明确要求时发布到小红书。

## 工作流

1. 校准动作名称、版本和目标
   - 确认标准动作名称、常见误称、训练版本：自重、负重、器械、拉伸、康复倾向等。
   - 用户说错动作名称时先纠正，再继续。
   - 用户指定“参考某文件夹结构”时，只复用结构，不复用旧动作内容。

2. 创建素材包
   - 使用 `scripts/scaffold_note.py` 创建目录。
   - 目录名格式：`<exercise-slug>-<variant>-YYYYMMDD`。
   - 标准目录：`README.md`、`research/sources.md`、`notes/`、`exports/`、`prompts/`、`images/`。

3. 做严谨科普
   - 优先查 NASM、ACE、ExRx、Physiopedia 等可信资料。
   - 区分主发力肌群、协同肌群、稳定肌群。
   - 不写“必然伤膝”“一定伤腰”“绝对不能超过脚尖”等恐吓式绝对结论。
   - 错误动作后果使用“可能增加压力”“容易代偿”“降低目标肌群刺激”“影响动作控制”。

4. 写小红书内容
   - `notes/` 写完整草稿。
   - `exports/xhs-copy-plain.md` 写小红书纯文本发布稿。
   - 小红书正文不依赖 Markdown 渲染，不直接发布 Markdown 标题和无序列表。
   - emoji 适中：用于小标题、重点肌群、工具、错误和口令提示，不要满屏，也不要单调。
   - “这个动作练什么”后面写“推荐工具和平替方案”。
   - 可以写负重进阶，但要说明前提是基础动作稳定、可控。

5. 写中文 Markdown prompt
   - 每张图一个 `.md` prompt，包含：标题、输出文件、正向提示词、负向提示词。
   - 图片内不生成中文或英文文字，文字后期叠加。
   - 标准动作拆成单动作单图：起始姿势、下降/过渡、底部/关键位、起身/完成。
   - 错误动作使用单错单图。
   - 动作要点依赖多视角时，必须补全必要视角，不用单个侧面图替代关键角度。
   - 每篇单独生成封面，封面突出动作名和核心主题。

6. 生成图片
   - 默认使用 imagegen CLI：

```bash
python3 /root/.codex/skills/.system/imagegen/scripts/image_gen.py generate \
  --prompt-file <prompt.md> \
  --size 1024x1536 \
  --quality high \
  --out <素材包>/images/<文件名>.png
```

   - 多张独立图可以并发生成；每张图必须有独立 prompt 和独立输出路径。
   - 生成前确认用户是否允许把 prompt 发到外部图片接口；用户已明确授权时，遇到沙箱网络限制要用必要提权重试。
   - 不覆盖旧图；使用 `v2`、`v3`、`cn` 等版本化文件名。

7. 生成发布图
   - 使用 `scripts/render_publish_images.py` 或同等方式生成 `images/publish-vN/`。
   - 发布图使用柔和字体观感、浅色半透明标签、细边框或无边框。
   - 避免大块白底卡片遮挡动作主体、肌肉透视和受力线。
   - 动作图只保留少量定位标注和一行短提示；详细解释放正文。

8. 发布前检查
   - 图片数量齐全，封面在第一张。
   - 发布图为 4:5 竖图。
   - 同一组图环境、地面、辅助物和光线一致。
   - 正文为纯文本发布稿，标签通过 `tags` 参数传。
   - 小红书 MCP 当前没有更新已发布笔记的工具；替换线上内容时重新发布，旧帖由用户决定保留或删除。

9. 发布
   - 只有用户明确要求“发布”时调用小红书发布工具。
   - 使用 `exports/xhs-copy-plain.md` 抽取标题、正文和 tags。
   - 使用 `images/publish-vN/` 的封面和内容图发布。

## 参考资料

- 内容规范：`references/content-standard.md`
- 图片规范：`references/image-standard.md`
- 发布规范：`references/publishing.md`
- 脚手架：`scripts/scaffold_note.py`
- 发布图渲染：`scripts/render_publish_images.py`
