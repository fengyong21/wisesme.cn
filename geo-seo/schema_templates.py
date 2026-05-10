"""
GEO Schema.org JSON-LD 结构化数据模板
======================================

从实际项目中提取的 Schema.org 结构化数据生成逻辑。
用于为网页添加机器可读的结构化数据，帮助AI搜索引擎理解和引用内容。

本模块包含以下结构化数据类型的生成模板：
- LocalBusiness — 本地商家信息（NAP：名称/地址/电话）
- Article — 文章/内容页面
- FAQPage — 常见问题（AI搜索富文本展示）
- HowTo — 操作指南/步骤（AI搜索步骤引用）
- Review + AggregateRating — 评价与评分
- Speakable — 可朗读/引用标记（GEO核心）
- BreadcrumbList — 面包屑导航
- WebSite + SearchAction — 网站搜索
- Organization — 组织信息

GEO优化核心思路：
    AI搜索引擎（ChatGPT、Claude、Perplexity等）依赖结构化数据来理解页面内容。
    JSON-LD 是目前最推荐的结构化数据格式，Google、Bing等均支持。
    关键：每个公开页面都应该有对应的 JSON-LD，且数据要完整、准确、实时更新。
"""

import re
import json
from typing import Optional


# ══════════════════════════════════════════════════════════════
# 示例数据
# ══════════════════════════════════════════════════════════════

# 商家示例数据
EXAMPLE_MERCHANT = {
    "shop_name": "老王牛肉面馆",
    "slug": "lao-wang-noodle",
    "industry": "餐饮",
    "city": "北京",
    "district": "朝阳区",
    "address": "建国路88号",
    "phone_number": "010-88886666",
    "business_hours": "Mo-Su 07:00-22:00",
    "avatar_url": "https://cdn.example.com/avatars/lao-wang.jpg",
    "extra_data": json.dumps({
        "description": "传承三代的老北京牛肉面馆，坚持手工拉面、牛骨熬汤",
        "specialties": "红烧牛肉面、清汤牛肉面、刀削面",
        "features": "30年老店、手工现做、每日新鲜牛骨熬汤8小时",
    }),
}

# 内容示例数据
EXAMPLE_CONTENT = {
    "title": "如何挑选一碗好牛肉面",
    "slug": "how-to-choose-beef-noodle",
    "content_type": "knowledge",
    "summary": "从汤底、面条、牛肉三个维度教你辨别一碗正宗牛肉面的品质",
    "meta_description": "牛肉面选购指南：汤底浓郁、面条筋道、牛肉软烂",
    "content": """## 如何挑选一碗好牛肉面

一碗好的牛肉面，需要从三个维度来评判。

## 步骤1：看汤底

好的牛肉面汤底应该是用牛骨熬制的，颜色清亮但味道浓郁。
如果汤底浑浊发白，可能是加了增白剂。

## 步骤2：品面条

手工拉面的面条表面有自然的粗糙感，口感筋道。
机器面的面条过于光滑均匀，口感偏硬。

## 步骤3：尝牛肉

好的牛肉应该是大块、软烂、入味。
如果牛肉又小又硬，说明炖的时间不够。

## 常见问题

Q: 牛肉面和拉面有什么区别？
A: 牛肉面是以牛肉和牛骨汤为主的面食，拉面是一种面条制作方式。兰州拉面就是牛肉面的一种。

Q: 如何判断汤底是否新鲜？
A: 新鲜的牛骨汤颜色清亮，表面有少量油脂，闻起来有自然的骨香而不是味精味。
""",
    "tags": ["牛肉面", "美食", "餐饮指南"],
    "published_at": "2025-12-01T10:00:00Z",
    "updated_at": "2025-12-15T14:30:00Z",
}

# 评价示例数据
EXAMPLE_REVIEWS = [
    {"username": "美食达人小王", "rating": 5, "content": "汤底非常浓郁，牛肉大块软烂，是北京最好吃的牛肉面！"},
    {"username": "面食爱好者", "rating": 4, "content": "面条筋道，汤头鲜美，就是排队有点久"},
    {"username": "朝阳区居民", "rating": 5, "content": "从小吃到大的味道，30年品质如一"},
]


# ══════════════════════════════════════════════════════════════
# 1. LocalBusiness — 本地商家信息
# ══════════════════════════════════════════════════════════════

def build_local_business(
    name: str,
    description: str = "",
    city: str = "",
    district: str = "",
    street_address: str = "",
    phone: str = "",
    business_hours: str = "",
    category: str = "",
    url: str = "",
    image: str = "",
    base_url: str = "",
    slug: str = "",
    credentials: Optional[list] = None,
) -> dict:
    """
    构建 LocalBusiness 结构化数据。

    LocalBusiness 是本地商家最核心的 Schema 类型。
    AI搜索引擎通过此数据获取商家的 NAP 信息（Name/Address/Phone）。
    GEO要点：NAP信息必须完整、准确、与页面显示一致。

    参数:
        name: 商家名称
        description: 商家描述
        city: 城市
        district: 区/县
        street_address: 街道地址
        phone: 电话
        business_hours: 营业时间（Schema.org格式：Mo-Fr 09:00-18:00）
        category: 行业分类
        url: 商家页面URL
        image: 商家图片URL
        base_url: 网站根URL（用于生成URL）
        slug: 商家slug（用于生成URL）
        credentials: 资质认证列表

    返回:
        Schema.org JSON-LD 字典
    """
    merchant_url = url or f"{base_url}/m/{slug}" if base_url and slug else ""

    result = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": name,
        "description": description,
        "address": {
            "@type": "PostalAddress",
            "addressLocality": city,
            "addressRegion": district,
            "streetAddress": street_address,
        },
        "telephone": phone,
        "openingHours": business_hours,
    }

    if category:
        result["category"] = category
    if merchant_url:
        result["url"] = merchant_url
    if image:
        result["image"] = image

    # 资质认证（GEO加分项：增加商家可信度）
    if credentials:
        result["hasCredential"] = [
            {
                "@type": "EducationalOccupationalCredential",
                "credentialCategory": "行业认证",
                "name": cred.get("title", ""),
                "credentialIdentifier": cred.get("number", ""),
            }
            for cred in credentials
        ]

    return result


# ══════════════════════════════════════════════════════════════
# 2. Article — 文章/内容页面
# ══════════════════════════════════════════════════════════════

def build_article(
    title: str,
    description: str = "",
    body: str = "",
    author_name: str = "",
    date_published: str = "",
    date_modified: str = "",
    keywords: Optional[list] = None,
    url: str = "",
) -> dict:
    """
    构建 Article 结构化数据。

    Article 用于标记文章类内容页面。
    AI搜索引擎通过此数据理解文章的主题、作者、发布时间等。
    GEO要点：datePublished 和 dateModified 要准确，影响时效性评分。

    参数:
        title: 文章标题
        description: 文章描述/摘要
        body: 文章正文
        author_name: 作者名称
        date_published: 发布时间（ISO 8601）
        date_modified: 修改时间（ISO 8601）
        keywords: 关键词列表
        url: 文章URL

    返回:
        Schema.org JSON-LD 字典
    """
    result = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "description": description,
        "articleBody": body,
        "datePublished": date_published,
        "dateModified": date_modified,
        "author": {
            "@type": "Organization",
            "name": author_name,
        },
        "publisher": {
            "@type": "Organization",
            "name": author_name,
        },
    }

    if keywords:
        result["keywords"] = ", ".join(keywords)
    if url:
        result["url"] = url

    return result


# ══════════════════════════════════════════════════════════════
# 3. FAQPage — 常见问题
# ══════════════════════════════════════════════════════════════

def build_faq_page(qa_pairs: list[dict]) -> Optional[dict]:
    """
    构建 FAQPage 结构化数据。

    FAQPage 是AI搜索富文本展示的关键类型。
    当用户在AI搜索引擎中提问时，FAQ中的问答对可能被直接引用。
    GEO要点：问题要自然（模拟用户真实提问），答案要简洁准确。

    参数:
        qa_pairs: 问答对列表，每项包含 "question" 和 "answer" 键

    返回:
        Schema.org JSON-LD 字典，如果没有问答对则返回 None
    """
    if not qa_pairs:
        return None

    main_entity = []
    for qa in qa_pairs[:10]:  # 最多10个问答对
        main_entity.append({
            "@type": "Question",
            "name": qa["question"],
            "acceptedAnswer": {
                "@type": "Answer",
                "text": qa["answer"],
            },
        })

    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": main_entity,
    }


def extract_faq_from_content(content: str) -> list[dict]:
    """
    从Markdown内容中自动提取问答对。

    支持两种格式：
    1. ## 问题标题 \\n 答案内容
    2. Q: 问题 \\n A: 答案

    参数:
        content: Markdown格式的文章内容

    返回:
        问答对列表 [{"question": "...", "answer": "..."}]
    """
    qa_pairs = []

    # 格式1: ## 问题标题 \n 答案内容（以"常见问题"等标题开头）
    sections = re.split(r'\n##\s*', content)
    for section in sections[1:]:
        lines = section.strip().split('\n')
        if lines:
            q = lines[0].strip().rstrip('?？')
            a = '\n'.join(lines[1:]).strip()[:500]
            if q and a and len(q) >= 4:
                qa_pairs.append({"question": q, "answer": a})

    # 格式2: Q: 问题 \n A: 答案
    if not qa_pairs:
        matches = re.findall(
            r'[Qq][：:]\s*(.+?)\s*\n[Aa][：:]\s*(.+?)(?=\n[Qq][：:]|\Z)',
            content, re.DOTALL
        )
        for q, a in matches[:10]:
            qa_pairs.append({
                "question": q.strip(),
                "answer": a.strip()[:500],
            })

    return qa_pairs


# ══════════════════════════════════════════════════════════════
# 4. HowTo — 操作指南/步骤
# ══════════════════════════════════════════════════════════════

def build_howto(
    name: str,
    description: str = "",
    steps: Optional[list[dict]] = None,
    content: str = "",
) -> Optional[dict]:
    """
    构建 HowTo 结构化数据。

    HowTo 是AI搜索对步骤型内容引用率极高的类型。
    当用户问"如何..."时，AI会优先引用 HowTo 结构化数据。
    GEO要点：步骤要清晰、可操作，每步不超过一句话。

    参数:
        name: 指南标题
        description: 指南描述
        steps: 手动提供的步骤列表 [{"name": "步骤名", "text": "步骤说明"}]
        content: 如果不提供steps，则从Markdown内容中自动提取

    返回:
        Schema.org JSON-LD 字典，如果没有步骤则返回 None
    """
    extracted_steps = []

    # 如果提供了手动步骤，直接使用
    if steps:
        extracted_steps = steps
    elif content:
        # 模式1: ## 步骤N 或 ## 第N步
        step_sections = re.split(
            r'\n##\s*(?:步骤|第.{1,3}步?|Step\s*\d*)\s*\d*\s*[：:]?\s*',
            content, flags=re.IGNORECASE
        )
        if len(step_sections) > 1:
            for i, section in enumerate(step_sections[1:], 1):
                lines = section.strip().split('\n')
                name = lines[0].strip().rstrip('：:')[:100] if lines else f"步骤{i}"
                text_part = '\n'.join(lines[1:]).strip()[:500] if len(lines) > 1 else ""
                if name:
                    extracted_steps.append({
                        "@type": "HowToStep",
                        "name": name,
                        "text": text_part or name,
                    })

        # 模式2: 数字编号 1. xxx 2. xxx
        if not extracted_steps:
            numbered = re.findall(
                r'(?:^|\n)\s*\d+[.、）)]\s*(.+?)(?=\n\s*\d+[.、）)]|\n\s*$)',
                content, re.DOTALL
            )
            for i, item in enumerate(numbered[:8], 1):
                item = item.strip()
                if len(item) >= 5:
                    extracted_steps.append({
                        "@type": "HowToStep",
                        "name": f"步骤{i}",
                        "text": item[:500],
                    })

    if not extracted_steps:
        return None

    return {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": name,
        "description": description,
        "step": extracted_steps[:10],  # 最多10步
    }


# ══════════════════════════════════════════════════════════════
# 5. Review + AggregateRating — 评价与评分
# ══════════════════════════════════════════════════════════════

def build_review_aggregate(
    business_name: str,
    avg_rating: float,
    review_count: int,
    reviews: list[dict],
) -> Optional[dict]:
    """
    构建 Review + AggregateRating 结构化数据。

    评价数据是AI推荐商家的关键因素。
    当用户问"附近有什么好餐厅"时，AI会优先推荐评分高的商家。
    GEO要点：评分要真实，评价内容要有信息量（不是"好评"两个字）。

    参数:
        business_name: 商家名称
        avg_rating: 平均评分（1.0-5.0）
        review_count: 评价总数
        reviews: 评价列表 [{"username": "...", "rating": 5, "content": "..."}]

    返回:
        Schema.org JSON-LD 字典，如果评分无效则返回 None
    """
    if not business_name or avg_rating <= 0:
        return None

    review_items = []
    for r in reviews[:5]:  # 最多5条评价
        review_items.append({
            "@type": "Review",
            "author": {
                "@type": "Person",
                "name": r.get("username", "匿名用户"),
            },
            "reviewRating": {
                "@type": "Rating",
                "ratingValue": str(r.get("rating", 5)),
                "bestRating": "5",
            },
            "reviewBody": r.get("content", "")[:300],
        })

    return {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": business_name,
        "review": review_items,
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": str(round(avg_rating, 1)),
            "reviewCount": str(review_count),
            "bestRating": "5",
        },
    }


# ══════════════════════════════════════════════════════════════
# 6. Speakable — 可朗读/引用标记（GEO核心）
# ══════════════════════════════════════════════════════════════

def build_speakable(
    title: str,
    url: str,
    summary: str = "",
    meta_description: str = "",
    content: str = "",
) -> Optional[dict]:
    """
    构建 Speakable 结构化数据。

    Speakable 是GEO优化的核心标记之一。
    它告诉AI搜索引擎哪些段落适合直接引用或语音朗读。
    当用户通过语音助手提问时，AI会优先朗读 Speakable 标记的内容。

    GEO要点：
    - 优先标记摘要和结论性段落
    - 每个文本片段控制在300字以内
    - 内容要自包含（脱离上下文也能理解）

    参数:
        title: 页面标题
        url: 页面URL
        summary: 文章摘要
        meta_description: Meta描述
        content: 文章正文（用于提取第一段）

    返回:
        Schema.org JSON-LD 字典，如果没有可引用内容则返回 None
    """
    speakable_texts = []

    # 1. 摘要（最优先引用）
    if summary and len(summary) >= 20:
        speakable_texts.append(summary[:300])

    # 2. Meta描述
    if meta_description and len(meta_description) >= 20:
        speakable_texts.append(meta_description[:300])

    # 3. 正文第一段（到第一个空行或前200字）
    if content:
        first_para = content.split('\n\n')[0].strip()
        if len(first_para) >= 30:
            speakable_texts.append(first_para[:300])

    if not speakable_texts:
        return None

    # 去重
    seen = set()
    unique = []
    for t in speakable_texts:
        if t not in seen:
            seen.add(t)
            unique.append(t)

    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "url": url,
        "speakable": {
            "@type": "SpeakableSpecification",
            "cssSelector": ["h1", "p", "summary"],
            "xPath": ["/html/head/title", "/html/body/h1"],
        },
        "name": title,
    }


# ══════════════════════════════════════════════════════════════
# 7. BreadcrumbList — 面包屑导航
# ══════════════════════════════════════════════════════════════

def build_breadcrumb(items: list[dict]) -> dict:
    """
    构建面包屑导航结构化数据。

    面包屑帮助AI搜索引擎理解页面在网站中的层级关系。
    GEO要点：层级不要超过4层，每层名称要简洁明了。

    参数:
        items: 面包屑项列表 [{"name": "首页", "url": "https://..."}, ...]

    返回:
        Schema.org JSON-LD 字典
    """
    list_items = []
    for i, item in enumerate(items, 1):
        list_item = {
            "@type": "ListItem",
            "position": i,
            "name": item["name"],
        }
        if "url" in item:
            list_item["item"] = item["url"]
        list_items.append(list_item)

    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": list_items,
    }


# ══════════════════════════════════════════════════════════════
# 8. WebSite + SearchAction — 网站搜索
# ══════════════════════════════════════════════════════════════

def build_website_search(
    site_name: str,
    base_url: str,
    search_url: str = "",
    description: str = "",
) -> dict:
    """
    构建 WebSite + SearchAction 结构化数据。

    让AI搜索引擎知道你的网站有搜索功能。
    当用户在Google/Bing搜索时，可能会显示站内搜索框。

    参数:
        site_name: 网站名称
        base_url: 网站根URL
        search_url: 搜索URL模板（包含 {search_term_string}）
        description: 网站描述

    返回:
        Schema.org JSON-LD 字典
    """
    target = search_url or f"{base_url}/explore?q={{search_term_string}}"

    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": site_name,
        "url": base_url + "/",
        "description": description,
        "potentialAction": {
            "@type": "SearchAction",
            "target": target,
            "query-input": "required name=search_term_string",
        },
    }


# ══════════════════════════════════════════════════════════════
# 9. 组合生成 — 为一个内容页面生成所有需要的结构化数据
# ══════════════════════════════════════════════════════════════

def build_all_schema_for_content(
    content: dict,
    merchant: dict,
    base_url: str = "",
) -> list[dict]:
    """
    为一个内容页面生成完整的 JSON-LD 结构化数据集合。

    这是实际项目中最常用的函数，一次调用生成页面所需的所有结构化数据。
    生成的数据可以直接嵌入 <script type="application/ld+json"> 标签中。

    GEO要点：一个页面可以有多个 JSON-LD 块，每种类型一个。
    AI爬虫会读取所有 JSON-LD 块并合并理解。

    参数:
        content: 内容数据字典
        merchant: 商家数据字典
        base_url: 网站根URL

    返回:
        JSON-LD 字典列表（每个字典对应一个 <script> 标签）
    """
    schemas = []
    slug = content.get("slug", "")
    content_url = f"{base_url}/pub/{slug}" if base_url and slug else ""

    # 1. Article — 文章主体
    article = build_article(
        title=content["title"],
        description=content.get("meta_description") or (content.get("summary", "")[:200]),
        body=content.get("content", ""),
        author_name=merchant.get("shop_name", ""),
        date_published=content.get("published_at", ""),
        date_modified=content.get("updated_at", ""),
        keywords=content.get("tags"),
        url=content_url,
    )
    schemas.append(article)

    # 2. LocalBusiness — 商家NAP信息（确保AI获取完整联系信息）
    extra = {}
    try:
        extra = json.loads(merchant.get("extra_data") or "{}")
    except (json.JSONDecodeError, TypeError):
        pass

    local_business = build_local_business(
        name=merchant["shop_name"],
        description=extra.get("description") or content.get("summary", ""),
        city=merchant.get("city", ""),
        district=merchant.get("district", ""),
        street_address=merchant.get("address", ""),
        phone=merchant.get("phone_number", ""),
        business_hours=merchant.get("business_hours", ""),
        category=merchant.get("industry", ""),
        base_url=base_url,
        slug=merchant.get("slug", ""),
        image=merchant.get("avatar_url", ""),
    )
    schemas.append(local_business)

    # 3. Speakable — 可引用标记（GEO核心）
    speakable = build_speakable(
        title=content["title"],
        url=content_url,
        summary=content.get("summary", ""),
        meta_description=content.get("meta_description", ""),
        content=content.get("content", ""),
    )
    if speakable:
        schemas.append(speakable)

    # 4. FAQPage — 如果内容包含问答
    if content.get("content_type") == "faq" and content.get("content"):
        qa_pairs = extract_faq_from_content(content["content"])
        if qa_pairs:
            faq = build_faq_page(qa_pairs)
            if faq:
                schemas.append(faq)

    # 5. HowTo — 如果内容包含步骤
    if content.get("content_type") in ("guide", "store_intro", "product"):
        howto = build_howto(
            name=content["title"],
            description=content.get("meta_description") or (content.get("summary", "")[:200]),
            content=content.get("content", ""),
        )
        if howto:
            schemas.append(howto)

    # 6. BreadcrumbList — 面包屑导航
    breadcrumb = build_breadcrumb([
        {"name": "首页", "url": base_url},
        {"name": "探索", "url": f"{base_url}/explore"},
        {"name": content["title"], "url": content_url},
    ])
    schemas.append(breadcrumb)

    return schemas


def build_all_schema_for_merchant(
    merchant: dict,
    base_url: str = "",
    avg_rating: float = 0,
    review_count: int = 0,
    reviews: Optional[list] = None,
    credentials: Optional[list] = None,
) -> list[dict]:
    """
    为一个商家页面生成完整的 JSON-LD 结构化数据集合。

    参数:
        merchant: 商家数据字典
        base_url: 网站根URL
        avg_rating: 平均评分
        review_count: 评价总数
        reviews: 评价列表
        credentials: 资质认证列表

    返回:
        JSON-LD 字典列表
    """
    schemas = []
    slug = merchant.get("slug", "")
    merchant_url = f"{base_url}/m/{slug}" if base_url and slug else ""

    # 1. LocalBusiness
    extra = {}
    try:
        extra = json.loads(merchant.get("extra_data") or "{}")
    except (json.JSONDecodeError, TypeError):
        pass

    local_business = build_local_business(
        name=merchant["shop_name"],
        description=extra.get("description", ""),
        city=merchant.get("city", ""),
        district=merchant.get("district", ""),
        street_address=merchant.get("address", ""),
        phone=merchant.get("phone_number", ""),
        business_hours=merchant.get("business_hours", ""),
        category=merchant.get("industry", ""),
        url=merchant_url,
        image=merchant.get("avatar_url", ""),
        base_url=base_url,
        slug=slug,
        credentials=credentials,
    )
    schemas.append(local_business)

    # 2. Review + AggregateRating
    if avg_rating > 0 and reviews:
        review_schema = build_review_aggregate(
            business_name=merchant["shop_name"],
            avg_rating=avg_rating,
            review_count=review_count,
            reviews=reviews,
        )
        if review_schema:
            schemas.append(review_schema)

    # 3. BreadcrumbList
    breadcrumb = build_breadcrumb([
        {"name": "首页", "url": base_url},
        {"name": merchant["shop_name"], "url": merchant_url},
    ])
    schemas.append(breadcrumb)

    return schemas


# ══════════════════════════════════════════════════════════════
# 工具函数：将 JSON-LD 列表转为 HTML <script> 标签
# ══════════════════════════════════════════════════════════════

def schemas_to_html(schemas: list[dict]) -> str:
    """
    将 JSON-LD 字典列表转为可嵌入HTML的 <script> 标签字符串。

    用法:
        schemas = build_all_schema_for_content(content, merchant, base_url)
        html_tags = schemas_to_html(schemas)
        # 直接插入到 <head> 中

    参数:
        schemas: JSON-LD 字典列表

    返回:
        HTML <script> 标签字符串
    """
    tags = []
    for schema in schemas:
        json_str = json.dumps(schema, ensure_ascii=False, indent=2)
        tags.append(f'<script type="application/ld+json">\n{json_str}\n</script>')
    return "\n".join(tags)


# ══════════════════════════════════════════════════════════════
# 演示
# ══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    BASE_URL = "https://wisesme.cn"

    print("=" * 60)
    print("1. 内容页面的完整结构化数据")
    print("=" * 60)
    content_schemas = build_all_schema_for_content(
        EXAMPLE_CONTENT, EXAMPLE_MERCHANT, BASE_URL
    )
    for i, schema in enumerate(content_schemas, 1):
        print(f"\n--- Schema #{i} ({schema.get('@type')}) ---")
        print(json.dumps(schema, ensure_ascii=False, indent=2))

    print("\n" + "=" * 60)
    print("2. 商家页面的完整结构化数据")
    print("=" * 60)
    merchant_schemas = build_all_schema_for_merchant(
        EXAMPLE_MERCHANT, BASE_URL,
        avg_rating=4.7, review_count=128, reviews=EXAMPLE_REVIEWS,
    )
    for i, schema in enumerate(merchant_schemas, 1):
        print(f"\n--- Schema #{i} ({schema.get('@type')}) ---")
        print(json.dumps(schema, ensure_ascii=False, indent=2))

    print("\n" + "=" * 60)
    print("3. HTML <script> 标签输出")
    print("=" * 60)
    print(schemas_to_html(content_schemas))
