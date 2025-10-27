import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'baidu_baike.settings')
django.setup()

from encyclopedia.models import Category, Article

# 创建一些分类
print("创建初始分类...")
categories = [
    Category(name='科学技术'),
    Category(name='历史文化'),
    Category(name='自然地理'),
    Category(name='文学艺术'),
    Category(name='生活百科'),
]
Category.objects.bulk_create(categories)
print("分类创建完成！")

# 为每个分类创建一些示例词条
print("创建示例词条...")

# 科学技术类词条
tech_category = Category.objects.get(name='科学技术')
tech_articles = [
    Article(
        title='人工智能',
        content='人工智能（Artificial Intelligence，简称AI）是计算机科学的一个分支，它旨在创造能够模拟人类智能行为的系统。人工智能的研究领域包括机器学习、自然语言处理、计算机视觉、专家系统等。\n\n人工智能的发展可以分为弱人工智能和强人工智能两个阶段。目前我们主要处于弱人工智能阶段，即AI系统只能在特定领域内表现出色，如语音识别、图像分类等。而强人工智能则是指能够像人类一样拥有通用智能的系统。\n\n人工智能已经广泛应用于我们的日常生活中，如智能手机的语音助手、推荐系统、自动驾驶技术等。随着技术的不断进步，人工智能将在更多领域发挥重要作用。',
        category=tech_category
    ),
    Article(
        title='区块链技术',
        content='区块链是一种分布式账本技术，它通过密码学原理和共识机制，实现了去中心化的数据存储和验证。区块链的核心特点包括去中心化、不可篡改、透明公开等。\n\n区块链技术最初随着比特币的出现而被人们所熟知，但它的应用远不止于此。目前，区块链技术已经在金融、供应链、医疗健康、版权保护等多个领域得到了应用和探索。\n\n区块链的基本组成单位是区块，每个区块包含了一定时间内的交易信息，并且通过哈希值与前一个区块相连，形成一条链式结构，这也是区块链名称的由来。',
        category=tech_category
    )
]

# 历史文化类词条
history_category = Category.objects.get(name='历史文化')
history_articles = [
    Article(
        title='丝绸之路',
        content='丝绸之路是古代连接中国与西方世界的重要贸易通道，分为陆上丝绸之路和海上丝绸之路。丝绸之路的开辟，促进了东西方经济、文化、科技的交流与发展。\n\n陆上丝绸之路起源于西汉时期，由张骞出使西域而开辟。它以长安（今西安）为起点，经甘肃、新疆，到达中亚、西亚，最终连接地中海各国。\n\n海上丝绸之路则兴起于唐宋时期，以广州、泉州等港口为起点，经东南亚、印度洋，到达波斯湾、红海乃至东非沿岸。\n\n丝绸之路不仅是贸易之路，也是文化交流之路，它将中国的丝绸、瓷器、茶叶等商品以及造纸术、印刷术等技术传到西方，同时也将西方的香料、玻璃制品等以及佛教、伊斯兰教等文化传入中国。',
        category=history_category
    )
]

# 自然地理类词条
nature_category = Category.objects.get(name='自然地理')
nature_articles = [
    Article(
        title='珠穆朗玛峰',
        content='珠穆朗玛峰是喜马拉雅山脉的主峰，也是世界上海拔最高的山峰，海拔约8848.86米。它位于中国与尼泊尔边境线上，北部在中国西藏自治区境内，南部在尼泊尔境内。\n\n珠穆朗玛峰在藏语中意为"大地之母"，在尼泊尔语中意为"天空之神"。由于其极高的海拔和恶劣的自然环境，珠穆朗玛峰被称为"世界屋脊"，也是众多登山爱好者心中的圣地。\n\n珠穆朗玛峰地区的自然环境非常独特，拥有冰川、冰塔林等特殊的地貌景观，同时也是许多珍稀动植物的栖息地。由于全球气候变化，珠穆朗玛峰的冰川正在逐渐退缩，这也引起了人们对环境保护的关注。',
        category=nature_category
    )
]

# 文学艺术类词条
literature_category = Category.objects.get(name='文学艺术')
literature_articles = [
    Article(
        title='唐诗',
        content='唐诗是中国唐代（618年-907年）诗歌的总称，是中国古典诗歌发展的巅峰时期。唐诗题材广泛，风格多样，代表了中国古代诗歌的最高成就。\n\n唐诗的发展大致可分为初唐、盛唐、中唐、晚唐四个时期。初唐时期的代表诗人有王勃、杨炯、卢照邻、骆宾王等，被称为"初唐四杰"。盛唐时期是唐诗的黄金时代，涌现出李白、杜甫、王维、孟浩然等一大批杰出的诗人。中唐时期的代表诗人有白居易、元稹、刘禹锡等，晚唐时期则以李商隐、杜牧为代表。\n\n唐诗的形式多样，包括五言古诗、七言古诗、五言律诗、七言律诗、五言绝句、七言绝句等。唐诗的内容丰富多彩，涵盖了政治、经济、文化、军事、日常生活等各个方面，具有极高的艺术价值和历史价值。',
        category=literature_category
    )
]

# 生活百科类词条
life_category = Category.objects.get(name='生活百科')
life_articles = [
    Article(
        title='健康饮食',
        content='健康饮食是指能够提供人体所需的各种营养物质，并且有助于维持身体健康的饮食方式。健康饮食对于预防疾病、保持良好的身体状态具有重要意义。\n\n健康饮食的基本原则包括：食物多样化，以谷物为主；多吃蔬菜水果和薯类；常吃奶类、豆类或其制品；适量吃鱼、禽、蛋、瘦肉；减少烹调油用量，吃清淡少盐膳食；食不过量，天天运动，保持健康体重；三餐分配要合理，零食要适当；每天足量饮水，合理选择饮料；如饮酒应限量；吃新鲜卫生的食物。\n\n健康饮食需要根据个人的年龄、性别、身体状况、活动量等因素进行适当调整。同时，保持良好的饮食习惯，如定时定量、细嚼慢咽等，也是健康饮食的重要组成部分。',
        category=life_category
    )
]

# 批量创建所有词条
all_articles = tech_articles + history_articles + nature_articles + literature_articles + life_articles
Article.objects.bulk_create(all_articles)

print("示例词条创建完成！")
print(f"共创建了 {Category.objects.count()} 个分类和 {Article.objects.count()} 个词条。")
print("初始数据添加完成！")