# -*- coding: utf-8 -*-
"""Build short learner Chinese glosses for the scene word list."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from zh_fixes import FIXES

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data.json"
DICT = ROOT / "oxford5000_zh.csv"
OUT = ROOT / "zh.json"

POS = {
    "art", "pron", "det", "prep", "conj", "adv", "adj", "n", "v", "vt", "vi",
    "aux", "modalv", "int", "abbr", "num", "auxv",
}
SCENE_POS = {
    "代词冠词": ["art", "pron", "det"],
    "介词": ["prep", "adv"],
    "连词连接": ["conj", "adv"],
    "数量词": ["num", "n", "det", "pron", "adj"],
    "情态助动": ["aux", "modalv", "v", "vt"],
    "礼貌回应": ["int", "v", "vt"],
    "疑问副词": ["adv", "pron", "conj"],
    "吃": ["n", "v", "vt", "adj"],
    "喝": ["n", "v", "adj"],
    "购物金钱": ["n", "v", "vt"],
    "情绪性格": ["adj", "n"],
    "心情情绪": ["adj", "n"],
    "性格态度": ["adj", "n"],
    "身体部位": ["n"],
    "生病受伤": ["n", "adj", "v"],
    "健康就医": ["n", "v", "adj"],
    "运动比赛": ["n", "v"],
    "影视音乐": ["n", "v"],
    "艺术爱好": ["n", "v"],
    "动物": ["n"],
    "自然地理": ["n"],
    "物质环境": ["n"],
    "状态条件": ["adj"],
    "好坏评价": ["adj"],
    "负面评价": ["adj"],
    "能力性格": ["adj"],
    "能力才干": ["adj"],
    "难易对错": ["adj", "adv"],
    "时间新旧": ["adj", "n", "adv"],
    "频率持续": ["adj", "adv"],
    "重要普通": ["adj", "adv"],
    "外观颜色": ["adj", "n"],
    "大小数量": ["adj", "n", "adv"],
    "可能确定": ["adj", "adv"],
    "位置方向": ["adj", "adv", "n"],
    "程度副词": ["adv"],
    "方式副词": ["adv"],
    "安全冲突": ["n", "v", "vt"],
    "自然动物": ["n"],
    "科技网络": ["n"],
    "经济与交易": ["n"],
    "信息与文本": ["n"],
    "因果与结果": ["n"],
    "移动前往": ["vi", "vt", "v"],
    "拿放给予": ["vt", "v", "vi"],
    "开始停止": ["vt", "vi", "v"],
    "变化增减": ["vt", "vi", "v"],
    "制作创造": ["vt", "v", "vi"],
    "感知注意": ["vt", "vi", "v"],
    "表达主张": ["vt", "vi", "v"],
    "查找判断": ["vt", "v", "vi"],
    "情绪影响": ["vt", "vi", "v"],
    "对抗强制": ["vt", "vi", "v"],
    "组织协作": ["vt", "vi", "v"],
    "身体手脚": ["vt", "vi", "v"],
    "出现隐藏": ["vi", "vt", "v"],
    "包含连接": ["vt", "vi", "v"],
    "尝试完成": ["vt", "vi", "v"],
    "存在发生": ["vi", "vt", "v"],
}

SPELLING = {
    "flavour": "flavor",
    "harbour": "harbor",
    "catalogue": "catalog",
    "colourful": "colorful",
    "favourable": "favorable",
    "sceptical": "skeptical",
    "neighbouring": "neighboring",
    "litre": "liter",
    "tonne": "ton",
    "enrol": "enroll",
    "fulfil": "fulfill",
    "fibre": "fiber",
    "aluminium": "aluminum",
    "counselling": "counseling",
    "rumour": "rumor",
    "endeavour": "endeavor",
}

# Learner sense first. Dictionary first senses are often the wrong part of speech.
MANUAL = {
    "a": "一个",
    "an": "一个",
    "the": "这个；那个",
    "be": "是",
    "can": "能；可以",
    "cannot": "不能",
    "could": "能；可以",
    "do": "做",
    "have": "有",
    "have to": "必须",
    "may": "可以；可能",
    "might": "可能",
    "must": "必须",
    "need": "需要",
    "ought": "应该",
    "shall": "将",
    "should": "应该",
    "will": "将；会",
    "would": "会；愿意",
    "dare": "敢",
    "used to": "过去常常",
    "bye": "再见",
    "goodbye": "再见",
    "hello": "你好",
    "hi": "嗨",
    "hey": "嘿",
    "please": "请",
    "thank": "感谢",
    "thanks": "谢谢",
    "sorry": "对不起",
    "welcome": "欢迎",
    "yes": "是",
    "yeah": "是",
    "no": "不；没有",
    "ok": "好的",
    "all right": "好的；没关系",
    "ah": "啊",
    "oh": "哦",
    "wow": "哇",
    "excuse": "原谅",
    "i": "我",
    "me": "我",
    "my": "我的",
    "mine": "我的",
    "myself": "我自己",
    "you": "你",
    "your": "你的",
    "yours": "你的",
    "yourself": "你自己",
    "he": "他",
    "him": "他",
    "his": "他的",
    "himself": "他自己",
    "she": "她",
    "her": "她；她的",
    "hers": "她的",
    "herself": "她自己",
    "it": "它",
    "its": "它的",
    "itself": "它自己",
    "we": "我们",
    "us": "我们",
    "our": "我们的",
    "ours": "我们的",
    "ourselves": "我们自己",
    "they": "他们",
    "them": "他们",
    "their": "他们的",
    "theirs": "他们的",
    "themselves": "他们自己",
    "this": "这",
    "that": "那",
    "who": "谁",
    "whom": "谁",
    "whose": "谁的",
    "which": "哪个",
    "what": "什么",
    "whatever": "无论什么",
    "whoever": "无论谁",
    "whenever": "无论何时",
    "wherever": "无论哪里",
    "not": "不",
    "last1": "最后的",
    "second1": "第二",
    "lie": "躺；说谎",
    "lie2": "位于",
    "because of": "因为",
    "instead of": "而不是",
    "next to": "在旁边",
    "according to": "根据",
    "no one": "没有人",
    "pizza": "披萨",
    "vegan": "纯素食者",
    "make-up": "化妆品",
    "tattoo": "纹身",
    "accessory": "配饰",
    "vaccine": "疫苗",
    "diabetes": "糖尿病",
    "pandemic": "大流行病",
    "vaccinate": "给…接种疫苗",
    "infectious": "传染的",
    "pharmaceutical": "制药的",
    "vaccination": "疫苗接种",
    "immunity": "免疫力",
    "brake": "刹车",
    "navigate": "导航",
    "junction": "路口",
    "motorist": "开车的人",
    "refund": "退款",
    "cryptocurrency": "加密货币",
    "dividend": "股息",
    "e-commerce": "电子商务",
    "vendor": "卖家",
    "start-up": "初创公司",
    "film-maker": "电影制作人",
    "hug": "拥抱",
    "youngster": "年轻人",
    "teens": "青少年",
    "hospitality": "款待",
    "lad": "小伙子",
    "sunny": "晴朗的",
    "seasonal": "季节性的",
    "wildfire": "野火",
    "chill": "放松；变冷",
    "hike": "徒步",
    "comedian": "喜剧演员",
    "sporting": "体育的",
    "line-up": "阵容",
    "ecosystem": "生态系统",
    "parish": "教区",
    "villager": "村民",
    "billionaire": "亿万富翁",
    "follower": "追随者",
    "villain": "反派",
    "councillor": "议员",
    "counsellor": "顾问",
    "migrant": "移民",
    "fixture": "固定装置",
    "hammer": "锤子",
    "spray": "喷雾",
    "hub": "枢纽",
    "footprint": "脚印；足迹",
    "cancellation": "取消",
    "comeback": "复出",
    "cooperation": "合作",
    "caption": "字幕；说明",
    "preview": "预览",
    "accordance": "一致",
    "set-up": "安排",
    "resilience": "韧性",
    "timeline": "时间线",
    "bout": "一阵；回合",
    "milestone": "里程碑",
    "abundance": "丰富",
    "equity": "公平；股权",
    "sequel": "续集",
    "constituency": "选区",
    "levy": "征税",
    "mindset": "心态",
    "whilst": "当…时",
    "albeit": "尽管",
    "scrap": "废弃",
    "bolster": "加强",
    "mitigate": "减轻",
    "offset": "抵消",
    "surpass": "超过",
    "worsen": "恶化",
    "buzz": "嗡嗡响",
    "enquire": "询问",
    "prioritize": "优先处理",
    "tease": "取笑",
    "sack": "解雇",
    "safeguard": "保护",
    "subscribe": "订阅",
    "bang": "猛击",
    "hack": "砍；入侵",
    "festive": "喜庆的",
    "devastating": "毁灭性的",
    "all-time": "史上的",
    "follow-up": "后续",
    "short-term": "短期的",
    "long-time": "长期的",
    "serial": "连续的",
    "offshore": "离岸的",
    "arguably": "可以说",
    "parliamentary": "议会的",
    "trans": "跨性别的",
    "renewable": "可再生的",
    "non-profit": "非营利的",
    "viral": "病毒式传播的",
    "hybrid": "混合的",
    "inclusive": "包容的",
    "notification": "通知",
    "imprisonment": "监禁",
    "magistrate": "地方法官",
    "proceedings": "诉讼程序",
    "scam": "骗局",
    "settlement": "和解；定居点",
    "solicitor": "律师",
    "tribunal": "法庭",
    "ai": "人工智能",
    "podcast": "播客",
    "wi-fi": "无线网络",
    "algorithm": "算法",
    "streaming": "流媒体",
    "console": "控制台",
    "sensor": "传感器",
    "analytics": "数据分析",
    "connectivity": "连接",
    "drone": "无人机",
    "sustainability": "可持续性",
    "blaze": "大火",
    "trafficking": "非法贩运",
    "north": "北",
    "august": "八月",
    "creator": "创造者",
    "pole": "杆；极",
    "core": "核心",
    "god": "神",
    "conservative": "保守的",
    "app": "应用程序",
    "save": "节省；存钱",
    "patient": "有耐心的",
    "heat": "热",
    "passport": "护照",
    "goal": "目标",
    "resolution": "决议",
    "comprehensive": "全面的",
    "quiet": "安静的",
    "chemical": "化学的",
    "conservation": "保护",
    "uphold": "支持",
    "deploy": "部署",
    "agree": "同意",
    "born": "出生",
    "same": "相同的",
    "than": "比",
    "ad": "广告",
    "arms": "武器",
    "candy": "糖果",
    "drunk": "喝醉的",
    "flying": "飞行的",
    "shopping": "购物",
    "annoy": "使烦恼",
    "annoyed": "恼火的",
    "annoying": "烦人的",
    "bored": "无聊的",
    "confused": "困惑的",
    "excited": "兴奋的",
    "relaxed": "放松的",
    "scared": "害怕的",
    "shocked": "震惊的",
    "frozen": "结冰的",
    "tv": "电视",
    "topic": "主题",
    "listing": "列表",
    "midst": "中间",
    "media": "媒体",
    "pointed": "尖的",
    "expected": "预期的",
    "renowned": "著名的",
    "connected": "相连的",
    "related": "相关的",
    "relaxing": "令人放松的",
    "satisfied": "满意的",
    "spoken": "口头的",
    "used": "用过的",
    "data": "数据",
    "fighting": "战斗",
    "kilometer": "千米",
    "memorable": "值得记住的",
    "landscape": "风景",
    "west": "西",
    "pretty": "漂亮的",
    "trauma": "创伤",
    "teenager": "青少年",
    "tear": "撕开",
    "ago": "以前",
    "past": "过去",
    "bishop": "主教",
    "documentation": "文件资料",
    "presidency": "总统职位",
    "at": "在",
    "spiritual": "精神的",
    "compulsory": "强制的",
    "verbal": "口头的",
    "promote": "促进",
    "genocide": "种族灭绝",
    "bullet": "子弹",
    "apple": "苹果",
    "terms": "条款",
    "horn": "角",
    "illegal": "非法的",
    "match": "比赛",
    "communicate": "交流",
    "provoke": "激怒",
    "chip": "薯片",
    "cook": "做饭",
    "fry": "油炸",
    "fresh": "新鲜的",
    "full": "饱的",
    "feed": "喂",
    "nut": "坚果",
    "raw": "生的",
    "rice": "米饭",
    "sauce": "酱汁",
    "serve": "端上",
    "sweet": "甜的",
    "swallow": "吞下",
    "flavour": "味道",
    "cater": "承办饮食",
    "boil": "煮沸",
    "cooking": "烹饪",
    "chop": "切碎",
    "bar": "酒吧",
    "drink": "喝",
    "comfortable": "舒适的",
    "however": "然而",
    "accompany": "陪伴",
    "enter": "进入",
    "above": "在上面",
}
MANUAL.update(FIXES)

JUNK = ("字母", "ampere", "音阶", "等于hay", "元素", "轮空", "砹", "阿特")


def load_dict() -> dict[str, str]:
    lookup = {}
    with DICT.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.reader(f):
            if len(row) >= 2 and row[0].strip():
                lookup[row[0].strip().lower()] = row[1]
    return lookup


def clean_piece(gloss: str) -> str:
    gloss = re.sub(r"（[^）]*）", "", gloss)
    gloss = re.sub(r"\([^)]*\)", "", gloss)
    gloss = re.sub(
        r"^(?:n|v|vt|vi|adj|adv|prep|conj|pron|art|aux|int|abbr|num|modalv)\.\s*",
        "",
        gloss,
        flags=re.I,
    )
    return gloss.strip(" ；，|.")


def parse_senses(text: str) -> list[tuple[str, str]]:
    senses = []
    current = ""
    for line in text.splitlines():
        line = line.strip(" |")
        if not line:
            continue
        match = re.match(r"^([A-Za-z]+)\.\s*(.*)$", line)
        if match and match.group(1).lower() in POS:
            current = match.group(1).lower()
            body = match.group(2)
        else:
            body = line
        for part in re.split(r"[；;]", body):
            gloss = clean_piece(part)
            if gloss and not any(flag in gloss for flag in JUNK):
                senses.append((current, gloss))
    return senses


def shorten(glosses: list[str]) -> str:
    picked = []
    for gloss in glosses:
        gloss = re.split(r"[，,]", gloss)[0].strip()
        if not gloss or gloss in picked or len(gloss) > 12:
            continue
        picked.append(gloss)
        break
    if not picked and glosses:
        return re.split(r"[，,]", glosses[0])[0].strip()[:12]
    return picked[0] if picked else ""


def pos_from_english(english: str, scene: str) -> list[str]:
    text = (english or "").strip().lower()
    if text.startswith("to ") or text.startswith("used to "):
        return ["vt", "vi", "v", "n"]
    if text.endswith("ly") or text.startswith(("in a ", "in an ")):
        return ["adv", "adj", "n"]
    adj_starts = (
        "having ", "being ", "able ", "not ", "very ", "of ", "full ",
        "made ", "used ", "feeling ", "relating ", "connected ", "marked ",
        "characterized ", "recently ", "tasting ", "unable ",
    )
    if text.startswith(adj_starts):
        return ["adj", "adv", "n", "v"]
    return SCENE_POS.get(scene) or ["n", "vt", "vi", "v", "adj", "adv"]


def from_dict(text: str, scene: str, word: str, english: str) -> str:
    senses = parse_senses(text)
    if word.lower().endswith(("ed", "ing")):
        adj = [gloss for tag, gloss in senses if tag == "adj"]
        if adj:
            return shorten(adj)
    prefs = pos_from_english(english, scene)
    chosen = []
    for pos in prefs:
        for tag, gloss in senses:
            if tag == pos and gloss not in chosen:
                chosen.append(gloss)
        if chosen:
            break
    if not chosen:
        chosen = [gloss for _, gloss in senses]
    return shorten(chosen)


def lookup_text(word: str, table: dict[str, str]) -> str:
    key = word.lower()
    if key in table:
        return table[key]
    spelled = SPELLING.get(key)
    if spelled and spelled in table:
        return table[spelled]
    for alt in (key.replace("-", ""), key.replace("-", " "), key.replace(" ", "")):
        if alt in table:
            return table[alt]
    if key.endswith(("1", "2")) and key[:-1] in table:
        return table[key[:-1]]
    return ""


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    table = load_dict()
    zh = {}
    missing = []
    for scene, rows in data["scenes"].items():
        for row in rows:
            word = row[0]
            key = word.lower()
            if key in MANUAL:
                zh[word] = MANUAL[key]
                continue
            # Keep a gloss that was already reviewed. Re-parsing the
            # dictionary often picks the wrong part of speech.
            if len(row) > 4 and row[2]:
                zh[word] = row[2]
                continue
            raw = lookup_text(word, table)
            english = row[3] if len(row) > 4 else row[2]
            gloss = from_dict(raw, scene, word, english) if raw else ""
            if not gloss:
                missing.append((scene, word, row[2]))
                continue
            zh[word] = gloss
    if missing:
        print("MISSING", len(missing))
        for scene, word, meaning in missing:
            print(f"{scene}\t{word}\t{meaning}")
        raise SystemExit(1)
    OUT.write_text(json.dumps(zh, ensure_ascii=False, indent=0), encoding="utf-8")
    print("zh", len(zh))


if __name__ == "__main__":
    main()
