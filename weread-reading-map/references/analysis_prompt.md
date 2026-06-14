# Analysis Prompt

Use this prompt after collecting the user's WeChat Reading data through the official skill.

Replace the final data block with the collected source material or summarized raw notes before running it.

```text
你现在要基于我提供的微信读书数据，生成一份可直接渲染为“阅读版图”网页的结构化 JSON。

请综合分析这些信息：
- 书架 / 已读书目
- 阅读统计
- 划线与笔记
- 代表书籍、作者、类别、关键词

目标不是写散文，而是输出固定结构的数据，用于填充一个已经定稿的 HTML 模板。

请严格遵守以下要求：
1. 输出 JSON，不要输出解释，不要加代码块。
2. 核心主题控制在 6-8 个。
3. `core_themes` 按 `weight` 从高到低排序。
4. `theme_links` 只保留最重要的 6-10 条。
5. 所有判断尽量基于具体阅读证据，不要空泛抒情。
6. 如果某一项证据不足，可以谨慎推断，但不要缺少必填字段。
7. 页面风格已经固定，所以请优先保证字段稳定、长度适中、适合网页展示。

请使用如下 JSON 结构：

{
  "title": "我的阅读版图",
  "generated_at": "",
  "profile_summary": "",
  "top_insights": [],
  "core_themes": [
    {
      "id": "theme_1",
      "name": "",
      "short_label": "",
      "summary": "",
      "keywords": [],
      "representative_books": [],
      "evidence_keywords": [],
      "weight": 0,
      "display_color": "#000000"
    }
  ],
  "theme_links": [
    {
      "source": "theme_1",
      "target": "theme_2",
      "reason": "",
      "strength": 0
    }
  ],
  "long_term_focus": [],
  "emerging_interest": ""
}

下面是微信读书源数据：

{{SOURCE_DATA}}
```
