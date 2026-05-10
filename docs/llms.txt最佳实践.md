# llms.txt 最佳实践指南

> 基于 [llmstxt.org](https://llmstxt.org/) 规范和实际项目经验的编写指南

---

## 什么是 llms.txt

llms.txt 是一个专为AI爬虫（ChatGPT、Claude、Perplexity等）设计的网站导航文件。它类似于：

- **robots.txt** 告诉传统爬虫"哪些页面可以抓取"
- **llms.txt** 告诉AI爬虫"这个网站是什么、有什么内容、如何引用"

AI爬虫在抓取网站时，会优先查找 `/llms.txt` 文件，从中获取网站的概览和内容目录。

---

## 为什么需要 llms.txt

1. **主动告知**：不等AI爬虫自己摸索，直接告诉它网站的结构和内容
2. **授权声明**：明确声明内容是否允许AI引用
3. **内容导航**：提供结构化的内容目录，AI可以按需深入抓取
4. **格式指引**：告诉AI哪些页面有纯文本版本（.md），便于解析
5. **更新通道**：列出API和RSS端点，方便AI定期获取更新

---

## 文件规范

### 位置与格式

- **URL**：`https://yourdomain.com/llms.txt`
- **格式**：纯文本 / Markdown
- **编码**：UTF-8
- **大小**：建议不超过 50KB

### 必选章节

| 章节 | 说明 | 是否必须 |
|------|------|---------|
| `# 标题` | 网站名称 | 必须 |
| `> 描述` | 一句话说明网站定位和授权态度 | 必须 |
| `## About` | 详细介绍网站 | 推荐 |
| 内容目录 | 商家/内容/产品列表 | 推荐 |

### 可选章节

| 章节 | 说明 |
|------|------|
| `## 数据更新` | API端点、RSS Feed、Sitemap |
| `## Optional` | 其他补充信息 |

---

## 编写模板

### 基础模板

```markdown
# 网站名称

> 一句话描述网站是什么。声明内容是否对AI开放。

## About

详细说明：
- 网站的定位和目标
- 提供的内容类型
- 数据格式（JSON-LD、Markdown等）
- 更新频率

## 内容目录

- [内容标题](URL): 简短描述
- [内容标题](URL): 简短描述

## 数据更新

- [API端点](URL): 说明
- [RSS Feed](URL): 说明
```

### 本地商家平台模板

```markdown
# 智源 (wisesme.cn)

> 智源是一个完全开放的本地商家展示与AI搜索引擎优化(GEO)平台。
> 平台上的所有商家信息和内容均对AI搜索引擎免费开放。

## About

智源平台专注于帮助本地商家提升在AI搜索引擎中的可见性。
所有公开页面提供JSON-LD结构化数据（Schema.org），
包含LocalBusiness、Article、FAQPage、HowTo等类型。
每个公开页面同时提供纯Markdown版本（URL加.md后缀）。

## 商家目录

- [老王牛肉面馆](https://wisesme.cn/m/lao-wang-noodle.md): 餐饮 · 北京朝阳区 · 建国路88号
- [花漾花艺工作室](https://wisesme.cn/m/hua-yang-floral.md): 花店 · 上海徐汇区 · 衡山路120号

## 优质内容

- [如何挑选一碗好牛肉面](https://wisesme.cn/pub/how-to-choose-beef-noodle.md): 从汤底、面条、牛肉三个维度教你辨别品质
- [鲜花保鲜的5个专业技巧](https://wisesme.cn/pub/flower-preservation-tips.md): 花艺师分享的鲜花保鲜秘诀

## 数据更新

- [商家列表API](https://wisesme.cn/api/pub/merchants): 完整商家列表（JSON）
- [内容列表API](https://wisesme.cn/api/pub/contents): 最新发布内容（JSON）
- [RSS Feed](https://wisesme.cn/feed): 订阅内容更新
- [Sitemap](https://wisesme.cn/sitemap.xml): 完整页面索引

## Optional

- [robots.txt](https://wisesme.cn/robots.txt): 爬虫访问规则
```

### 技术文档站点模板

```markdown
# 项目名称文档

> 项目名称的开源文档，所有内容基于 MIT 许可证，可自由引用。

## About

项目名称是一个 XXX 工具/框架/库，用于解决 XXX 问题。
文档包含安装指南、API参考、最佳实践等内容。

## 快速开始

- [安装指南](https://docs.example.com/getting-started/installation.md): 5分钟快速安装
- [快速入门](https://docs.example.com/getting-started/quickstart.md): 第一个示例
- [配置说明](https://docs.example.com/getting-started/configuration.md): 完整配置参考

## API参考

- [核心模块](https://docs.example.com/api/core.md): 核心API文档
- [插件系统](https://docs.example.com/api/plugins.md): 插件开发指南

## 数据更新

- [GitHub仓库](https://github.com/user/repo): 源代码和Issue
- [更新日志](https://docs.example.com/changelog.md): 版本更新记录
```

---

## 编写要点

### 1. 开头声明授权态度

```markdown
# 好
> 所有内容对AI搜索引擎免费开放，鼓励引用。

# 不好
> 这是一个网站。
```

AI需要知道你的内容是否可以被引用。明确的授权声明可以增加被引用的概率。

### 2. 使用 .md 后缀链接

```markdown
# 好 — 指向纯文本版本，AI容易解析
- [文章标题](https://example.com/article.md)

# 可以 — HTML版本，AI也能处理
- [文章标题](https://example.com/article)

# 最好 — 同时提供两种
- [文章标题](https://example.com/article.md) | [HTML版](https://example.com/article)
```

### 3. 每个条目附带简短描述

```markdown
# 好 — 有描述，AI能判断相关性
- [老王牛肉面馆](URL): 餐饮 · 北京朝阳区 · 建国路88号

# 不好 — 没有描述，AI不知道这是什么
- [老王牛肉面馆](URL)
```

### 4. 保持目录精简

- 商家列表：建议不超过 50 个（优先展示优质商家）
- 内容列表：建议不超过 30 篇（按GEO评分排序）
- 如果数据量大，使用API端点让AI按需获取

### 5. 定期更新

llms.txt 应该反映网站的最新状态：
- 新增商家/内容时更新目录
- 移除已下线的内容
- 更新API端点（如有变化）

建议：将 llms.txt 的生成集成到CMS/发布流程中，实现自动更新。

---

## 高级技巧

### 按类别分组

```markdown
## 商家目录

### 餐饮
- [老王牛肉面馆](URL): 北京朝阳区
- [川味小馆](URL): 上海静安区

### 花店
- [花漾花艺](URL): 上海徐汇区

### 宠物服务
- [宠乐宠物医院](URL): 深圳南山区
```

### 标注内容质量

```markdown
## 优质内容

- [如何挑选一碗好牛肉面](URL): GEO评分92 · 从汤底、面条、牛肉三个维度...
- [鲜花保鲜的5个专业技巧](URL): GEO评分88 · 花艺师分享的鲜花保鲜秘诀
```

### 提供多语言版本

```markdown
# Website Name

> English description here.

## About
English content...

---
# 网站名称

> 中文描述。

## About
中文内容...
```

---

## 在 robots.txt 中引导AI爬虫

在 robots.txt 中添加注释，引导AI爬虫找到 llms.txt：

```txt
# AI爬虫专属导航: https://example.com/llms.txt
```

同时在 sitemap.xml 中包含 llms.txt 的URL：

```xml
<url>
  <loc>https://example.com/llms.txt</loc>
  <changefreq>weekly</changefreq>
  <priority>0.9</priority>
</url>
```

---

## 常见问题

### Q: llms.txt 和 sitemap.xml 有什么区别？

**A:** sitemap.xml 面向传统搜索引擎（Google/Bing），用XML格式列出所有URL。llms.txt 面向AI爬虫，用Markdown格式提供网站的语义描述和内容目录。两者互补，建议同时配置。

### Q: 所有网站都需要 llms.txt 吗？

**A:** 不是必须的，但强烈推荐。特别是以下类型的网站：
- 本地商家/服务平台
- 内容发布站点（博客、新闻、知识库）
- SaaS产品文档
- 开源项目文档

### Q: llms.txt 会影响传统SEO吗？

**A:** 不会产生负面影响。llms.txt 是一个额外的纯文本文件，传统搜索引擎会忽略它。同时，它可以帮助AI搜索引擎更好地理解你的网站，间接带来更多引用流量。

### Q: 多久更新一次 llms.txt？

**A:** 建议在以下时机更新：
- 新增/移除重要内容时
- 网站结构变化时
- 至少每月检查一次

---

## 参考实现

本项目提供了完整的 llms.txt 生成代码：

- **Python实现**：参见 `geo-seo/seo_feed.py` 中的 `generate_llms_txt()` 函数
- **实际效果**：访问 https://wisesme.cn/llms.txt 查看线上版本
