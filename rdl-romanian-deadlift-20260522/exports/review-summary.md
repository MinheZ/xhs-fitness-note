# Review 摘要

## 当前结论

- 罗马尼亚硬拉素材包已按当前健身笔记规范重写文本结构。
- 推荐发布正文来源：`exports/xhs-copy-plain.md`。
- 推荐配图说明来源：`exports/image-annotations-v3.md`。
- v3 prompt 已按虚拟 3D 解剖训练人偶、单阶段单图和错误四宫格规范补齐。
- v3 原图已生成到 `images/v3-cn-*.png`，并按“非真人摄影、无内置文字、4:5 竖图、肌肉透视和受力线”复核。
- 发布图已生成到 `images/publish-v3/`，轻标注未遮挡主要肌肉透视和动作线。

## 配图清单

1. `images/publish-v3/00-cover.png`：封面。
2. `images/publish-v3/01-start-position.png`：起始姿势。
3. `images/publish-v3/02-hip-hinge-descent.png`：下降阶段。
4. `images/publish-v3/03-bottom-position.png`：底部位置。
5. `images/publish-v3/04-stand-up.png`：起身阶段。
6. `images/publish-v3/05-front-view-bar-path.png`：正面视角。
7. `images/publish-v3/06-common-mistakes.png`：常见错误四宫格。

## 已知取舍

- 保留旧版图片和旧版 prompt，避免破坏历史素材引用；发布时使用 `images/publish-v3/`。
- 新版发布稿不直接依赖 Markdown 渲染，话题标签保留在末尾，发布工具可改用 tags 参数传入。
- 疼痛和旧伤只写停止训练、找专业人士评估，不做医学诊断。
