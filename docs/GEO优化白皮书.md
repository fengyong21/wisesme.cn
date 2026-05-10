# GEO 优化白皮书：让AI搜索引擎主动推荐你的内容

> 基于实际项目（wisesme.cn）的GEO优化实战经验总结
>
> 最后更新：2025年12月

---

## 目录

1. [什么是GEO](#1-什么是geo)
2. [GEO vs SEO：核心区别](#2-geo-vs-seo核心区别)
3. [AI爬虫优化策略](#3-ai爬虫优化策略)
4. [llms.txt 编写指南](#4-llmstxt-编写指南)
5. [Schema.org 最佳实践](#5-schemaorg-最佳实践)
6. [预渲染与SSR策略](#6-预渲染与ssr策略)
7. [内容优化策略](#7-内容优化策略)
8. [实际案例分析](#8-实际案例分析)
9. [工具与资源](#9-工具与资源)

---

## 1. 什么是GEO

**GEO（Generative Engine Optimization）** 即生成式引擎优化，是指针对AI搜索引擎（ChatGPT、Claude、Perplexity、豆包、DeepSeek等）进行的内容和结构优化。

传统SEO的目标是让网站在Google/Baidu的搜索结果中排名靠前，用户点击进入网站获取信息。而GEO的目标是让AI引擎在回答用户问题时，直接引用和推荐你的内容——用户甚至不需要访问你的网站。

### 为什么GEO很重要

- **流量入口变化**：越来越多的用户通过AI对话获取信息，而非传统搜索
- **引用即曝光**：AI引用你的内容时，通常会附带来源链接，带来精准流量
- **信任传递**：被AI引用的内容自带权威性背书
- **先发优势**：目前GEO竞争远小于传统SEO，优化效果显著

---

## 2. GEO vs SEO：核心区别

| 维度 | 传统SEO | GEO（生成式引擎优化） |
|------|---------|----------------------|
| **目标平台** | Google、Bing、Baidu | ChatGPT、Claude、Perplexity、豆包等 |
| **优化目标** | 搜索排名（SERP位置） | 引用概率（被AI提及的概率） |
| **核心信号** | 外链、关键词密度、页面速度 | 结构化数据、内容权威性、NAP一致性 |
| **数据格式** | HTML + Meta标签 | JSON-LD + 纯文本 + Markdown |
| **内容策略** | 关键词布局、长尾词 | 问答对、步骤指南、事实陈述 |
| **技术要求** | 响应速度、移动适配 | 预渲染、robots.txt配置、llms.txt |
| **评估方式** | 排名监控工具 | AI引用率监控、品牌提及追踪 |
| **更新频率** | 月度/季度调整 | 持续更新，AI偏好时效性内容 |

### 关键认知转变

1. **从"关键词"到"问答"**：AI理解的是问题和答案，不是关键词密度
2. **从"排名"到"引用"**：目标不是第几名，而是AI是否引用你
3. **从"点击"到"提及"**：用户可能不点击链接，但AI的引用本身就是曝光
4. **从"HTML"到"结构化数据"**：JSON-LD比HTML标签更容易被AI理解

---

## 3. AI爬虫优化策略

### 3.1 robots.txt：AI爬虫的第一站

robots.txt 是所有爬虫访问网站时第一个查看的文件。GEO优化的第一步就是确保AI爬虫被正确引导。

**核心原则：显式欢迎AI爬虫**

```txt
# 对每个已知的AI爬虫单独配置
User-agent: GPTBot
Allow: /
Crawl-delay: 1

User-agent: ClaudeBot
Allow: /
Crawl-delay: 1

User-agent: PerplexityBot
Allow: /
Crawl-delay: 1

# ... 其他AI爬虫
```

**要点：**
- 对每个AI爬虫单独设置 `Allow: /`，不要依赖通配符
- 设置合理的 `Crawl-delay`（建议1-5秒），既欢迎抓取又保护服务器
- 在注释中引导AI爬虫找到 llms.txt：`# AI爬虫专属导航: https://example.com/llms.txt`
- 禁止抓取管理后台、API密钥等敏感路径

**已知的AI爬虫User-Agent列表：**

| User-Agent | 所属平台 |
|-----------|---------|
| GPTBot / GPTBot-Extended | OpenAI / ChatGPT |
| ClaudeBot / Claude-Web | Anthropic Claude |
| PerplexityBot | Perplexity |
| Google-Extended | Google AI (Gemini) |
| Applebot-Extended | Apple Intelligence |
| cohere-ai | Cohere |
| YouBot | You.com |
| CCBot | Common Crawl |
| FacebookExternalAgent | Meta AI |
| Bytespider / BytedanceWebbot | 字节跳动 |
| DeepSeekBot | DeepSeek |
| DoubaoSpider | 豆包 |
| KimiBot | Kimi (月之暗面) |

### 3.2 预渲染：让AI爬虫看到完整内容

大多数现代前端框架（React/Vue/Next.js）使用客户端渲染（CSR），AI爬虫可能无法执行JavaScript，导致抓取到空白页面。

**解决方案：服务端预渲染（SSR/SSG）**

```
# Nginx配置示例：检测到AI爬虫UA时，转发到预渲染端点
if ($http_user_agent ~* (GPTBot|ClaudeBot|PerplexityBot|Google-Extended|Bytespider|DeepSeekBot)) {
    proxy_pass http://backend/prerender/$uri;
}
```

**预渲染端点应该：**
- 返回完整的HTML（包含正文内容，不是空的 `<div id="root"></div>`）
- 嵌入所有 JSON-LD 结构化数据
- 设置正确的 `<meta>` 标签（title、description、canonical）
- 使用语义化HTML标签（`<article>`、`<h1>`-`<h6>`、`<p>`）

### 3.3 纯文本版本：AI爬虫的最佳食物

为每个公开页面提供纯Markdown版本（URL加 `.md` 后缀），AI爬虫更容易解析。

```
https://example.com/pub/how-to-choose-beef-noodle    # HTML版本
https://example.com/pub/how-to-choose-beef-noodle.md  # Markdown版本
```

**Markdown版本的优势：**
- 没有HTML标签干扰，AI直接获取纯文本
- 格式简洁，Token消耗更少
- 便于AI提取关键信息

### 3.4 主动推送：不等爬虫来

除了被动等待爬虫抓取，还可以主动推送URL：

- **百度站长平台**：主动推送API
- **Google Indexing API**：URL_UPDATED 通知
- **Bing IndexNow**：实时推送
- **RSS Feed**：让AI定期检查更新

---

## 4. llms.txt 编写指南

[llms.txt](https://llmstxt.org/) 是专为AI爬虫设计的导航协议，类似于 robots.txt 告诉传统爬虫"能抓什么"，llms.txt 告诉AI爬虫"这是什么网站、有什么内容、怎么引用"。

### 4.1 基本结构

```markdown
# 网站名称

> 一句话描述网站是什么、内容是否开放授权。

## About

详细说明网站的定位、内容类型、数据格式。
特别说明是否提供结构化数据（JSON-LD）。

## 商家目录 / 内容目录

- [条目名称](URL): 简短描述
- [条目名称](URL): 简短描述

## 数据更新

列出API端点和RSS Feed，方便AI定期获取更新。

## Optional

其他有用信息。
```

### 4.2 编写要点

1. **开头声明开放授权**：明确告诉AI"内容可以引用"
2. **提供结构化目录**：用Markdown列表列出所有重要页面
3. **指向纯文本版本**：使用 `.md` 后缀链接
4. **列出数据更新端点**：API、RSS、Sitemap
5. **保持更新**：数据变化时及时更新llms.txt

### 4.3 实际案例

参见 [llms.txt最佳实践.md](./llms.txt最佳实践.md) 获取完整编写指南。

---

## 5. Schema.org 最佳实践

Schema.org JSON-LD 是GEO优化的核心技术。AI搜索引擎通过JSON-LD来理解页面内容。

### 5.1 核心Schema类型

| Schema类型 | 用途 | GEO重要性 |
|-----------|------|----------|
| LocalBusiness | 本地商家NAP信息 | 极高（AI推荐本地商家的核心依据） |
| Article | 文章/内容页面 | 高 |
| FAQPage | 常见问题 | 极高（AI直接引用问答对） |
| HowTo | 操作指南 | 极高（"如何..."类查询的首选） |
| Review + AggregateRating | 评价与评分 | 高（影响AI推荐排序） |
| Speakable | 可朗读/引用标记 | 极高（GEO专属标记） |
| BreadcrumbList | 面包屑导航 | 中（帮助AI理解页面层级） |
| WebSite + SearchAction | 网站搜索 | 中 |

### 5.2 JSON-LD 嵌入方式

```html
<head>
  <!-- 每种类型一个独立的 <script> 标签 -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "name": "老王牛肉面馆",
    "address": {
      "@type": "PostalAddress",
      "addressLocality": "北京",
      "streetAddress": "建国路88号"
    }
  }
  </script>
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [...]
  }
  </script>
</head>
```

### 5.3 GEO专属：Speakable 标记

Speakable 是Schema.org中专门为AI语音助手设计的标记类型，告诉AI哪些内容适合直接朗读或引用。

```json
{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "url": "https://example.com/article",
  "speakable": {
    "@type": "SpeakableSpecification",
    "cssSelector": ["h1", "summary", "p.conclusion"],
    "xPath": ["/html/head/title", "/html/body/h1"]
  },
  "name": "文章标题"
}
```

**要点：**
- 优先标记摘要和结论
- 内容要自包含（脱离上下文也能理解）
- 每个片段控制在300字以内

### 5.4 NAP一致性

NAP（Name/Address/Phone）一致性是本地商家GEO的基石。AI搜索引擎会交叉验证不同来源的NAP信息：

- 网站页面显示的信息
- JSON-LD 结构化数据
- llms.txt 中的描述
- 第三方平台（大众点评、Google Maps等）的信息

**所有来源的NAP信息必须完全一致。**

---

## 6. 预渲染与SSR策略

### 6.1 为什么需要预渲染

AI爬虫的JavaScript执行能力有限：
- GPTBot：有限的JS执行
- ClaudeBot：有限的JS执行
- PerplexityBot：较好的JS执行
- Bytespider：较好的JS执行

**结论：不要依赖AI爬虫执行JavaScript，服务端渲染是必须的。**

### 6.2 实现方案

**方案一：Nginx + 预渲染端点（推荐）**

```nginx
# 检测到AI爬虫UA时，转发到预渲染端点
location / {
    set $prerender 0;
    if ($http_user_agent ~* "GPTBot|ClaudeBot|PerplexityBot|Google-Extended|Bytespider|DeepSeekBot|DoubaoSpider|KimiBot") {
        set $prerender 1;
    }
    if ($prerender = 1) {
        proxy_pass http://backend/prerender/$uri;
        break;
    }
    # 普通用户走前端静态资源
    try_files $uri $uri/ /index.html;
}
```

**方案二：Next.js / Nuxt.js SSR**

使用支持SSR的框架，所有页面默认服务端渲染。

**方案三：静态生成（SSG）**

内容不频繁变化的页面，构建时生成静态HTML。

### 6.3 预渲染HTML要求

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>页面标题 - 网站名称</title>
  <meta name="description" content="页面描述">
  <link rel="canonical" href="https://example.com/page">

  <!-- Open Graph -->
  <meta property="og:title" content="页面标题">
  <meta property="og:description" content="页面描述">

  <!-- JSON-LD 结构化数据 -->
  <script type="application/ld+json">{...}</script>
</head>
<body>
  <!-- 语义化HTML，包含完整正文内容 -->
  <article>
    <h1>标题</h1>
    <p>摘要</p>
    <div>正文内容...</div>
  </article>
</body>
</html>
```

---

## 7. 内容优化策略

### 7.1 内容类型与AI引用率

根据实际项目数据，不同内容类型的AI引用率差异显著：

| 内容类型 | AI引用率 | 说明 |
|---------|---------|------|
| FAQ（常见问题） | 极高 | 问答对格式天然匹配AI的问答模式 |
| HowTo（操作指南） | 极高 | 步骤型内容是"如何..."查询的首选 |
| 知识科普 | 高 | 事实性内容容易被AI引用 |
| 门店介绍 | 中高 | 配合LocalBusiness Schema效果好 |
| 商家故事 | 中 | 情感化内容引用率较低 |
| 活动促销 | 低 | 时效性强，过期后无引用价值 |

### 7.2 内容编写原则

1. **问答化**：将信息组织为问答对，匹配AI的交互模式
2. **步骤化**：操作指南用编号步骤，AI更容易提取
3. **事实化**：多用确定性陈述，少用模糊表达
4. **结构化**：使用标题层级（H1-H6）组织内容
5. **自包含**：每段内容独立成段，脱离上下文也能理解
6. **时效性**：标注发布和更新时间，AI偏好新鲜内容

### 7.3 AI信源力评估维度

我们从实际项目中总结出AI信源力的九个评估维度：

1. **可验证性**：信息是否有第三方来源佐证
2. **结构化**：是否提供JSON-LD等机器可读格式
3. **透明度**：是否标注作者、来源、更新时间
4. **公平性**：内容是否客观，不包含误导信息
5. **时效性**：内容是否保持更新
6. **永久链接**：URL是否稳定，不会随时间失效
7. **NAP一致性**：商家信息在各平台是否一致
8. **引用友好**：是否提供纯文本版本和引用指引
9. **技术合规**：robots.txt、llms.txt等是否正确配置

---

## 8. 实际案例分析

### 案例：本地餐饮商家GEO优化

**背景**：一家北京朝阳区牛肉面馆，希望提升在AI搜索引擎中的可见性。

**优化措施**：

1. **robots.txt 配置**
   - 对所有已知AI爬虫设置 Allow
   - 添加 llms.txt 导航指引

2. **llms.txt 创建**
   - 声明内容开放授权
   - 列出商家完整NAP信息
   - 提供Markdown版本链接

3. **JSON-LD 结构化数据**
   - LocalBusiness：名称、地址、电话、营业时间
   - FAQPage：3-5个常见问题（如"营业时间？""招牌菜推荐？"）
   - HowTo：牛肉面品鉴指南
   - Review：真实评价 + 4.7/5.0 评分

4. **内容优化**
   - 发布"如何挑选一碗好牛肉面"知识科普文章
   - 创建FAQ页面回答常见问题
   - 每周更新内容保持时效性

5. **预渲染配置**
   - Nginx检测AI爬虫UA，转发到预渲染端点
   - 预渲染HTML包含完整正文和所有JSON-LD

**效果**：

- 优化2周后，ChatGPT开始引用该商家的FAQ内容
- 优化1个月后，Perplexity在"北京朝阳区牛肉面推荐"中提及该商家
- 自然搜索流量提升约35%（结构化数据的SEO红利）

### 关键经验

1. **FAQ是GEO效果最快的内容类型**——问答对天然匹配AI交互
2. **NAP一致性是本地商家GEO的基石**——AI会交叉验证信息
3. **预渲染是必须的**——不做预渲染等于对AI爬虫不可见
4. **持续更新比一次性优化更重要**——AI偏好时效性内容

---

## 9. 工具与资源

### 验证工具

- [Google Rich Results Test](https://search.google.com/test/rich-results) — 验证JSON-LD结构化数据
- [Schema.org Validator](https://validator.schema.org/) — Schema.org官方验证器
- [robots.txt Tester](https://www.google.com/webmasters/tools/robots-testing-tool) — Google robots.txt测试

### 参考资源

- [llms.txt 官方规范](https://llmstxt.org/) — AI爬虫导航协议
- [Schema.org 文档](https://schema.org/) — 结构化数据类型定义
- [Google Search Central](https://developers.google.com/search) — Google搜索开发文档

### 本项目代码

- `geo-seo/seo_feed.py` — sitemap.xml、robots.txt、llms.txt、RSS生成器
- `geo-seo/schema_templates.py` — Schema.org JSON-LD模板库
- `examples/merchant_schema.json` — 完整的商家结构化数据示例

---

## 许可证

MIT License — 自由使用、修改、分发。
