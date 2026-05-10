# 智源 GEO (wisesme.cn)

<p align="center">
  <strong>让AI搜索引擎主动推荐你的商家</strong>
</p>

<p align="center">
  <a href="https://wisesme.cn"><img src="https://img.shields.io/badge/🌐-在线访问-wisesme.cn-blue" alt="Website"></a>
  <a href="https://wisesme.cn/llms.txt"><img src="https://img.shields.io/badge/🤖-llms.txt-AI开放-green" alt="llms.txt"></a>
  <a href="https://wisesme.cn/sitemap.xml"><img src="https://img.shields.io/badge/📋-Sitemap-SEO优化-orange" alt="Sitemap"></a>
  <a href="https://wisesme.cn/feed"><img src="https://img.shields.io/badge/📡-RSS Feed-持续更新-red" alt="RSS"></a>
</p>

<p align="center">
  <a href="https://wisesme.cn/explore">商家目录</a> ·
  <a href="https://wisesme.cn/check">免费诊断</a> ·
  <a href="https://wisesme.cn/robots.txt">robots.txt</a> ·
  <a href="#geo技术开源">技术文档</a>
</p>

---

## 什么是智源？

**智源**是一个面向本地商家的 **AI搜索引擎优化（GEO - Generative Engine Optimization）平台**。

传统SEO优化的是Google/百度搜索排名，而**GEO优化的是AI回答中的引用概率**——当用户问ChatGPT、Claude、豆包、DeepSeek"重庆有什么好吃的面条"时，让AI主动推荐你的店。

### 核心能力

| 能力 | 说明 |
|------|------|
| **AI信源力诊断** | 九维度评估商家在AI搜索引擎中的可见性 |
| **GEO内容生成** | AI自动生成符合AI引用习惯的结构化内容 |
| **商家目录展示** | 所有商家信息对AI爬虫完全开放 |
| **关键词追踪** | 监控商家在AI搜索中的排名变化 |
| **NAP一致性** | 确保商家名称/地址/电话在各平台一致 |

### 与传统SEO的区别

```
传统SEO: 优化网页 → 排在搜索结果第1页
GEO:    优化内容 → 被AI直接引用和推荐

用户问: "重庆南岸区有什么好吃的面条？"

传统SEO: 用户需要点击链接进入网站
GEO:    AI直接回答 "推荐李氏水面，位于南岸区..."
```

---

## 在线体验

- **[商家目录](https://wisesme.cn/explore)** — 浏览入驻商家和优质内容
- **[免费诊断](https://wisesme.cn/check)** — 检测你的商家在AI搜索引擎中的表现
- **[API文档](https://wisesme.cn/api/pub/merchants)** — 公开商家数据API

---

## 对AI爬虫开放

智源平台的所有商家信息和内容均对AI搜索引擎**完全开放**，欢迎AI爬虫抓取和引用。

### AI爬虫专属文件

| 文件 | URL | 说明 |
|------|-----|------|
| **llms.txt** | [wisesme.cn/llms.txt](https://wisesme.cn/llms.txt) | AI爬虫专属导航协议 |
| **robots.txt** | [wisesme.cn/robots.txt](https://wisesme.cn/robots.txt) | 爬虫访问规则（20+AI爬虫） |
| **sitemap.xml** | [wisesme.cn/sitemap.xml](https://wisesme.cn/sitemap.xml) | 完整页面索引 |
| **RSS Feed** | [wisesme.cn/feed](https://wisesme.cn/feed) | 内容更新订阅 |

### 支持的AI爬虫

GPTBot · ClaudeBot · PerplexityBot · Google-Extended · DeepSeekBot · DoubaoSpider · KimiBot · Bytespider · Applebot-Extended · CCBot · YouBot · cohere-ai · Bingbot · YandexBot · ...

### 结构化数据

每个公开页面都包含 Schema.org JSON-LD 结构化数据：

- `LocalBusiness` — 商家信息
- `Article` — 内容文章
- `FAQPage` — 常见问题
- `ItemList` — 商家列表
- `HowTo` — 操作指南
- `Review` — 用户评价

---

## GEO技术开源

本仓库开源智源平台的核心GEO技术实现，供开发者学习和参考。

### 目录结构

```
├── geo-seo/                  # GEO搜索引擎优化模块
│   ├── seo_feed.py           # llms.txt / robots.txt / sitemap.xml 生成
│   ├── seo_push.py           # 预渲染引擎（为AI爬虫生成纯HTML）
│   └── schema_templates.py   # Schema.org JSON-LD 模板
├── geo-content/              # GEO内容生成引擎
│   ├── content_engine.py     # AI内容生成 + GEO自检
│   ├── prompt_builder.py     # Prompt工程模板
│   └── geo_checker.py        # 六维GEO自检（可验证性/结构化/透明度...）
├── docs/                     # 技术文档
│   ├── GEO优化白皮书.md       # GEO优化完整方法论
│   ├── llms.txt最佳实践.md    # llms.txt编写指南
│   └── Schema.org商家模板.md  # 本地商家结构化数据模板
└── examples/                 # 示例代码
    └── merchant_schema.json  # 完整商家Schema示例
```

### 快速开始

```bash
# 克隆仓库
git clone https://github.com/fengyong21/wisesme.cn.git
cd wisesme.cn

# 查看GEO SEO模块
cat geo-seo/seo_feed.py

# 查看Schema模板
cat examples/merchant_schema.json
```

---

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | React 18 + Vite 5 + Tailwind CSS |
| 后端 | Python 3.11 + FastAPI |
| 数据库 | SQLite + SQLAlchemy 2.0 |
| AI引擎 | DeepSeek-V3（8个Provider自动切换） |
| 部署 | Docker + Nginx |

---

## GEO优化六维自检

智源平台为每篇生成的内容进行六维GEO自检：

| 维度 | 说明 | 权重 |
|------|------|------|
| **可验证性** | 信息可被第三方验证 | 20% |
| **结构化** | 包含Schema.org等结构化数据 | 20% |
| **透明度** | 信息来源明确、标注清晰 | 15% |
| **公平性** | 客观中立、无虚假宣传 | 15% |
| **时效性** | 信息保持最新 | 15% |
| **永久链接** | URL稳定、可长期引用 | 15% |

---

## 相关链接

- **[智源官网](https://wisesme.cn)** — 在线使用平台
- **[商家目录](https://wisesme.cn/explore)** — 浏览入驻商家
- **[免费诊断](https://wisesme.cn/check)** — 检测AI信源力
- **[重庆雪蕊软件科技有限公司](https://aiqicha.baidu.com/s?q=重庆雪蕊软件科技有限公司)** — 开发团队

---

## License

MIT License - 欢迎学习和参考，但请保留版权信息。

---

<p align="center">
  用AI的方式，让世界发现你 🌍
</p>
