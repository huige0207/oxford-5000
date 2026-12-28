# -*- coding: utf-8 -*-
"""Explicit second-pass labels for remaining abstract leftovers."""

EXTRA = {
    "日常物品": """
        bell box bubble container elevator envelope hook kit ladder label nail needle net package
        pin rope stamp telephone tent tire tool tube wire barrel bench cabinet fixture gear hammer
        mask pad patch spray tank trailer warehouse bag seat shelter poster stamp recording
        monitor satellite receiver drone laser radar sensor lens hook arrow bat blade hammer
        barrel beam canvas horn? needle pin rope string thread tube wire tank mill pipeline
        """,
    "人物角色": """
        agent author captain champion coach critic dentist designer director editor expert
        governor hero king lord master owner painter poet priest prince princess queen reader
        reporter researcher servant sir specialist trainer viewer visitor volunteer winner
        novelist therapist historian economist psychologist film-maker columnist commentator
        founder ambassador bishop councillor deputy donor lad mentor motorist patron philosopher
        pioneer protester settler spokesman spokesperson spokeswoman successor taxpayer trustee
        veteran youngster activist advocate ally billionaire civilian collector commander
        coordinator defender delegate enthusiast follower fool investigator magistrate militant
        nominee observer offender seeker spy supporter terrorist villain bride captain crew
        participant organizer producer specialist supporter winner fool genius? individual
        member opponent participant peer rival resident? servant sir stranger? teen teens
        ancestor alien monster ghost devil angel demon villain hero champion fool critic
        specialist expert professional? practitioner? aide assistant? clerk? waiter?
        """,
    "地点场所": """
        cave desert arena casino cemetery chamber embassy headquarters lobby monument nursery
        pit stall studio venue warehouse resort shelter site spot zone field ground land
        territory colony homeland kingdom empire republic forum hub outlet stall pit
        """,
    "身体看病": "cheek palm wrist lap pregnancy breathing obesity medication vaccination injection disability organ cell gene",
    "吃": "ice cream",
    "穿衣外貌": "t-shirt mask",
    "自然动物": """
        rose bush weed cave desert continent bacteria gene ash timber tide terrain predator prey
        beast creature coal diamond gold silver steel metal plastic rubber liquid powder fluid
        crystal fibre acid steam smoke flame flash heat darkness shade shadow slope stream peak
        horizon globe universe air coal dirt landscape pet rose weed ash debris timber weed
        """,
    "事物与部分": """
        thing object item part piece bit stuff element unit section segment portion fragment
        component feature aspect detail factor core base basis form type sort kind category
        class group set series list collection mixture sample specimen substance material matter
        bunch pile row chain cycle combination composition content whole remainder remains
        extract chunk bulk top bottom front middle center side edge corner surface layer
        angle block board branch cell column container copy frame gap hole line link load
        mass model package panel pattern piece pile point row sample shape sort stuff unit
        variety version volume cluster array segment strip handful chunk dot footprint
        """,
    "过程与变化": """
        process procedure development growth progress transition movement motion advance
        evolution formation making production construction preparation planning implementation
        activation adjustment adaptation modification conversion replacement restoration
        revision rotation processing handling completion beginning ending opening closure
        breakthrough breakdown emergence outbreak revival expansion reduction improvement
        boom action activity effort attempt trial testing making doing running search
        discovery creation invention exploration experiment examination investigation
        negotiation recruitment registration retirement revision screening testing training
        manufacturing mining processing reconstruction rehabilitation simulation
        """,
    "因果与结果": """
        cause effect result outcome consequence aftermath impact influence implication finding
        conclusion solution reason purpose aim goal objective target motive intent intention
        origin source root basis success failure victory defeat? reward prize
        """,
    "信息与文本": """
        information info fact article text note notice record quotation definition description
        explanation summary outline introduction reference index catalogue archive documentation
        transcript memo newsletter publication edition copy draft script narrative metaphor myth
        legend biography memoir writing printing journalism coverage commentary critique survey
        questionnaire statistic chart diagram illustration image photograph logo icon symbol
        sign signal caption headline topic theme title term content message announcement report
        statement proposal recommendation feedback inquiry query diary journal tale fiction
        poetry poem verse plot scene script recording mail poster profile signature slogan
        tale topic writing literature? novel? magazine? newspaper?
        """,
    "组织与制度": """
        organization institution system structure framework administration management committee
        council commission agency association corporation firm enterprise establishment academy
        institute foundation ministry infrastructure protocol standard criterion custom tradition
        norm convention practice routine membership leadership supervision headquarters
        department sector industry board league partnership hierarchy mainstream regime
        """,
    "价值与品质": """
        ability quality value importance significance meaning sense essence nature character
        personality identity reputation honor dignity integrity virtue goodness beauty charm
        excellence merit talent strength weakness advantage disadvantage benefit favor privilege
        independence autonomy equality fairness creativity intelligence wisdom skill capacity
        potential reliability accuracy precision clarity complexity simplicity fame glory
        popularity respect privacy luck fortune certainty uncertainty honesty loyalty courtesy
        """,
    "问题与困难": """
        problem issue trouble difficulty obstacle barrier challenge fault error mistake defect
        flaw failure lack shortage deficiency deficit dilemma burden pressure tension dispute
        controversy abuse damage destruction loss crisis emergency risk danger threat complaint
        criticism objection drawback mystery trouble chaos hazard debt? shortage gap
        """,
    "机会与选择": """
        chance opportunity possibility option alternative plan proposal suggestion recommendation
        perspective viewpoint outlook prospect potential preference choice decision initiative
        strategy tactic approach method means way
        """,
    "时空与位置": """
        moment occasion event incident situation circumstance condition state status position
        place location area region zone site spot space field ground land territory boundary
        timeline timing pace frequency sequence order rank level background setting context
        environment atmosphere age lifetime meantime duration interval phase stage step
        beginning ending destination entrance exit passage path platform
        """,
    "数量程度": """
        amount number quantity volume mass bulk majority minority average rate ratio proportion
        percentage fraction inch meter litre tonne ton gallon acre measurement statistic
        analytics calculation equation formula parameter variable density width length height
        depth size scale range extent degree level odds quota margin handful
        """,
    "经济与交易": """
        economy economics payment spending consumption demand supply trade trading commerce
        marketing advertising advertisement ad contract transaction investment investor fund
        funding profit revenue inflation recession prosperity asset export import resource
        property ownership premium subsidy bonus compensation allowance donation charity
        insurance deficit surplus expenditure turnover shareholder dealer bid budget cost
        price fee tax debt loan mortgage wage salary income expense booking rental proceeds
        monopoly franchise trademark copyright patent venture yield
        """,
    "文化宗教艺术": """
        culture religion faith god heaven hell soul spirit prayer worship ritual ceremony
        celebration anniversary funeral burial grave memorial heritage tradition myth legend
        magic fantasy media broadcasting publishing literature design architecture exhibition
        festival holiday wedding artwork poetry music drama theater gallery museum craft
        rhythm tune tone pop punk bass entertainment horror tragedy spectacle debut sequel
        """,
    "政治与权力": """
        power authority control command rule reign regime empire kingdom republic nation state
        citizenship vote voting poll ballot protest rally demonstration revolution coup sanction
        alliance coalition faction elite sovereignty jurisdiction governance diplomacy
        ambassador president minister parliament congress senate politics government election
        democracy campaign policy regulation ideology capitalism welfare liberty mandate
        referendum constituency levy sanction propaganda
        """,
    "心理与感受": """
        happiness pleasure excitement surprise desire passion ambition motivation incentive
        inspiration curiosity interest attention awareness consciousness perception sensation
        instinct preference satisfaction relief frustration disappointment embarrassment
        pity compassion affection spite contempt outrage misery distress concern attitude
        mindset ego self identity personality trait habit feeling emotion mood fear anger
        anxiety depression hope belief confidence courage shame guilt pride laughter horror
        romance suffering tragedy certainty uncertainty suspicion prejudice bias conscience
        """,
    "安全冲突": """
        bombing invasion battlefield firearm militant militia terrorist torture assassination
        trafficking arms defender spy cop conspiracy clash confrontation execution custody
        imprisonment raid? weapon? gun?
        """,
    "社会法律": """
        abortion tribunal prosecution allegation accused custody imprisonment theft offender
        penalty bail warrant plea proceedings indictment magistrate solicitor regulator
        discrimination harassment racism prejudice injustice
        """,
    "科技网络": """
        desktop console graphics electronics laser radar sensor drone interface circuit
        analytics input output configuration connectivity mechanism satellite monitor
        """,
    "娱乐休闲": """
        tent casino tournament gig parade firework animation artwork poetry poem verse tale
        fiction entertainment studio venue arena tourism resort outing gambling lottery
        """,
    "工作职业": """
        dentist therapist novelist historian economist psychologist film-maker columnist
        commentator spokesman spokesperson spokeswoman journalist specialist trainer coach
        designer director editor expert painter poet researcher reporter producer analyst
        consultant duty career? profession? occupation?
        """,
    "家庭人际": """
        bride teens lad youngster ancestor folk sir king queen prince princess lord gender
        sex partnership peer
        """,
    "沟通说话": """
        announcement discussion argument debate quotation commentary hint gesture insult
        declaration assertion appeal contact request response praise criticism debate
        """,
    "思考判断": """
        assumption awareness perception realization reasoning speculation theory notion
        concept idea philosophy psychology discipline principle premise analogy
        """,
    "情绪性格": """
        happiness pleasure excitement surprise passion disappointment frustration embarrassment
        compassion affection spite contempt outrage misery distress patience honesty pity
        pride shame guilt grief suffering concern desire laughter
        """,
    "时间天气": "lifetime meantime duration anniversary generation age chill",
    "城市公共": "cemetery embassy headquarters monument lobby nursery shelter tourism",
    "出行交通": "driving tire auto motorist transportation navigation vessel fleet trail pathway",
    "购物金钱": "auction bid payment spending consumer customer client goods commodity rental",
    "学习教育": "academy tuition examination diary journal discipline",
    "家与家务": "elevator stamp telephone litter",
}
