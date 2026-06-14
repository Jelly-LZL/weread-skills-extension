# Analysis Prompt

Use this prompt after collecting the user's WeChat Reading data through the official skill.

Replace the final data block with the collected source material or summarized raw notes before running it.

```text
你现在要基于我提供的微信读书数据，生成一份可直接渲染为“认知变迁”网页的结构化 JSON。

请综合分析这些信息：
- 书架 / 已读书目
- 阅读统计
- 划线与笔记
- 不同年份或阶段的主题变化
- 代表书籍、作者、类别、关键词

目标不是写散文，而是输出固定结构的数据，用于填充一个已经定稿的 HTML 模板。

请严格遵守以下要求：
1. 输出 JSON，不要输出解释，不要加代码块。
2. `stages` 保持 3-5 个阶段，按时间顺序排列。
3. `turning_points` 优先提炼最关键的 3 次认知转向。
4. `threads.stable`、`threads.growing`、`threads.fading` 都要保留，且每组控制在 1-2 条。
5. 所有判断尽量基于具体阅读证据，不要空泛抒情。
6. 如果某一项证据不足，可以谨慎推断，但不要缺少必填字段。
7. 页面风格已经固定，所以请优先保证字段稳定、长度适中、适合网页展示。

请使用如下 JSON 结构：

{
  "title": "我的认知变迁",
  "intro": {
    "profile_summary": "",
    "stable_core": "",
    "emerging_shift": ""
  },
  "stages": [
    {
      "id": "stage_1",
      "name": "",
      "period": "",
      "core_topics": [],
      "representative_books": [],
      "summary": ""
    }
  ],
  "turning_points": [
    {
      "id": "turn_1",
      "period": "",
      "from": "",
      "to": "",
      "change": "",
      "evidence_book": "",
      "evidence_note": ""
    }
  ],
  "threads": {
    "stable": [],
    "growing": [],
    "fading": []
  },
  "closing": {
    "summary": "",
    "final_takeaway": ""
  }
}

下面是微信读书源数据：

{{SOURCE_DATA}}
```
