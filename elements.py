ELEMENTS = {
    "fire": {
        "name": "火",
        "english_name": "Fire",
        "emoji": "🔥",
        "color": "#FF4500",
        "description": "你就像一团燃烧的火焰，充满热情与活力！",
        "traits": ["热情奔放", "勇敢果断", "充满领袖气质", "行动力强", "勇于挑战"],
        "detail": "火元素人格的你，天生就是领导者。你充满激情和动力，总能感染身边的人。你做事果断，不畏困难，敢于直面挑战。在团队中，你往往是那个推动事情向前发展的人。不过，有时候也需要适当放慢脚步，多听听他人的意见哦！",
        "weakness": "有时过于冲动，缺乏耐心，容易急躁",
        "career": "适合从事管理、销售、创业、演艺等需要热情与领导力的职业",
        "famous": "乔布斯、特朗普、孙悟空"
    },
    "water": {
        "name": "水",
        "english_name": "Water",
        "emoji": "💧",
        "color": "#1E90FF",
        "description": "你像水一样温柔深邃，包容万物！",
        "traits": ["善解人意", "适应力强", "直觉敏锐", "温和包容", "深思熟虑"],
        "detail": "水元素人格的你，拥有极强的同理心和适应能力。你善于倾听，能理解他人的感受，是朋友眼中最好的倾诉对象。你处世灵活，懂得变通，能在不同环境中游刃有余。你的直觉往往很准，这是你最大的天赋之一。",
        "weakness": "有时过于敏感，容易受外界影响，缺乏决断力",
        "career": "适合从事心理咨询、教育、艺术、护理等需要同理心的工作",
        "famous": "特蕾莎修女、宫崎骏、林志玲"
    },
    "wind": {
        "name": "风",
        "english_name": "Wind",
        "emoji": "🌪️",
        "color": "#32CD32",
        "description": "你如风一般自由灵动，充满创造力！",
        "traits": ["思维敏捷", "富有创造力", "热爱自由", "善于沟通", "好奇心强"],
        "detail": '风元素人格的你，是一个天生的思想者和创造者。你的思维活跃，总是能产生新奇有趣的点子。你热爱自由，不喜欢被束缚，追求精神世界的丰富。你的沟通能力很强，总能清晰地表达自己的想法，是大家眼中的"智多星"。',
        "weakness": "有时缺乏耐心和坚持，容易三分钟热度",
        "career": "适合从事写作、设计、编程、咨询、媒体等需要创造力的职业",
        "famous": "达芬奇、爱因斯坦、周星驰"
    },
    "earth": {
        "name": "土",
        "english_name": "Earth",
        "emoji": "🌍",
        "color": "#8B4513",
        "description": "你像大地一样沉稳可靠，值得信赖！",
        "traits": ["稳重可靠", "脚踏实地", "责任心强", "耐心持久", "务实理性"],
        "detail": "土元素人格的你，是所有人中最可靠的存在。你脚踏实地，做事认真负责，从不敷衍了事。你有极强的耐心和毅力，能坚持不懈地完成目标。你务实理性，总是能给身边的人提供最实在的建议和帮助。",
        "weakness": "有时过于保守，抗拒变化，缺乏灵活性",
        "career": "适合从事金融、工程、医疗、行政管理等需要稳定与责任感的职业",
        "famous": "巴菲特、袁隆平、成龙"
    }
}

QUESTIONS = [
    {
        "question": "在朋友眼中，你是一个怎样的人？",
        "options": [
            {"text": "热情奔放、充满活力", "score": {"fire": 3, "water": 0, "wind": 1, "earth": 0}},
            {"text": "温和安静、善解人意", "score": {"fire": 0, "water": 3, "wind": 1, "earth": 1}},
            {"text": "机智幽默、创意无限", "score": {"fire": 1, "water": 0, "wind": 3, "earth": 0}},
            {"text": "稳重可靠、脚踏实地", "score": {"fire": 0, "water": 1, "wind": 0, "earth": 3}}
        ]
    },
    {
        "question": "当你面对困难时，你会怎么做？",
        "options": [
            {"text": "直面挑战，勇往直前", "score": {"fire": 3, "water": 0, "wind": 1, "earth": 0}},
            {"text": "顺其自然，灵活应对", "score": {"fire": 0, "water": 3, "wind": 1, "earth": 0}},
            {"text": "分析问题，寻找新方法", "score": {"fire": 0, "water": 0, "wind": 3, "earth": 1}},
            {"text": "制定计划，稳步推进", "score": {"fire": 0, "water": 0, "wind": 1, "earth": 3}}
        ]
    },
    {
        "question": "你最喜欢的休闲方式是什么？",
        "options": [
            {"text": "参与热闹的聚会或运动", "score": {"fire": 3, "water": 0, "wind": 1, "earth": 0}},
            {"text": "静坐冥想或听音乐", "score": {"fire": 0, "water": 3, "wind": 1, "earth": 0}},
            {"text": "阅读写作或探索新事物", "score": {"fire": 0, "water": 0, "wind": 3, "earth": 1}},
            {"text": "园艺手工或户外徒步", "score": {"fire": 0, "water": 1, "wind": 0, "earth": 3}}
        ]
    },
    {
        "question": "你更倾向于哪种工作方式？",
        "options": [
            {"text": "领导团队，推动项目前进", "score": {"fire": 3, "water": 0, "wind": 1, "earth": 0}},
            {"text": "协作配合，营造和谐氛围", "score": {"fire": 0, "water": 3, "wind": 1, "earth": 0}},
            {"text": "头脑风暴，提出创新点子", "score": {"fire": 1, "water": 0, "wind": 3, "earth": 0}},
            {"text": "按部就班，确保质量稳定", "score": {"fire": 0, "water": 0, "wind": 0, "earth": 3}}
        ]
    },
    {
        "question": "你怎样看待生活中的变化？",
        "options": [
            {"text": "变化是机遇，我喜欢引领变化", "score": {"fire": 3, "water": 0, "wind": 1, "earth": 0}},
            {"text": "我能灵活适应，随遇而安", "score": {"fire": 0, "water": 3, "wind": 1, "earth": 0}},
            {"text": "变化激发我的创造力和灵感", "score": {"fire": 0, "water": 0, "wind": 3, "earth": 1}},
            {"text": "我偏好稳定，喜欢按计划行事", "score": {"fire": 0, "water": 0, "wind": 0, "earth": 3}}
        ]
    },
    {
        "question": "你的决策风格通常是？",
        "options": [
            {"text": "凭直觉和激情快速决定", "score": {"fire": 3, "water": 1, "wind": 0, "earth": 0}},
            {"text": "综合考虑各方感受再做决定", "score": {"fire": 0, "water": 3, "wind": 1, "earth": 0}},
            {"text": "分析所有可能性后理性决策", "score": {"fire": 0, "water": 0, "wind": 3, "earth": 1}},
            {"text": "参考过往经验，谨慎决定", "score": {"fire": 0, "water": 0, "wind": 1, "earth": 3}}
        ]
    },
    {
        "question": "你认为自己最大的优点是？",
        "options": [
            {"text": "勇气和行动力", "score": {"fire": 3, "water": 0, "wind": 1, "earth": 0}},
            {"text": "包容和同理心", "score": {"fire": 0, "water": 3, "wind": 0, "earth": 1}},
            {"text": "智慧和创造力", "score": {"fire": 0, "water": 0, "wind": 3, "earth": 1}},
            {"text": "耐心和责任心", "score": {"fire": 0, "water": 1, "wind": 0, "earth": 3}}
        ]
    },
    {
        "question": "如果用一个自然现象形容自己，你希望是？",
        "options": [
            {"text": "一团燃烧的火焰，照亮他人", "score": {"fire": 3, "water": 0, "wind": 1, "earth": 0}},
            {"text": "一汪清泉，滋润万物", "score": {"fire": 0, "water": 3, "wind": 0, "earth": 1}},
            {"text": "一阵清风，自由自在", "score": {"fire": 0, "water": 1, "wind": 3, "earth": 0}},
            {"text": "一座大山，坚定不移", "score": {"fire": 0, "water": 0, "wind": 0, "earth": 3}}
        ]
    }
]


def calculate_result(scores):
    max_element = max(scores, key=scores.get)
    sorted_elements = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return max_element, sorted_elements