# xhs-location-photo-planner

一个用于生成地点拍摄策划的 Codex skill：从小红书和公开资料中整理真实地点的人像拍摄点位、动线、服装道具、设备清单、参考图索引、3:4 竖版 PDF、逐页图片和发布文案。

## 能做什么

- 整理地点拍摄攻略、约拍攻略、公园/园区/街区拍照点位。
- 优先提炼小红书真实笔记中的点位、路线、季节状态、姿势和避坑信息。
- 生成 18 页内的 3:4 竖版手机阅读 PDF。
- 导出 PDF 逐页图片，适合做图文平台发布素材。
- 生成 12-15 张分类人像参考图索引和联系表。
- 生成发布标题、摘要/正文和轻互动提示。
- 可选归档到你本地已经配置好的云文档/网盘工具。

## 安装

把本目录复制到 Codex skills 目录，例如：

```bash
cp -R xhs-location-photo-planner ~/.codex/skills/xhs-location-photo-planner
```

然后重启 Codex，或让 Codex 重新加载 skills。

## 使用

可以直接说：

```text
请为北京双秀公园做一份小红书拍摄策划，偏女生人像，5月下旬，输出PDF、逐页图片、参考图和发布文案。
```

如果你有固定器材、模特风格、拍摄日期或云端归档目录，也可以一起说明。

## PDF 生成脚本

脚本在 `scripts/build_mobile_photo_pdf.py`，需要 Python 和 Pillow：

```bash
python3 -m pip install pillow
python3 scripts/build_mobile_photo_pdf.py references/mobile-pdf-spec-example.json --out demo.pdf
```

JSON 示例见 `references/mobile-pdf-spec-example.json`。

## 隐私和合规说明

这个公开版不包含任何账号、Cookie、密钥、私有飞书目录、个人邮箱或本机绝对路径。云端归档、联系人、目标文件夹都应在使用时由用户自己提供，或通过本地环境配置。

使用小红书等平台资料时，请只在你有权访问的页面中做人工整理和摘要，不要绕过登录、验证码、风控或访问限制。参考图应保留来源标注，并按你的使用场景处理版权和删除联系信息。

## License

MIT
