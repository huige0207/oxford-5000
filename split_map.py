# -*- coding: utf-8 -*-
"""Split oversized scenes into smaller learning-sized groups."""

GRAMMAR = {
    "代词冠词": """
        a an the
        i me my mine myself
        you your yours yourself
        he him his himself
        she her hers herself
        it its itself
        we us our ours ourselves
        they them their theirs themselves
        this that
        who whom whose which what whatever whoever
        anybody anyone anything
        everybody everyone everything
        nobody no one nothing
        somebody someone something
    """,
    "介词": """
        about above according to across after against along among around at
        because of before behind below between beyond by despite down during
        except for from in including inside instead of into like near next to
        of off on onto out outside over per since through throughout till to
        toward under unlike until up upon via with within without
        beside besides alongside amid beneath versus
    """,
    "连词连接": """
        and but or nor so because although though if unless whether
        while whilst whereas as than however nevertheless therefore thus
        furthermore moreover otherwise albeit yet plus
    """,
    "数量词": """
        all any both each every few many much more most less least
        some several enough half lot plenty little another other none
        such same either neither one
        zero two three four five six seven eight nine ten
        eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty
        thirty forty fifty sixty seventy eighty ninety
        hundred thousand million billion trillion
        first second1 third fourth fifth last1
        o'clock
    """,
    "情态助动": """
        be do have can cannot could may might must shall should
        will would ought dare need have to used to
    """,
    "礼貌回应": """
        hello hi hey bye goodbye please thank thanks sorry welcome
        yes yeah no ok all right ah oh wow excuse
    """,
    "疑问副词": """
        how when where why here there
        again already almost always ever never often sometimes usually
        just only quite rather too very maybe perhaps else not
        anywhere everywhere nowhere somewhere anyway also then still even indeed
        whenever wherever
    """,
}

ACTIONS = {
    "移动前往": """
        abandon accompany climb crawl creep cross depart descend dive drag drift
        drop embark enter evacuate float flow follow jump leap lift lower
        move mount plunge pull pursue push reach return rise roll skip
        slide slip soar spin stay stumble swing throw toss transfer turn
        wander withdraw accelerate bounce circulate displace divert elevate
        leap plunge reach return rise roll skip slide slip soar spin
        stay stumble swing throw toss transfer turn wander withdraw
        rotate steer stumble soar skip
    """,
    "拿放给予": """
        accept acquire borrow bring carry catch collect consume donate earn
        equip fill gain get give grab grant hold inherit insert keep
        lay lend obtain offer pack pick possess provide receive release
        remove replace retain rid scrap seize send set take transmit
        allocate assign compensate discard discharge dispose dump regain
        retrieve distribute put delete
    """,
    "开始停止": """
        begin start continue finish stop quit pause cease commence halt
        terminate expire initiate proceed linger persist remain wait await
        postpone cancel interrupt suspend launch maintain preserve conserve
        endure activate sustain
    """,
    "变化增减": """
        adapt alter become break collapse convert crack crush decline decrease
        develop diminish dissolve drain drown enhance expand extend fade
        grow improve increase modify multiply raise reduce reverse ruin
        shrink spoil spread strengthen stretch tighten transform vary weaken
        widen worsen accelerate amend bolster boost burst deteriorate
        escalate heighten induce intensify maximize minimize mitigate offset
        overturn reinforce render renew restore revive shrink stabilize
        stimulate surpass trigger upgrade
        affect enable adjust evolve exceed enrich flourish shatter spark thrive
    """,
    "制作创造": """
        arrange build carve compile compose construct create cultivate devise
        edit erect establish forge formulate found generate invent make
        manufacture mark publish rebuild reproduce assemble
    """,
    "感知注意": """
        alert buzz concentrate detect distract focus glance hear listen look
        observe overlook regard scan see smell stare touch
    """,
    "表达主张": """
        acknowledge admit advertise allege approve assert assure beg blame
        boast broadcast cite claim clarify complain concede confess confirm
        congratulate contend? correspond criticize declare demonstrate deny
        depict dictate dub echo emphasize endorse enquire exaggerate express
        guarantee hail illustrate imply indicate insist instruct invoke
        justify leak nod? plead pledge portray prescribe proclaim prompt
        propose recommend recount refer refuse reject relate remind repeat
        represent specify suggest summarize swear urge vow
        bless pretend pose pray convey denounce
    """,
    "查找判断": """
        anticipate assess attribute calculate characterize check classify
        conceive correlate count define derive determine differentiate
        discover distinguish examine explore find inspect investigate locate
        measure opt prioritize presume prove recall reflect resolve seek
        select solve suspect trace verify weigh
    """,
    "情绪影响": """
        admire applaud appreciate aspire attract bother cheer confuse cope?
        disappoint discourage disturb encourage evoke forgive frighten haunt
        hesitate ignore impress inspire indulge miss motivate neglect offend
        obsess overwhelm prefer react regret relieve scare satisfy stun
        suffer tease tempt terrify tolerate want reassure
    """,
    "对抗强制": """
        abolish accuse beat betray cheat compete compel condemn confine
        confront conquer convict defeat defy detain devastate dismiss
        disrupt dominate eliminate execute hunt impose inflict inhibit
        interfere intervene invade kidnap manipulate oppose prevent provoke
        punch resist restrict rob sack secure seize? slap stab struggle
        sue suppress surrender tackle trap undermine violate whip
        safeguard deprive
    """,
    "组织协作": """
        accommodate administer allow appoint assist attend authorize
        collaborate comply conduct consult contribute cooperate coordinate
        deploy designate elect employ enable enact enforce engage enrol
        entitle facilitate? foster govern interact join let mobilize
        nominate obey oblige organize oversee participate permit preside
        register sponsor submit subscribe uphold empower facilitate
    """,
    "身体手脚": """
        bang bend blow bow cling close cut dig dip fold grasp grind
        hack hang hit kick knock lean lie lie2 nod press pump rip
        rub scratch screw seal shake shut sit slam slash smash snap
        soak spill squeeze stand stir suck twist wrap sigh
    """,
    "出现隐藏": """
        appear bury conceal cover disappear disclose display emerge exhibit
        expose hide highlight loom manifest reveal shine unfold unveil vanish
    """,
    "包含连接": """
        absorb accumulate add adhere align associate attach belong bind blend
        combine complement comprise connect consist consolidate constitute
        contain depend divide embed embody embrace encompass exclude fasten
        gather include incorporate integrate involve isolate join? merge mix
        rely split stick surround unify unite
    """,
    "尝试完成": """
        accomplish achieve act adopt aim apply avoid bet commit cope deal
        devote ensure exploit fulfil handle implement intend operate overcome
        perform prepare qualify specialize strive succeed try undertake use
        utilize attain
    """,
    "存在发生": """
        arise behave born coincide deserve differ encounter ensue erupt exist
        happen incur live occupy occur originate precede prevail require
        resemble reside seem settle span tend undergo
    """,
}

DESCRIPTIONS = {
    "大小数量": """
        big small large long wide narrow thick giant massive vast immense
        tremendous considerable extensive lengthy large-scale minimal
        substantial whole entire extra additional sufficient insufficient
        adequate inadequate excessive limited heavy deep high low broad
        grand medium complete overall comprehensive lesser marginal partial
    """,
    "外观颜色": """
        black blue brown green gray pink purple red white yellow pale
        shiny dark bright colourful colored wooden curly pointed smooth
        rough sticky soft hard hollow curved steep vertical linear parallel
        shaped dense fragile delicate bare transparent visible invisible
        golden magnetic optical graphic visual audio loud noisy quiet
        silent color fancy plain neat matching artificial bent flexible
        folding loose round shallow sharp solid tight
    """,
    "好坏评价": """
        good bad excellent awesome perfect outstanding superb fabulous
        magnificent brilliant glorious spectacular remarkable impressive
        pleasant enjoyable amusing entertaining fascinating appealing
        charming engaging attractive desirable beneficial helpful useful
        useless valuable precious worthwhile worthy negative positive
        favourable encouraging promising worse worst better best ideal super
        acceptable effective efficient fair favorite incredible peaceful
        successful unfair worth astonishing fortunate memorable compelling
        festive intriguing meaningful productive profound striking superior
        controversial dull
    """,
    "负面评价": """
        tragic disastrous devastating damaging destructive adverse
        unfortunate disappointing depressing disturbing shocking offensive
        ridiculous absurd flawed crude awkward problematic unacceptable
        severe harsh brutal vicious deadly fatal evil wrong explosive
        overwhelming
    """,
    "难易对错": """
        easy difficult hard tough challenging complicated complex simple
        straightforward clear confusing vague obvious apparent evident
        accurate correct incorrect false true real genuine fake authentic
        valid legitimate precise exact definite reliable credible misleading
        so-called realistic convenient handy functional practical applicable
        viable absolute actual appropriate consistent detailed imaginary
        proper pure relevant suitable abstract convincing elaborate explicit
        inappropriate irrelevant pronounced subtle systematic
    """,
    "能力性格": """
        dishonest loyal modest humble bold determined willing impatient
        aggressive passive dynamic lively vibrant mature sophisticated
        sensible sensitive rational intellectual dedicated cooperative
        supportive protective defensive hostile fierce racist feminist
        liberal conservative progressive radical humanitarian ethical moral
        decent responsible accountable independent dependent voluntary
        gay lesbian sexy romantic dear psychological cognitive deliberate
        dominant hopeful inclined influential intimate neutral selective
        strategic tactical vulnerable
    """,
    "能力才干": """
        able unable capable competent skilled talented experienced qualified
        eligible careful careless thorough creative innovative wise silly
        amateur working retired busy active specialized robust competitive
        powerful strong weak decisive
    """,
    "时间新旧": """
        ancient modern medieval historic historical old young elderly junior
        senior teenage new newly recently current currently previous
        previously former formerly prior initial initially final finally
        next following subsequent subsequently latter preliminary upcoming
        imminent forthcoming ongoing lately shortly presently thereafter
        sometime eventually ultimately forever anymore old-fashioned
        classical advanced original all-time follow-up prospective
        revolutionary unprecedented
    """,
    "频率持续": """
        temporary temporarily permanent permanently brief briefly instant
        instantly sudden suddenly long-term short-term lifelong
        long-standing long-time daily weekly monthly annually frequent
        frequently occasional occasionally regular regularly constant
        constantly continuous continually consecutive successive timely due
        expected unexpected predictable inevitable immediate immediately
        once twice repeated persistent endless interim quick rapid steady
        full-time part-time random urgent acute serial
    """,
    "可能确定": """
        possible impossible likely unlikely certain certainly probable
        probably potential potentially apparent apparently obvious obviously
        sure surely definite definitely convinced sceptical credible
        allegedly reportedly supposedly presumably seemingly undoubtedly
        hopefully
    """,
    "位置方向": """
        ahead away backward forward aside apart central inner outer
        northern southern eastern western nearby distant remote adjacent
        neighbouring overseas worldwide local global national nationwide
        regional municipal provincial domestic international marine offshore
        tropical indigenous native surrounding situated located absent
        halfway forth rear upper upward downward internal external
        underlying opposite together alone isolated scattered widespread
        universal elsewhere far hence direct indirect
    """,
    "程度副词": """
        absolutely actually badly basically certainly clearly especially
        exactly fairly greatly hardly heavily incredibly largely necessarily
        particularly perfectly really relatively seriously significantly
        simply somewhat strongly terribly thoroughly truly utterly wholly
        considerably dramatically essentially exclusively firmly genuinely
        merely notably overly partially predominantly purely reasonably
        severely strictly substantially altogether barely broadly
        consistently critically desperately efficiently frankly freely
        hopefully? ironically likewise literally namely nonetheless openly
        readily regardless respectively somehow steadily thankfully thereby
        accordingly alike arguably continually whatsoever further increasingly
        solely
    """,
    "方式副词": """
        carefully closely commonly correctly deliberately differently
        directly easily equally eventually fortunately generally gradually
        happily immediately initially loudly naturally normally occasionally
        originally personally possibly previously properly quickly quietly
        rapidly recently regularly sadly similarly slowly specifically
        successfully suddenly typically unfortunately widely accidentally
        accurately additionally annually briefly consequently formerly
        frequently instantly lately monthly newly permanently precisely
        primarily automatically effectively instead well simultaneously
    """,
    "重要普通": """
        important crucial vital essential necessary unnecessary significant
        major minor main chief primary secondary fundamental basic leading
        prominent high-profile prestigious famous renowned legendary
        notorious popular ordinary common usual unusual typical normal rare
        unique special particular general specific moderate mild extreme
        intense intensive stark sheer mere notable exceptional extraordinary
        odd strange mysterious critical everyday natural prime ultimate
        exotic bizarre infamous
    """,
    "社会文化": """
        social cultural religious holy sacred spiritual secular literary
        artistic architectural aesthetic dramatic romantic classical classic
        traditional conventional ethnic racial tribal royal civic municipal
        congressional parliamentary presidential electoral judicial
        regulatory administrative institutional organizational informal
        personal sexual compulsory constitutional editorial liable magical
        mandatory symbolic trans
    """,
    "科技产业": """
        scientific technological industrial commercial corporate profitable
        costly capitalist communist socialist nuclear environmental
        ecological biological genetic chemical electric electrical mechanical
        clinical renewable sustainable experimental statistical mathematical
        theoretical operational automatic automatically physical organic
        evolutionary instrumental interactive non-profit structural viral
    """,
    "状态条件": """
        open closed empty covered connected associated involved related
        available accessible ready prepared spare used living divorced
        homeless engaged satisfied amazed impressed concerned depressed
        unconscious uncomfortable painful relaxing exciting surprising
        embarrassing moving bound based intended lost missing hidden secret
        anonymous unknown familiar crowded armed fixed included opposed
        organized own spoken stable balanced intact integrated oral written
    """,
    "相同不同": """
        similar different distinct distinctive identical alike comparable
        comparative corresponding equal diverse varied mixed hybrid dual
        mutual joint collective united separate exclusive inclusive generic
        inherent integral sole solo single contrary respective
    """,
}


MULTIWORD = [
    "according to",
    "all right",
    "because of",
    "have to",
    "instead of",
    "next to",
    "no one",
    "used to",
]


def words_of(text: str) -> list[str]:
    raw_text = " " + text.replace("\n", " ").replace(",", " ") + " "
    held = {}
    for i, phrase in enumerate(MULTIWORD):
        token = f" __mw{i}__ "
        if f" {phrase} " in raw_text:
            raw_text = raw_text.replace(f" {phrase} ", token)
            held[f"__mw{i}__"] = phrase
    out = []
    for raw in raw_text.split():
        w = held.get(raw, raw).strip()
        if w.endswith("?"):
            w = w[:-1]
        if w and w not in out:
            out.append(w)
    return out


def build_split_map(groups: dict[str, str]) -> dict[str, str]:
    mapping = {}
    for scene, text in groups.items():
        for w in words_of(text):
            mapping.setdefault(w, scene)
    return mapping


GRAMMAR_MAP = build_split_map(GRAMMAR)
ACTION_MAP = build_split_map(ACTIONS)
DESCRIPTION_MAP = build_split_map(DESCRIPTIONS)

GRAMMAR_ORDER = list(GRAMMAR)
ACTION_ORDER = list(ACTIONS)
DESCRIPTION_ORDER = list(DESCRIPTIONS)
