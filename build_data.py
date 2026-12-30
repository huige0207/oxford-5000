# -*- coding: utf-8 -*-
"""Rebuild scene data: split 抽象概念 and export phone-app JSON."""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from card_fixes import apply_card_fixes, load_rewrites
from extra_map import EXTRA
from further_split import SPLITS
from ipa_fixes import IPA_FIXES
from remaining_map import REMAINING
from split_map import (
    ACTION_MAP,
    ACTION_ORDER,
    DESCRIPTION_MAP,
    DESCRIPTION_ORDER,
    GRAMMAR_MAP,
    GRAMMAR_ORDER,
)

SRC = Path(
    r"C:\Users\westwell\.grok\agent-host-daemon\projects\C-Users-westwell-workspace-dev-workspace-wellocean-dengbao\agent-tools\oxford5000_scenes_enriched_compact.json"
)
OUT = Path(r"C:\Users\westwell\workspace\github\oxford-5000\data.json")
ZH_PATH = Path(__file__).resolve().parent / "zh.json"
POS_SRC = Path(
    r"C:\Users\westwell\.grok\agent-host-daemon\projects\C-Users-westwell-workspace-dev-workspace-wellocean-dengbao\agent-tools\oxford5000_scenes.json"
)
POS_LABELS = {
    "n": "名词",
    "noun": "名词",
    "v": "动词",
    "adj": "形容词",
    "adv": "副词",
    "prep": "介词",
    "pron": "代词",
    "number": "数词",
    "det": "限定词",
    "conj": "连词",
    "exclam": "感叹词",
    "modal v": "情态动词",
    "indefinite article": "不定冠词",
    "definite article": "定冠词",
}
POS_OVERRIDES = {
    "may": "情态动词",
    "cannot": "情态动词",
}


def attach_pos(scenes: dict[str, list]) -> None:
    data = json.loads(POS_SRC.read_text(encoding="utf-8"))
    pos_map = {item["word"].lower(): item.get("pos", "") for item in data.get("items", [])}
    rewrites = load_rewrites()
    missing = []
    for rows in scenes.values():
        for row in rows:
            shown = re.sub(r"\d+$", "", row[0]).lower()
            raw = pos_map.get(row[0].lower()) or pos_map.get(shown) or ""
            rewrite = rewrites.get(row[0]) or rewrites.get(shown) or rewrites.get(row[0].lower())
            label = (rewrite[2] if rewrite else "") or POS_OVERRIDES.get(shown) or POS_LABELS.get(raw, "")
            if not label:
                missing.append(row[0])
                continue
            if len(row) >= 6:
                row[5] = label
            else:
                row.append(label)
    if missing:
        raise SystemExit("missing pos: " + ", ".join(missing[:30]))

# Fix clear misplacements after the original scene split.
RECLASS = {
    "pregnant": "身体看病",
    "bond": "经济与交易",
    "umbrella": "日常物品",
    "watch": "日常物品",
    "anxiety": "心理与感受",
    "depression": "心理与感受",
    "stress": "心理与感受",
    "suicide": "心理与感受",
    "counselling": "心理与感受",
    "book": "学习教育",
    "news": "信息与文本",
    "newspaper": "信息与文本",
    "magazine": "信息与文本",
    "change": "过程与变化",
    "quality": "价值与品质",
    "size": "大小数量",
    "bat": "娱乐休闲",
    "cabinet": "家与家务",
    "facility": "城市公共",
    "colony": "城市公共",
    "forum": "城市公共",
    "stall": "城市公共",
    "chamber": "城市公共",
    "dam": "城市公共",
    "homeland": "城市公共",
    "hub": "城市公共",
    "outlet": "城市公共",
    "pit": "城市公共",
    "refuge": "城市公共",
}

# Move concrete leftovers out of 抽象概念 into existing scenes.
MOVE = {
    "吃": "ice cream",
    "日常物品": "bell box bubble hook kit ladder label nail needle net package pin rope stamp telephone tent tire tool tube wire barrel bench cabinet fixture gear hammer pad patch spray tank trailer warehouse envelope bag? box bell bubble container",
    "穿衣外貌": "t-shirt mask",
    "身体看病": "cheek palm wrist lap pregnancy breathing obesity medication vaccination injection disability",
    "家与家务": "elevator stamp telephone",
    "出行交通": "driving tire auto motorist transportation navigation vessel fleet",
    "购物金钱": "auction bid payment spending consumer customer client goods commodity rental",
    "工作职业": "dentist therapist novelist historian economist psychologist film-maker columnist commentator spokesman spokesperson spokeswoman journalist specialist trainer coach designer director editor expert painter poet researcher reporter producer analyst consultant",
    "学习教育": "academy tuition examination researcher diary journal",
    "家庭人际": "bride teens lad youngster ancestor folk gentleman sir lady? king queen prince princess lord",
    "情绪性格": "happiness pleasure excitement surprise passion disappointment frustration embarrassment compassion affection spite contempt outrage misery distress patience honesty pity pride shame guilt grief suffering concern desire",
    "娱乐休闲": "tent casino tournament gig parade firework animation artwork poetry poem verse tale fiction entertainment studio venue arena",
    "城市公共": "cemetery embassy headquarters monument lobby nursery",
    "自然动物": "rose bush weed cave desert continent bacteria gene ash timber tide terrain predator prey beast creature coal diamond gold silver steel metal plastic rubber liquid powder fluid crystal fibre acid steam smoke flame flash heat darkness shade shadow slope stream peak horizon globe universe planet? rose palm? rose",
    "安全冲突": "bombing invasion battlefield firearm militant militia terrorist torture assassination trafficking arms defender spy cop",
    "数量程度": "litre tonne ton gallon acre inch meter fraction ratio proportion density width length height depth volume mass bulk",
    "科技网络": "desktop console graphics electronics laser radar sensor drone interface circuit analytics input output configuration connectivity",
    "沟通说话": "announcement discussion argument debate quotation commentary hint gesture insult declaration assertion",
    "思考判断": "assumption awareness perception realization reasoning speculation hypothesis? theory? notion concept idea?",
    "社会法律": "abortion tribunal prosecution allegation accused custody imprisonment allegation allegation lawsuit? allegation allegation allegation allegation",
    "时间天气": "lifetime meantime duration anniversary era? generation",
    "身体看病": "cheek palm wrist lap pregnancy breathing obesity medication vaccination injection disability cheek syndrome? cheek",
}

# After moving leftovers, split remaining abstract nouns.
ABSTRACT = {
    "事物与部分": """
        thing object item part piece bit stuff element unit section segment portion fragment component
        feature aspect detail factor core base basis form type sort kind category class group set series
        list collection mixture sample specimen substance material matter stuff item object thing
        piece bit bunch pile row chain cycle combination mixture composition content
        whole remainder remains extract fragment chunk bulk
        top bottom front middle center side edge corner surface layer
        """,
    "过程与变化": """
        process procedure development growth progress transition movement motion advance evolution
        formation making production construction preparation planning implementation activation
        adjustment adaptation modification conversion replacement restoration revision rotation
        processing handling completion beginning ending opening closure breakthrough breakdown
        emergence outbreak revival expansion reduction improvement decline boom
        making doing action activity effort attempt trial testing
        """,
    "因果与结果": """
        cause effect result outcome consequence aftermath impact influence implication finding
        conclusion solution reason purpose aim goal objective target motive intent intention
        origin source root basis
        """,
    "信息与文本": """
        information info fact article text note notice record quotation definition description
        explanation summary outline introduction reference index catalogue archive documentation
        transcript memo newsletter publication edition copy draft script narrative metaphor myth
        legend biography memoir writing printing journalism coverage commentary critique survey
        questionnaire statistic chart diagram illustration image photograph logo icon symbol sign
        signal caption headline topic theme title term phrase? word? text content message
        announcement report statement proposal recommendation feedback inquiry query
        """,
    "组织与制度": """
        organization institution system structure framework administration management committee
        council commission agency association corporation firm enterprise establishment academy
        institute foundation ministry infrastructure protocol standard criterion custom tradition
        norm convention practice routine membership leadership management supervision
        headquarters department sector industry
        """,
    "价值与品质": """
        ability quality value importance significance meaning sense essence nature character
        personality identity reputation honor dignity integrity virtue goodness beauty charm
        excellence merit talent strength weakness advantage disadvantage benefit favor privilege
        independence autonomy equality fairness creativity intelligence wisdom skill capacity
        potential reliability accuracy precision clarity complexity simplicity
        """,
    "问题与困难": """
        problem issue trouble difficulty obstacle barrier challenge fault error mistake defect
        flaw failure lack shortage deficiency deficit dilemma burden pressure tension dispute
        controversy abuse damage destruction loss crisis emergency risk danger threat
        complaint criticism objection drawback disadvantage
        """,
    "机会与选择": """
        chance opportunity possibility option alternative plan proposal suggestion recommendation
        perspective viewpoint outlook prospect potential preference choice decision
        """,
    "时空与位置": """
        moment occasion event incident situation circumstance condition state status position
        place location area region zone site spot space field ground land territory boundary
        timeline timing pace frequency sequence order rank level
        background setting context environment atmosphere
        """,
    "经济与交易": """
        economy economics payment spending consumption demand supply trade trading commerce
        marketing advertising advertisement ad contract transaction investment investor fund
        funding profit revenue inflation recession prosperity asset export import resource
        property ownership premium subsidy bonus compensation allowance donation charity
        insurance deficit surplus expenditure turnover shareholder dealer bid budget cost price
        fee tax debt loan mortgage wage salary income expense
        """,
    "文化宗教艺术": """
        culture religion faith god heaven hell soul spirit prayer worship ritual ceremony
        celebration anniversary funeral burial grave memorial heritage tradition myth legend
        magic fantasy media broadcasting publishing literature design architecture exhibition
        festival holiday wedding
        """,
    "政治与权力": """
        power authority control command rule reign regime empire kingdom republic nation state
        citizenship vote voting poll ballot protest rally demonstration revolution coup sanction
        alliance coalition faction elite sovereignty jurisdiction governance diplomacy
        ambassador president minister parliament congress senate politics government election
        democracy campaign policy regulation
        """,
    "心理与感受": """
        happiness pleasure excitement surprise desire passion ambition motivation incentive
        inspiration curiosity interest attention awareness consciousness perception sensation
        instinct preference satisfaction relief frustration disappointment embarrassment
        pity compassion affection spite contempt outrage misery distress concern attitude
        mindset ego self identity personality trait habit feeling emotion mood fear anger
        anxiety depression hope belief confidence courage shame guilt pride
        """,
}


def words_of(text: str) -> list[str]:
    raw_text = text.replace("\n", " ").replace(",", " ")
    out = []
    for raw in raw_text.split():
        w = raw.strip()
        if w.endswith("?"):
            w = w[:-1]
        if w and w not in out:
            out.append(w)
    return out


def build_move_map() -> dict[str, str]:
    mapping = {}
    for scene, text in MOVE.items():
        for w in words_of(text):
            mapping.setdefault(w, scene)
    return mapping


def build_abstract_map() -> dict[str, str]:
    mapping = {}
    for scene, text in ABSTRACT.items():
        for w in words_of(text):
            mapping.setdefault(w, scene)
    for scene, text in EXTRA.items():
        for w in words_of(text):
            mapping[w] = scene
    mapping["ice cream"] = "吃"
    mapping["t-shirt"] = "穿衣外貌"
    mapping.update(REMAINING)
    return mapping


def fallback_abstract(word: str) -> str:
    return "其他概念"


def main() -> None:
    src = json.loads(SRC.read_text(encoding="utf-8"))
    move_map = build_move_map()
    abstract_map = build_abstract_map()

    scenes: dict[str, list] = defaultdict(list)
    leftover = []
    moved = 0
    split = 0

    for scene, rows in src["scenes"].items():
        if scene != "抽象概念":
            scenes["洗漱卫生" if scene == "拉撒洗漱" else scene].extend(rows)
            continue
        for row in rows:
            word = row[0]
            if word in move_map:
                scenes[move_map[word]].append(row)
                moved += 1
                continue
            target = abstract_map.get(word) or fallback_abstract(word)
            scenes[target].append(row)
            if word not in abstract_map and word not in move_map:
                leftover.append((word, target))
            else:
                split += 1

    def apply_split(source_scene: str, mapping: dict[str, str]) -> None:
        rows = scenes.pop(source_scene, [])
        missing = []
        for row in rows:
            target = mapping.get(row[0])
            if not target:
                missing.append(row[0])
                continue
            scenes[target].append(row)
        if missing:
            raise SystemExit(f"{source_scene} unmapped: {', '.join(missing)}")

    apply_split("语法骨架", GRAMMAR_MAP)
    apply_split("通用动作", ACTION_MAP)
    apply_split("通用描述", DESCRIPTION_MAP)

    missing_reclass = []
    for word, target in RECLASS.items():
        found = None
        source = None
        for name, rows in scenes.items():
            for row in rows:
                if row[0] == word:
                    found = row
                    source = name
                    break
            if found:
                break
        if not found:
            missing_reclass.append(word)
            continue
        if source != target:
            scenes[source] = [row for row in scenes[source] if row[0] != word]
            scenes[target].append(found)
    if missing_reclass:
        raise SystemExit("reclass missing: " + ", ".join(missing_reclass))

    zh_map = json.loads(ZH_PATH.read_text(encoding="utf-8"))
    missing_zh = []
    for rows in scenes.values():
        for row in rows:
            gloss = zh_map.get(row[0])
            if not gloss:
                missing_zh.append(row[0])
                continue
            if len(row) == 4:
                row.insert(2, gloss)
            else:
                row[2] = gloss
    if missing_zh:
        raise SystemExit("missing Chinese: " + ", ".join(missing_zh[:30]))

    missing_ipa_fix = [word for word in IPA_FIXES if not any(row[0] == word for rows in scenes.values() for row in rows)]
    if missing_ipa_fix:
        raise SystemExit("ipa fix missing: " + ", ".join(missing_ipa_fix))
    for rows in scenes.values():
        for row in rows:
            if row[0] in IPA_FIXES:
                row[1] = IPA_FIXES[row[0]]

    for source, groups in SPLITS.items():
        rows = {row[0].lower(): row for row in scenes.get(source, [])}
        used = set()
        for name, words in groups.items():
            scenes[name] = []
            for word in words:
                key = word.lower()
                if key not in rows or key in used:
                    raise SystemExit(f"{source} split error: {word}")
                used.add(key)
                scenes[name].append(rows[key])
        leftover = sorted(word for word in rows if word not in used)
        if leftover:
            raise SystemExit(f"{source} leftover: {', '.join(leftover)}")
        scenes.pop(source, None)

    card_stats = apply_card_fixes(scenes)
    attach_pos(scenes)

    # stable scene order
    daily = ["吃", "喝", "洗漱卫生", "睡与休息", "穿衣外貌", "家与家务", "身体部位", "生病受伤", "健康就医"]
    life = ["出行", "交通工具", "购物金钱", "工作场所", "职业身份", "学习教育", "家庭", "人际关系", "心情情绪", "性格态度", "时间天气", "运动比赛", "影视音乐", "艺术爱好", "城市公共"]
    people_places = ["人物角色", "日常物品"]
    abstract = [
        "事物", "部分组成", "过程", "变化", "因果与结果", "信息与文本", "组织与制度",
        "价值与品质", "问题与困难", "机会与选择", "时空与位置", "数量程度",
        "经济与交易", "文化宗教艺术", "政治与权力", "心理与感受", "其他概念",
    ]
    grammar = GRAMMAR_ORDER
    actions = ACTION_ORDER
    descriptions = DESCRIPTION_ORDER
    cross = ["说话", "交流", "思考", "判断", "社会", "法律", "科技网络", "动物", "自然地理", "物质环境", "安全", "冲突"]
    order = daily + life + people_places + abstract + grammar + actions + descriptions + cross

    # keep any unexpected scene
    for name in list(scenes):
        if name not in order:
            order.append(name)

    counts = {name: len(scenes.get(name, [])) for name in order if scenes.get(name)}
    payload = {
        "total": src["total"],
        "counts": counts,
        "order": [name for name in order if scenes.get(name)],
        "groups": {
            "日常起居": [s for s in daily if scenes.get(s)],
            "生活事务": [s for s in life if scenes.get(s)],
            "人物与物品": [s for s in people_places if scenes.get(s)],
            "抽象再分": [s for s in abstract if scenes.get(s)],
            "语法再分": [s for s in grammar if scenes.get(s)],
            "动作再分": [s for s in actions if scenes.get(s)],
            "描述再分": [s for s in descriptions if scenes.get(s)],
            "跨场景": [s for s in cross if scenes.get(s)],
        },
        "hints": {
            "吃": "吃饭、做饭、味道、餐具",
            "喝": "喝水、咖啡、酒水",
            "洗漱卫生": "卫生间、洗澡、刷牙",
            "睡与休息": "睡觉、起床、休息",
            "穿衣外貌": "衣服、外貌、打扮",
            "家与家务": "房子、家具、打扫",
            "身体部位": "头、手、脚、内脏",
            "生病受伤": "生病、疼痛、受伤、疫情",
            "健康就医": "看病、吃药、手术、锻炼",
            "出行": "出发、到达、路线、旅行",
            "交通工具": "车、船、飞机、道路",
            "购物金钱": "买卖、价格、银行",
            "工作场所": "上班、公司、任务、会议",
            "职业身份": "职业、职务、工作人员",
            "学习教育": "学校、读书、考试",
            "家庭": "家人、亲属、婚育",
            "人际关系": "朋友、往来、称呼",
            "心情情绪": "高兴、难过、害怕、生气",
            "性格态度": "性格、态度、待人方式",
            "时间天气": "钟点、日期、天气",
            "运动比赛": "球类、跑步、比赛",
            "影视音乐": "电影、音乐、表演",
            "艺术爱好": "画画、爱好、聚会、假期",
            "城市公共": "城市、公共场所",
            "人物角色": "身份、职业称呼、人物类型",
            "日常物品": "常见物件和工具",
            "事物": "东西、种类、样品、实体",
            "部分组成": "部分、组成、形状、位置",
            "过程": "步骤、制作、处理、执行",
            "变化": "发展、增减、转变、完成",
            "因果与结果": "原因、结果、目的、影响",
            "信息与文本": "信息、文章、记录、符号",
            "组织与制度": "机构、系统、规则、惯例",
            "价值与品质": "能力、价值、品质、名声",
            "问题与困难": "问题、困难、错误、损失",
            "机会与选择": "机会、选择、计划、前景",
            "时空与位置": "时间、地点、状态、顺序",
            "数量程度": "数量、尺寸、比例、测量",
            "经济与交易": "经济、买卖、资金、资源",
            "文化宗教艺术": "文化、宗教、艺术、传统",
            "政治与权力": "政治、权力、国家、治理",
            "心理与感受": "想法、感受、动机、态度",
            "其他概念": "暂未归入上面细类的概念",
            "代词冠词": "我、你、他、这、那、冠词",
            "介词": "地点、时间、方向关系",
            "连词连接": "因为、但是、如果、所以",
            "数量词": "数字、多少、全部、一些",
            "情态助动": "能、必须、应该、将会",
            "礼貌回应": "你好、谢谢、请、对不起",
            "疑问副词": "怎么、何时、何地、频率",
            "移动前往": "走、跑、进出、返回",
            "拿放给予": "拿、给、借、送、放",
            "开始停止": "开始、继续、暂停、结束",
            "变化增减": "变大、变小、改善、恶化",
            "制作创造": "做、建、发明、出版",
            "感知注意": "看、听、闻、注意",
            "表达主张": "说、承认、建议、拒绝",
            "查找判断": "找、查、算、证明",
            "情绪影响": "喜欢、担心、鼓励、害怕",
            "对抗强制": "反对、竞争、强迫、攻击",
            "组织协作": "合作、管理、参加、允许",
            "身体手脚": "坐、站、抓、推、折",
            "出现隐藏": "出现、消失、隐藏、展示",
            "包含连接": "包括、连接、分开、属于",
            "尝试完成": "尝试、完成、使用、准备",
            "存在发生": "存在、发生、居住、似乎",
            "大小数量": "大小、长短、多少、轻重",
            "外观颜色": "颜色、形状、软硬、明暗",
            "好坏评价": "好坏、有用、出色、值得",
            "负面评价": "糟糕、危险、有害、尴尬",
            "难易对错": "难易、真假、清楚、准确",
            "能力性格": "性格、态度、道德、立场",
            "能力才干": "能力、技能、经验、强弱",
            "时间新旧": "新旧、早晚、先后、时代",
            "频率持续": "每天、经常、突然、暂时",
            "可能确定": "可能、肯定、显然、据说",
            "位置方向": "前后、内外、远近、各地",
            "程度副词": "很、非常、几乎、完全",
            "方式副词": "小心地、慢慢地、正确地",
            "重要普通": "重要、普通、特别、主要",
            "社会文化": "社会、宗教、艺术、制度",
            "科技产业": "科学、工业、商业、技术",
            "状态条件": "开关、空满、准备、失踪",
            "相同不同": "相同、不同、混合、单独",
            "说话": "说、问、喊、语言",
            "交流": "讨论、通知、说服、回应",
            "思考": "想、记、理解、意识",
            "判断": "决定、比较、分析、推断",
            "社会": "社会、政治、公民、改革",
            "法律": "法律、法院、犯罪、审判",
            "科技网络": "电脑、网络、软件",
            "动物": "常见动物和身体特征",
            "自然地理": "山水、植物、天气以外的自然",
            "物质环境": "材料、元素、能量",
            "安全": "危险、事故、保护、救援",
            "冲突": "战争、攻击、武器、对抗",
        },
        "scenes": {name: scenes[name] for name in order if scenes.get(name)},
    }
    total = sum(len(v) for v in payload["scenes"].values())
    if total != src["total"]:
        raise SystemExit(f"count mismatch {total} != {src['total']}")

    OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print("total", total)
    print("moved", moved, "explicit-split", split, "fallback", len(leftover))
    print("card fixes", card_stats)
    print("scenes", len(payload["order"]))
    for name in payload["order"]:
        print(f"{name}\t{payload['counts'][name]}")
    print("--- fallback sample ---")
    by = Counter(t for _, t in leftover)
    print(dict(by))
    print(", ".join(w for w, t in leftover if t == "其他概念")[:1500])
    print("other count", payload["counts"].get("其他概念", 0))


if __name__ == "__main__":
    main()
