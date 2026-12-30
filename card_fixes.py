# -*- coding: utf-8 -*-
"""Repair wrong English meanings and replace weak template examples."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AGENT_TOOLS = Path(
    r"C:\Users\westwell\.grok\agent-host-daemon\projects\C-Users-westwell-workspace-dev-workspace-wellocean-dengbao\agent-tools"
)
POS_SRC = AGENT_TOOLS / "oxford5000_scenes.json"

MEANING_FIXES = {
    "litter": "trash left in a public place",
    "cheek": "the side of the face below the eye",
    "distance": "the amount of space between two places",
    "passenger": "a person traveling in a vehicle, but not driving it",
    "taxi": "a car that you pay to take you somewhere",
    "tour": "a trip to visit several places",
    "fare": "the money you pay to travel",
    "harbour": "a place where ships can stay safely",
    "transit": "the process of moving people or goods",
    "pathway": "a path for walking",
    "brand": "the name of a product made by a company",
    "coin": "a small round piece of metal money",
    "trade": "the buying and selling of goods",
    "toll": "money you pay to use a road or bridge",
    "project": "a planned piece of work",
    "schedule": "a plan of times for things to happen",
    "task": "a piece of work you need to do",
    "writer": "a person who writes books or stories",
    "supervisor": "a person who watches and directs other workers",
    "spokesman": "a man who speaks for a group",
    "spokeswoman": "a woman who speaks for a group",
    "lecture": "a talk that teaches people about a subject",
    "scholar": "a person who studies a subject deeply",
    "academy": "a school or college for special study",
    "invite": "to ask someone to come or do something",
    "kid": "a child",
    "anger": "a strong feeling of being mad",
    "score": "to get points in a game or test",
    "map": "a drawing of an area that shows places and roads",
    "author": "a person who writes a book or story",
    "fool": "a person who does silly things",
    "ink": "a colored liquid used for writing or printing",
    "list": "a set of names or things written one after another",
    "dot": "a small round mark",
    "supplement": "something added to make a thing better or complete",
    "process": "a series of actions that lead to a result",
    "chart": "a drawing that shows information",
    "diagram": "a simple drawing that explains how something works",
    "catalogue": "a list of things, often with details",
    "agenda": "a list of things to discuss or do",
    "quest": "a long search for something",
    "booking": "an arrangement to keep a seat, room, or ticket",
    "trademark": "a special name or sign that belongs to a company",
    "collect": "to bring things together",
    "pretend": "to act as if something is true when it is not",
    "hail": "to call out to someone; also frozen rain",
    "refer": "to mention someone or something",
    "characterize": "to describe the special qualities of someone or something",
    "recognize": "to know someone or something because you have seen them before",
    "reckon": "to think or calculate",
    "message": "a piece of written or spoken information sent to someone",
    "compromise": "an agreement in which each side gives up something",
    "judge": "a person who decides cases in a court; also to form an opinion",
    "reform": "a change that is meant to improve something",
    "internet": "the worldwide computer network",
    "phone": "a device used to talk to someone far away",
    "circuit": "a path that electricity can flow around",
    "electronics": "devices that use electricity, such as phones and computers",
    "cow": "a large farm animal that gives milk",
    "dog": "a common animal kept as a pet or to guard",
    "ash": "the gray powder left after something burns",
    "blast": "a sudden loud explosion",
    "spy": "a person who secretly collects information",
    "close": "to shut something; also near",
    "generic": "general; not a special brand or type",
    "bicycle": "a vehicle with two wheels that you ride",
    "boat": "a small vehicle that travels on water",
    "border": "the line between two countries or areas",
    "fuel": "a material such as gas or coal that is burned for energy",
    "route": "the way from one place to another",
    "visa": "an official paper that lets you enter a country",
    "cost": "the money you need to buy or do something",
    "tip": "extra money you give for good service",
    "care": "attention and kindness; also worry",
    "widow": "a woman whose husband has died",
    "fear": "the feeling you have when you are afraid",
    "panic": "a sudden strong feeling of fear",
    "balloon": "a small rubber bag filled with air or gas",
    "mentor": "an experienced person who helps and advises you",
    "telephone": "a phone",
    "tube": "a long hollow pipe",
    "sample": "a small amount that shows what the rest is like",
    "inquiry": "a question or an official investigation",
    "prospect": "the possibility that something will happen",
    "mandate": "official power or an order to do something",
    "farm": "land used for growing crops or keeping animals",
    "slope": "ground that goes up or down",
    "flame": "the bright hot part of a fire",
    "harm": "hurt or damage",
    "combat": "fighting, especially in a war",
    "clash": "a fight or a strong disagreement",
    "lighting": "the lights in a room or building",
    "suite": "a set of rooms, often in a hotel",
    "strain": "an injury from stretching a muscle too far; also pressure",
    "vaccination": "an injection that protects you from a disease",
    "ward": "a room or area in a hospital for patients",
    "airline": "a company that takes people by plane",
    "arrival": "the act of reaching a place",
    "east": "the direction where the sun rises",
    "flight": "a trip by plane; also the act of flying",
    "song": "a short piece of music with words",
    "trio": "a group of three people",
    "step": "one movement of the foot when walking; also a stair",
    "wrist": "the joint between the hand and the arm",
    "organ": "a body part with a special job, such as the heart",
    "palm": "the inside of the hand",
    "keyboard": "the set of keys you press on a computer or piano",
    "download": "to copy a file from the internet to your device",
    "broadband": "a fast internet connection",
    "lion": "a large wild cat with a thick mane",
    "spider": "a small animal with eight legs that often makes webs",
    "plastic": "a light man-made material used to make many objects",
    "retreat": "the act of moving back, especially in a fight",
    "compile": "to collect information and put it together",
    "grind": "to crush something into very small pieces",
    "meditation": "the practice of sitting quietly and focusing the mind",
    "telephone": "a phone",
    "drink": "a liquid that you swallow; also to swallow a liquid",
    "rest": "a time when you stop activity and relax",
    "vacuum": "a machine that cleans floors by sucking up dirt",
    "charge": "the money you pay for something",
    "order": "a request for food or goods; also a command",
    "love": "a strong feeling of liking someone or something",
    "excuse": "a reason you give for a mistake; also to forgive",
    "driving": "the act of controlling a car",
    "flying": "the act of traveling by plane",
    "saving": "money that you keep and do not spend",
    "wage": "money paid for work, usually each week",
    "manage": "to be in charge of people or work",
    "promote": "to give someone a higher job; also to help something grow",
    "educate": "to teach someone",
    "teach": "to help someone learn",
    "crawl": "to move slowly on hands and knees or close to the ground",
    "obtain": "to get something",
    "seize": "to take hold of something quickly",
    "alter": "to change something",
    "amend": "to change a text or law to make it better",
    "boost": "to increase or improve something",
    "diminish": "to become or make smaller",
    "weaken": "to make something less strong",
    "compose": "to make up; also to write music",
    "cultivate": "to grow plants, or to develop a skill",
    "reproduce": "to make a copy of something",
    "detect": "to notice or discover something",
    "smell": "to notice an odor with your nose",
    "admit": "to say that something is true",
    "advertise": "to tell people about a product so they will buy it",
    "approve": "to say that something is good or allowed",
    "relate": "to tell a story; also to be connected",
    "represent": "to speak or act for someone else",
    "summarize": "to give the main points in a short form",
    "bless": "to ask God to protect or help someone",
    "dub": "to give someone a nickname; also to add a new voice to a film",
    "count": "to find the number of things",
    "locate": "to find where someone or something is",
    "measure": "to find the size, length, or amount of something",
    "solve": "to find the answer to a problem",
    "anticipate": "to expect something and prepare for it",
    "prioritize": "to decide what is most important and do it first",
    "verify": "to check that something is true",
    "miss": "to feel sad because someone is not there; also to fail to catch or hit",
    "regret": "to feel sorry about something",
    "satisfy": "to make someone pleased, or to be enough",
    "suffer": "to feel pain or difficulty",
    "cheer": "to shout with happiness or support",
    "disappoint": "to make someone unhappy because hopes were not met",
    "haunt": "to keep coming back to someone's mind; also said of ghosts",
    "indulge": "to allow yourself to enjoy something",
    "tempt": "to make someone want to do or have something",
    "condemn": "to say strongly that something is wrong",
    "inhibit": "to make an action slower or less likely",
    "punch": "to hit someone with a closed hand",
    "conduct": "to organize and carry out an activity",
    "govern": "to rule a country or control something",
    "join": "to become a member of a group",
    "obey": "to do what you are told",
    "sponsor": "to give money to support an event or person",
    "empower": "to give someone more power or confidence",
    "entitle": "to give someone a right to have or do something",
    "scratch": "to rub or cut a surface with something sharp",
    "overcome": "to succeed in dealing with a problem",
    "incur": "to cause yourself to have something bad, such as a cost",
    "convinced": "sure that something is true",
    "describe": "to say what someone or something is like",
    "inform": "to tell someone about something",
    "interpret": "to explain the meaning of something",
    "mention": "to speak about someone or something briefly",
    "compare": "to look at how things are the same or different",
    "estimate": "to guess an amount or size",
    "evaluate": "to judge how good or useful something is",
    "awareness": "knowledge or understanding of something",
    "evaluation": "a judgment of how good something is",
    "regulate": "to control something with rules",
    "defend": "to protect someone or something from attack",
    "destroy": "to damage something so badly that it cannot be used",
    "injure": "to hurt a person or animal",
    "mask": "a covering for the face",
    "decoration": "something used to make a place look nicer",
    "elevator": "a machine that carries people up and down in a building",
    "addiction": "a strong need to keep doing or taking something harmful",
    "disability": "a physical or mental condition that makes some activities harder",
    "pregnancy": "the time when a woman is going to have a baby",
    "immunity": "the body's ability to fight disease",
    "injection": "the act of putting medicine into the body with a needle",
    "medication": "medicine used to treat illness",
    "remedy": "something that cures a problem or illness",
    "well-being": "the state of being healthy and happy",
    "aircraft": "a vehicle that can fly, such as a plane",
    "airport": "a place where planes take off and land",
    "departure": "the act of leaving a place",
    "foreign": "from another country",
    "guide": "a person or book that shows the way or gives information",
    "helicopter": "an aircraft that flies with turning blades on top",
    "highway": "a large main road",
    "journey": "a trip from one place to another",
    "kilometer": "a unit of length equal to 1000 meters",
    "mile": "a unit of length equal to about 1.6 kilometers",
    "motorcycle": "a motor vehicle with two wheels",
    "north": "the direction to the left when you face the rising sun",
    "finding": "a fact or result that someone discovers",
    "plot": "the story of a book, film, or play",
    "standard": "a level of quality that people accept as normal",
    "advantage": "something that helps you succeed",
    "fund": "money collected or saved for a purpose",
    "commerce": "the buying and selling of goods",
    "publishing": "the business of producing books or magazines",
    "voting": "the act of choosing someone or something by vote",
    "romance": "a love relationship; also a love story",
    "gaze": "a long steady look",
    "solely": "only; not involving anyone or anything else",
    "sole": "only one; also the bottom of a shoe",
    "executive": "a person with an important job in a company",
    "unit": "one person or thing in a group; also a measure",
    "growth": "the process of becoming bigger or more developed",
    "news": "information about recent events",
    "ethic": "a belief about what is right and wrong",
    "identity": "who a person is",
    "request": "an act of asking for something",
    "policy": "a plan or rule for how to do something",
    "vote": "a choice made by marking a paper or raising a hand",
    "lawsuit": "a case taken to a court of law",
    "terms": "the conditions of an agreement",
    "consumption": "the act of using or buying goods",
    "legislature": "the group of people who make laws",
    "propaganda": "information spread to support a cause or idea",
    "formerly": "in the past",
    "resilience": "the ability to recover quickly after trouble",
    "partly": "not completely; in some ways",
    "mostly": "mainly; almost all",
    "married": "having a husband or wife",
    "relative": "a person in your family",
    "sympathy": "the feeling of understanding and caring when someone is sad",
    "variety": "many different kinds of things",
    "angle": "the space between two lines that meet",
    "associate": "to connect one person or thing with another",
    "high": "tall, or far above the ground",
    "round": "shaped like a circle",
    "sophisticated": "having a lot of experience and knowledge of the world",
    "lately": "recently",
    "prior": "happening or existing before something else",
    "serial": "happening one after another in a series",
    "northern": "in or of the north",
    "southern": "in or of the south",
    "frankly": "in an honest and direct way",
    "constitutional": "relating to the constitution of a country",
    "associated": "connected with something else",
    "homeless": "having no home",
    "negotiate": "to discuss something in order to reach an agreement",
    "bear": "a large wild animal; also to carry or accept something difficult",
    "senior": "older, or higher in position",
    "transport": "to move people or goods from one place to another",
    "relieved": "feeling happy because worry or pain has gone",
    "lucky": "having good luck",
    "extra": "more than the usual amount",
    "hence": "for this reason",
    "bound": "tied, or certain to do something",
    "included": "contained as part of something",
    "certainly": "without doubt",
    "western": "in or of the west",
    "marry": "to become someone's husband or wife",
    "help": "to make something easier for someone",
    "tablet": "a small computer with a touch screen; also a pill",
    "post": "mail; also a job or an upright pole",
    "group": "a number of people or things together",
    "rail": "a metal bar that trains run on",
    "practice": "doing something many times to get better; also a habit",
    "chance": "a possibility, or an opportunity",
}

EXAMPLE_FIXES = {
    "litter": "Please do not leave litter in the park.",
    "cheek": "The baby has red cheeks.",
    "distance": "The station is a short distance from here.",
    "passenger": "The passenger asked the driver to stop.",
    "taxi": "We took a taxi to the airport.",
    "tour": "They went on a tour of the old city.",
    "fare": "The bus fare is two dollars.",
    "harbour": "The boats stayed in the harbour during the storm.",
    "transit": "The goods are still in transit.",
    "pathway": "We followed the pathway through the garden.",
    "brand": "This brand of tea is very popular.",
    "coin": "He put a coin in the machine.",
    "trade": "The two countries want more trade.",
    "toll": "You must pay a toll to use this bridge.",
    "project": "Our team finished the project on time.",
    "schedule": "The train schedule is on the wall.",
    "task": "Cleaning the kitchen is my task today.",
    "writer": "She is a famous writer.",
    "kid": "The kid is playing in the yard.",
    "lecture": "The lecture starts at ten.",
    "invite": "I want to invite you to dinner.",
    "score": "Our team scored two goals.",
    "map": "Look at the map before we leave.",
    "ink": "The printer is out of ink.",
    "list": "Please write a list of things to buy.",
    "close": "Please close the door.",
    "ash": "There is ash in the fireplace.",
    "dog": "The dog barked all night.",
    "cow": "The cow is eating grass.",
    "phone": "My phone is ringing.",
    "internet": "I found the answer on the internet.",
    "airline": "Which airline are you flying with?",
    "flight": "Our flight leaves at noon.",
    "east": "The sun rises in the east.",
    "suite": "We booked a suite at the hotel.",
    "ward": "The nurse took him to the hospital ward.",
    "vaccination": "The child got a vaccination at the clinic.",
    "song": "This song is easy to sing.",
    "collect": "I collect old stamps.",
    "hail": "We hailed a taxi in the rain.",
    "pretend": "The children pretend to be doctors.",
    "join": "Would you like to join our team?",
    "advertise": "They advertise the new phone on TV.",
    "entitle": "This ticket entitles you to a free drink.",
    "judge": "The judge listened to both sides.",
    "reform": "The school needs reform.",
    "circuit": "The circuit is broken, so the light will not work.",
    "blast": "The blast broke several windows.",
    "spy": "The spy sent a secret message.",
    "bicycle": "I ride my bicycle to school.",
    "boat": "We crossed the lake in a small boat.",
    "border": "They live near the border.",
    "visa": "You need a visa to enter the country.",
    "tip": "We left a tip for the waiter.",
    "fear": "She has a fear of flying.",
    "farm": "They grow corn on the farm.",
    "flame": "The flame from the candle was small.",
    "mask": "Wear a mask if you feel sick.",
    "elevator": "Take the elevator to the fifth floor.",
    "airport": "We arrived at the airport early.",
    "finding": "The finding of the study was surprising.",
    "plot": "The plot of the movie was exciting.",
    "standard": "The hotel has a high standard of service.",
    "advantage": "Good English is an advantage at work.",
    "fund": "The school started a fund for new books.",
    "romance": "Their romance began in college.",
    "gaze": "She felt his gaze from across the room.",
    "solely": "The mistake was not solely my fault.",
    "downtown": "We walked downtown after lunch.",
    "here": "Please come here.",
    "down": "Please sit down.",
    "overseas": "She works overseas.",
    "mostly": "The class is mostly students from abroad.",
    "partly": "The window was partly open.",
    "thirteen": "She is thirteen years old.",
    "yeah": "Yeah, I can help you.",
    "vote": "Every citizen can vote.",
    "news": "Did you hear the news?",
    "policy": "The company has a new policy.",
    "request": "They accepted our request.",
    "married": "They have been married for ten years.",
    "relative": "A relative came to visit us.",
    "angle": "The two lines meet at a right angle.",
    "high": "The mountain is very high.",
    "round": "The table is round.",
    "lately": "I have been busy lately.",
    "prior": "Please tell me prior to the meeting.",
    "northern": "They live in northern China.",
    "southern": "The southern city is warm in winter.",
    "frankly": "Frankly, I do not agree.",
    "homeless": "The shelter helps homeless people.",
    "negotiate": "The two sides will negotiate tomorrow.",
    "bear": "We saw a bear in the forest.",
    "marry": "They plan to marry next year.",
    "help": "Can you help me with this bag?",
    "transport": "Trucks transport food to the city.",
    "tomorrow": "See you tomorrow.",
    "tonight": "We are staying home tonight.",
    "nowadays": "Nowadays many people shop online.",
    "tired": "I'm tired.",
    "spoon": "Please pass me a spoon.",
    "study": "She needs a quiet place to study.",
    "tablet": "I read the news on my tablet.",
    "post": "I got a letter in the post.",
    "group": "A group of students waited outside.",
    "rail": "The train stayed on the rail.",
    "practice": "Practice English every day.",
    "chance": "This is a good chance to learn.",
    "read": "I like to read before bed.",
    "lead": "She will lead the team this year.",
    "live": "They live near the school.",
    "wind": "The wind is strong today.",
    "use": "Can I use your pen?",
    "wound": "The nurse cleaned the wound.",
    "record": "Please keep a record of the costs.",
    "perfect": "The weather was perfect for a picnic.",
    "last1": "This is the last bus tonight.",
    "second1": "Wait a second, please.",
    "lie2": "Don't lie to me.",
}

IRREGULAR = {
    "be": ("is", "was", "being"),
    "go": ("goes", "went", "going"),
    "do": ("does", "did", "doing"),
    "have": ("has", "had", "having"),
    "make": ("makes", "made", "making"),
    "take": ("takes", "took", "taking"),
    "come": ("comes", "came", "coming"),
    "see": ("sees", "saw", "seeing"),
    "get": ("gets", "got", "getting"),
    "give": ("gives", "gave", "giving"),
    "find": ("finds", "found", "finding"),
    "think": ("thinks", "thought", "thinking"),
    "say": ("says", "said", "saying"),
    "tell": ("tells", "told", "telling"),
    "know": ("knows", "knew", "knowing"),
    "leave": ("leaves", "left", "leaving"),
    "feel": ("feels", "felt", "feeling"),
    "keep": ("keeps", "kept", "keeping"),
    "hold": ("holds", "held", "holding"),
    "bring": ("brings", "brought", "bringing"),
    "begin": ("begins", "began", "beginning"),
    "write": ("writes", "wrote", "writing"),
    "sit": ("sits", "sat", "sitting"),
    "stand": ("stands", "stood", "standing"),
    "lose": ("loses", "lost", "losing"),
    "pay": ("pays", "paid", "paying"),
    "meet": ("meets", "met", "meeting"),
    "run": ("runs", "ran", "running"),
    "read": ("reads", "read", "reading"),
    "grow": ("grows", "grew", "growing"),
    "draw": ("draws", "drew", "drawing"),
    "break": ("breaks", "broke", "breaking"),
    "speak": ("speaks", "spoke", "speaking"),
    "spend": ("spends", "spent", "spending"),
    "buy": ("buys", "bought", "buying"),
    "send": ("sends", "sent", "sending"),
    "build": ("builds", "built", "building"),
    "fall": ("falls", "fell", "falling"),
    "cut": ("cuts", "cut", "cutting"),
    "sell": ("sells", "sold", "selling"),
    "choose": ("chooses", "chose", "choosing"),
    "drive": ("drives", "drove", "driving"),
    "eat": ("eats", "ate", "eating"),
    "drink": ("drinks", "drank", "drinking"),
    "sleep": ("sleeps", "slept", "sleeping"),
    "win": ("wins", "won", "winning"),
    "teach": ("teaches", "taught", "teaching"),
    "catch": ("catches", "caught", "catching"),
    "wear": ("wears", "wore", "wearing"),
    "understand": ("understands", "understood", "understanding"),
    "hear": ("hears", "heard", "hearing"),
    "sing": ("sings", "sang", "singing"),
    "swim": ("swims", "swam", "swimming"),
    "fly": ("flies", "flew", "flying"),
    "hide": ("hides", "hid", "hiding"),
    "forget": ("forgets", "forgot", "forgetting"),
    "forgive": ("forgives", "forgave", "forgiving"),
    "freeze": ("freezes", "froze", "freezing"),
    "steal": ("steals", "stole", "stealing"),
    "throw": ("throws", "threw", "throwing"),
    "wake": ("wakes", "woke", "waking"),
    "lie": ("lies", "lay", "lying"),
    "lay": ("lays", "laid", "laying"),
    "rise": ("rises", "rose", "rising"),
    "shake": ("shakes", "shook", "shaking"),
    "shine": ("shines", "shone", "shining"),
    "shoot": ("shoots", "shot", "shooting"),
    "shut": ("shuts", "shut", "shutting"),
    "sink": ("sinks", "sank", "sinking"),
    "strike": ("strikes", "struck", "striking"),
    "swear": ("swears", "swore", "swearing"),
    "sweep": ("sweeps", "swept", "sweeping"),
    "tear": ("tears", "tore", "tearing"),
    "blow": ("blows", "blew", "blowing"),
    "bite": ("bites", "bit", "biting"),
    "bleed": ("bleeds", "bled", "bleeding"),
    "feed": ("feeds", "fed", "feeding"),
    "fight": ("fights", "fought", "fighting"),
    "hang": ("hangs", "hung", "hanging"),
    "lead": ("leads", "led", "leading"),
    "lend": ("lends", "lent", "lending"),
    "light": ("lights", "lit", "lighting"),
    "mean": ("means", "meant", "meaning"),
    "ride": ("rides", "rode", "riding"),
    "ring": ("rings", "rang", "ringing"),
    "seek": ("seeks", "sought", "seeking"),
    "stick": ("sticks", "stuck", "sticking"),
    "sting": ("stings", "stung", "stinging"),
    "swing": ("swings", "swung", "swinging"),
    "wind": ("winds", "wound", "winding"),
    "deal": ("deals", "dealt", "dealing"),
    "dig": ("digs", "dug", "digging"),
    "bend": ("bends", "bent", "bending"),
    "bet": ("bets", "bet", "betting"),
    "burst": ("bursts", "burst", "bursting"),
    "cost": ("costs", "cost", "costing"),
    "hit": ("hits", "hit", "hitting"),
    "hurt": ("hurts", "hurt", "hurting"),
    "let": ("lets", "let", "letting"),
    "put": ("puts", "put", "putting"),
    "quit": ("quits", "quit", "quitting"),
    "set": ("sets", "set", "setting"),
    "spread": ("spreads", "spread", "spreading"),
}

UNCOUNTABLE = {
    "advice", "air", "anger", "ash", "bread", "butter", "cheese", "coffee",
    "education", "electricity", "equipment", "evidence", "furniture", "gold",
    "happiness", "health", "homework", "information", "ink", "knowledge",
    "luggage", "milk", "money", "music", "news", "oil", "paper", "peace",
    "pollution", "progress", "rain", "research", "rice", "salt", "sand",
    "silver", "smoke", "snow", "software", "sugar", "tea", "traffic",
    "transport", "travel", "water", "weather", "work", "wool", "rice",
    "furniture", "jewelry", "mail", "meat", "pasta", "permission", "fun",
    "help", "luck", "love", "hate", "fear", "hope", "time", "space",
}

SCENE_NOUN = {
    "吃": "We had {w} for dinner.",
    "喝": "She poured some {w} into a glass.",
    "洗漱卫生": "I keep the {w} in the bathroom.",
    "睡与休息": "The {w} helped me sleep better.",
    "穿衣外貌": "She bought a new {w} yesterday.",
    "家与家务": "The {w} is in the kitchen.",
    "身体部位": "The doctor looked at the {w}.",
    "生病受伤": "The doctor asked about the {w}.",
    "健康就医": "The nurse explained the {w}.",
    "出行": "Please check the {w} before we leave.",
    "交通工具": "We waited for the {w} at the station.",
    "购物金钱": "The {w} was more expensive than I thought.",
    "工作场所": "Please put the {w} on my desk.",
    "职业身份": "The {w} arrived early this morning.",
    "学习教育": "The teacher wrote the {w} on the board.",
    "家庭": "The {w} is important to our family.",
    "人际关系": "A good {w} is important in life.",
    "心情情绪": "I could see the {w} on her face.",
    "性格态度": "People noticed his {w} at once.",
    "时间天气": "The {w} changed after lunch.",
    "运动比赛": "The {w} started at three o'clock.",
    "影视音乐": "We enjoyed the {w} last night.",
    "艺术爱好": "The {w} was the best part of the trip.",
    "城市公共": "The {w} is near the city center.",
    "人物角色": "The {w} spoke to the crowd.",
    "日常物品": "I left the {w} on the table.",
    "事物": "This {w} is easy to understand.",
    "部分组成": "Look at this {w} of the picture.",
    "过程": "The {w} took two hours.",
    "变化": "The {w} surprised everyone.",
    "说话": "I heard the {w} from the next room.",
    "交流": "The {w} helped us understand each other.",
    "思考": "That {w} stayed in my mind all day.",
    "判断": "We need a clear {w} before we decide.",
    "社会": "The {w} affects many people.",
    "法律": "The {w} was discussed in court.",
    "安全": "The {w} made everyone careful.",
    "冲突": "The {w} lasted for several days.",
    "动物": "The {w} ran across the field.",
    "自然地理": "We saw the {w} from the hill.",
    "物质环境": "The {w} can be dangerous if you are not careful.",
    "科技网络": "I use the {w} every day.",
}

NOUN_TEMPLATES = [
    "The {w} is on the table.",
    "We talked about the {w} after dinner.",
    "She pointed to the {w} and smiled.",
    "Please put the {w} back when you finish.",
    "This {w} is useful at home.",
    "We learned about the {w} in class.",
]
UNCOUNT_TEMPLATES = [
    "We need more {w} today.",
    "There is not enough {w} left.",
    "She asked for some {w}.",
    "The {w} is important here.",
]
SENSE_FIXES = {
    "designer": ("a person who plans how something will look", "The designer showed us the new logo."),
    "gender": ("whether someone is male, female, or another identity", "Please write your name and gender on the form."),
    "sexuality": ("a person's sexual feelings and identity", "She talked openly about her sexuality."),
    "mood": ("the way you feel at a particular time", "She is in a good mood today."),
    "sympathetic": ("showing that you understand someone's feelings", "The nurse was sympathetic."),
    "stunning": ("extremely beautiful or surprising", "The view from the hill was stunning."),
    "club": ("a group of people who meet to share an interest", "He joined a chess club."),
    "vacation": ("a time when you stop work and travel or rest", "We are going on vacation next week."),
    "capital": ("the main city of a country; also money used to start a business", "Paris is the capital of France."),
    "opponent": ("a person you compete or argue against", "She shook hands with her opponent."),
    "flying": ("traveling through the air, especially by plane", "Flying makes her nervous."),
    "generation": ("all the people born around the same time", "My parents' generation grew up without the internet."),
    "file": ("a set of papers or computer information kept together", "Please save the file on your computer."),
    "service": ("help that a business or person gives you", "The service at the restaurant was excellent."),
    "promotion": ("a move to a higher job; also an effort to sell something", "She got a promotion last month."),
    "client": ("a person who pays a business or professional for help", "The lawyer met her client at ten."),
    "discount": ("a lower price than usual", "Students get a discount on tickets."),
    "dividend": ("money a company pays to its shareholders", "The company paid a dividend this year."),
    "rental": ("something you pay to use for a time, such as a car or apartment", "The car rental was fifty dollars a day."),
    "delivery": ("the act of bringing goods to someone", "The delivery arrived before noon."),
    "account": ("a record of money at a bank; also an explanation of events", "I checked my bank account."),
    "duty": ("something you must do because it is your job or responsibility", "It is the guard's duty to lock the door."),
    "start-up": ("a new company, often a small one", "She works at a tech start-up."),
    "traveler": ("a person who is going from one place to another", "The traveler showed his passport."),
    "objective": ("a goal you are trying to reach", "Our objective is to finish by Friday."),
    "invest": ("to put money or time into something so it will grow", "They invest in small companies."),
    "expensive": ("costing a lot of money", "This restaurant is expensive."),
    "reservation": ("an arrangement to keep a seat, room, or ticket", "I made a reservation for dinner."),
    "palm": ("the inside of the hand", "She rested her chin on her palm."),
    "parent": ("a father or mother", "Every parent worries about their child."),
    "century": ("a period of 100 years", "This building is more than a century old."),
    "joy": ("a feeling of great happiness", "The children shouted with joy."),
    "revise": ("to change something in order to improve it", "Please revise the report before Friday."),
    "economic": ("related to money, business, or the economy", "The country has economic problems."),
    "price": ("the amount of money you pay for something", "The price of bread went up."),
    "test": ("a set of questions or a check to see how good something is", "We have a math test tomorrow."),
    "sympathetic": ("showing that you understand someone's feelings", "The nurse was sympathetic."),
}

VERB_FRAMES = [
    "They decided to {w} soon.",
    "She learned how to {w}.",
    "We need to {w} today.",
    "He wants to {w} this week.",
]
ADJ_FRAMES = [
    "She was {w}.",
    "That was {w}.",
    "The news made her {w}.",
    "Everyone agreed it was {w}.",
]
ADV_FRAMES = [
    "She spoke {w}.",
    "He answered {w}.",
    "They finished {w}.",
    "Please listen {w}.",
]
NOUN_FRAMES = [
    "I heard about the {w} this morning.",
    "We talked about the {w} after class.",
    "The {w} is important in this situation.",
    "She asked a question about the {w}.",
]
PERSON_FRAMES = [
    "The {w} helped me yesterday.",
    "I spoke to the {w} this morning.",
    "The {w} answered my question.",
    "We waited for the {w}.",
]
UNCOUNT_FRAMES = [
    "We need more {w}.",
    "There is not much {w} left.",
    "She asked for some {w}.",
    "I learned a lot about {w}.",
]


def headword(word: str) -> str:
    return re.sub(r"\d+$", "", word or "")


def load_curated() -> dict[str, tuple[str, str]]:
    if str(AGENT_TOOLS) not in sys.path:
        sys.path.insert(0, str(AGENT_TOOLS))
    try:
        from curated_simple import CURATED
        from curated_simple_extra import EXTRA
        from curated_fallbacks import FALLBACKS
        from natural_rest import REST
    except ImportError:
        REST = {}
        try:
            from curated_simple import CURATED
            from curated_simple_extra import EXTRA
            from curated_fallbacks import FALLBACKS
        except ImportError:
            return {}
    merged = {}
    merged.update(CURATED)
    merged.update(EXTRA)
    merged.update(FALLBACKS)
    merged.update(REST)
    return merged


def load_rewrites() -> dict[str, tuple[str, str, str]]:
    if str(AGENT_TOOLS) not in sys.path:
        sys.path.insert(0, str(AGENT_TOOLS))
    try:
        from card_rewrites import REWRITES
    except ImportError:
        return {}
    return REWRITES


def load_pos() -> dict[str, str]:
    if not POS_SRC.exists():
        return {}
    data = json.loads(POS_SRC.read_text(encoding="utf-8"))
    return {item["word"].lower(): item.get("pos", "") for item in data.get("items", [])}


def article(word: str) -> str:
    return "an" if word[:1].lower() in "aeiou" else "a"


def verb_forms(word: str) -> tuple[str, str, str]:
    key = word.lower()
    if key in IRREGULAR:
        return IRREGULAR[key]
    if key.endswith("y") and len(key) > 1 and key[-2] not in "aeiou":
        third = key[:-1] + "ies"
    elif key.endswith(("s", "sh", "ch", "x", "o")):
        third = key + "es"
    else:
        third = key + "s"
    if key.endswith("e"):
        past = key + "d"
        ing = key[:-1] + "ing"
    elif key.endswith("y") and len(key) > 1 and key[-2] not in "aeiou":
        past = key[:-1] + "ied"
        ing = key + "ing"
    else:
        past = key + "ed"
        ing = key + "ing"
    return third, past, ing


def weak_example(example: str, word: str) -> bool:
    ex = (example or "").strip()
    shown = headword(word).lower()
    if not ex:
        return True
    if ex.startswith("I need a") or ex.startswith("I need an"):
        return True
    if "this for me?" in ex:
        return True
    if re.match(r"^This is (a |an )?" + re.escape(shown) + r"\.?$", ex, re.I):
        return True
    if ex.startswith("I talked with my "):
        return True
    if ex.endswith(" example.") or ex.endswith(" now.") or ex.startswith("They arrived "):
        return True
    if ex.startswith("This ") and ex.endswith(" is important."):
        return True
    if ex.startswith("I saw ") or " is here." in ex:
        return True
    if len(ex.split()) < 3:
        return True
    if any(bad in ex.lower() for bad in ("playboy", "flying visit", "botany", "reagent", "barbwire")):
        return True
    low = ex.lower()
    stem = shown[:-1] if shown.endswith("e") else shown
    if shown not in low and stem not in low and shown.replace("-", " ") not in low:
        third, past, ing = verb_forms(shown.split()[-1] if " " in shown else shown)
        if third not in low and past not in low and ing not in low and (shown + "s") not in low:
            return True
    return False


def meaning_needs_fix(word: str, meaning: str) -> bool:
    if word in MEANING_FIXES or headword(word) in MEANING_FIXES:
        return True
    m = (meaning or "").strip()
    ml = m.lower()
    if not m:
        return True
    if re.search(r"\b(genus|taxonomy|phoneme|tcp/ip|carpal|impudently|close quarters|prehistoric)\b", ml):
        return True
    if ml.startswith(("a make ", "a travel", "a ride ", "a lie ", "a send ", "a provide ", "a search ", "a register ", "a serve ", "a give ", "a be ", "an assign", "an append", "an engage", "a cause ", "a determine ", "a convert ", "a prepare ", "an express ", "a look at ", "a transactions", "a persons ", "an information ")):
        return True
    if "an person" in ml or "small area of ground" in ml or "derived from latin" in ml or "distinctive flag" in ml or "after deuce" in ml or "new sole" in ml:
        return True
    if ml in {"a strew.", "a make up.", "ring slowly.", "a travel slowly.", "a secretly shelter.", "a speak impudently to."}:
        return True
    if "moo-cow" in ml or "stairway between" in ml or "hose that carries" in ml or "young goat" in ml:
        return True
    if any(bad in ml for bad in (
        "plots or intrigues", "verb inflection", "sympathetic nervous",
        "minor suit", "legally void", "a that part", "an of or relating",
        "genetically related organisms", "alphabetic characters",
    )):
        return True
    if len(m.split()) > 22:
        return True
    return False


def pick(templates: list[str], word: str) -> str:
    return templates[sum(ord(ch) for ch in word) % len(templates)]


def is_person(meaning: str, zh: str) -> bool:
    text = (meaning or "").lower()
    gloss = zh or ""
    if text.startswith(("a person", "someone", "a man", "a woman", "a child")):
        return True
    if gloss in {"器官", "太阳", "波浪"}:
        return False
    return any(gloss.endswith(end) for end in ("人", "者", "员", "师", "家", "手"))


def generate_example(word: str, pos: str, scene: str, meaning: str, zh: str = "") -> str:
    shown = headword(word)
    key = shown.lower()
    pos = (pos or "").lower()
    meaning_l = (meaning or "").lower()
    if not pos:
        if meaning_l.startswith("to "):
            pos = "v"
        elif shown.endswith("ly"):
            pos = "adv"
        elif meaning_l.startswith(("used ", "a ", "an ", "the ", "someone", "a person")):
            pos = "n"
        else:
            pos = "n"

    base = shown.split()[-1] if " " in shown else shown
    third, past, ing = verb_forms(base)
    art = article(shown)
    if pos.startswith("v"):
        return pick(VERB_FRAMES, shown).format(w=shown, third=third, past=past, ing=ing)
    if pos.startswith("adj"):
        return pick(ADJ_FRAMES, shown).format(w=shown, art=art)
    if pos.startswith("adv"):
        return pick(ADV_FRAMES, shown).format(w=shown)
    if pos.startswith(("prep", "conj", "pron", "det")):
        return f"You will hear {shown} in everyday speech."
    if is_person(meaning, zh):
        text = pick(PERSON_FRAMES, shown).format(w=shown)
        if text.startswith("A ") and shown[:1].lower() in "aeiou":
            text = text.replace("A ", "An ", 1)
        return text
    if key in UNCOUNTABLE:
        return pick(UNCOUNT_FRAMES, shown).format(w=shown)
    return pick(NOUN_FRAMES, shown).format(w=shown)


def simplify_meaning(meaning: str) -> str:
    text = (meaning or "").strip()
    if not text:
        return text
    text = re.sub(r"\s+", " ", text)
    if text.endswith("."):
        text = text[:-1]
    if len(text.split()) > 18:
        text = " ".join(text.split()[:16])
    return text


def apply_card_fixes(scenes: dict[str, list]) -> dict[str, int]:
    for word, (sense, sample) in SENSE_FIXES.items():
        MEANING_FIXES[word] = sense
        EXAMPLE_FIXES[word] = sample
    curated = load_curated()
    rewrites = load_rewrites()
    pos_map = load_pos()
    stats = {"meaning": 0, "example": 0, "curated": 0, "rewrite": 0}

    for scene, rows in scenes.items():
        for row in rows:
            word = row[0]
            shown = headword(word)
            key = word if word in curated else shown if shown in curated else word.lower()
            meaning = row[3] if len(row) > 4 else row[2]
            example = row[4] if len(row) > 4 else row[3]
            pos = pos_map.get(word.lower()) or pos_map.get(shown.lower()) or ""

            new_meaning = meaning
            new_example = example
            meaning_fixed = False

            used_curated = False
            if key in curated:
                new_meaning = curated[key][0]
                new_example = curated[key][1]
                stats["curated"] += 1
                meaning_fixed = True
                used_curated = True

            if word in MEANING_FIXES:
                new_meaning = MEANING_FIXES[word]
                meaning_fixed = True
            elif shown in MEANING_FIXES:
                new_meaning = MEANING_FIXES[shown]
                meaning_fixed = True
            elif meaning_needs_fix(word, new_meaning) and key in curated:
                new_meaning = curated[key][0]
                meaning_fixed = True
            elif meaning_needs_fix(word, new_meaning):
                new_meaning = simplify_meaning(new_meaning)

            if word in EXAMPLE_FIXES:
                new_example = EXAMPLE_FIXES[word]
            elif shown in EXAMPLE_FIXES:
                new_example = EXAMPLE_FIXES[shown]
            elif (not used_curated) and weak_example(new_example, word) and not new_example:
                gloss = row[2] if len(row) > 4 else ""
                new_example = generate_example(word, pos, scene, new_meaning, gloss)

            rewrite = rewrites.get(word) or rewrites.get(shown) or rewrites.get(word.lower())
            if rewrite:
                new_meaning, new_example = rewrite[0], rewrite[1]
                stats["rewrite"] += 1

            if new_meaning.endswith("."):
                new_meaning = new_meaning[:-1]

            if new_meaning != meaning:
                stats["meaning"] += 1
            if new_example != example:
                stats["example"] += 1

            if len(row) > 4:
                row[3] = new_meaning
                row[4] = new_example
            else:
                row[2] = new_meaning
                row[3] = new_example

    return stats
