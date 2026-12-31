#!/usr/bin/env python3
"""Sarna Caption Kit: Hindi captions for Sarna / Adivasi culture reels."""

import argparse
import re
import sys

TOPICS = {
    "sarhul": {
        "title": "सरहुल: प्रकृति का नववर्ष",
        "story": "जब साल के पेड़ों पर नए फूल खिलते हैं, तब सरना समाज सरहुल मनाता है। यह धरती माँ और प्रकृति के प्रति कृतज्ञता का पर्व है, और यही हमारा नया साल है।",
        "question": "आपके यहाँ इसे क्या कहते हैं — सरहुल, बाहा या खद्दी?",
        "tags": ["Sarhul", "SarnaDharma", "JaiSarna", "AdivasiCulture", "Jharkhand"],
    },
    "pahan": {
        "title": "पाहन कौन होते हैं?",
        "story": "पाहन गाँव की परंपराओं के ज्ञाता और रक्षक होते हैं। सरहुल, करम पूजा से लेकर शादी-ब्याह के रीति-रिवाज तक, वे हर परंपरा को पीढ़ी दर पीढ़ी आगे बढ़ाते हैं।",
        "question": "आपके गाँव में पाहन को किस नाम से बुलाते हैं?",
        "tags": ["Pahan", "SarnaDharma", "JaiSarna", "AdivasiCulture", "Jharkhand"],
    },
    "sarna-sthal": {
        "title": "सरना स्थल क्या है?",
        "story": "सरना स्थल गाँव का पवित्र स्थान है, जहाँ साल के पेड़ों के नीचे धरती माँ और पूर्वजों की पूजा होती है। नाम अलग-अलग हैं — सरना, जाहेर थान, देसाउली, ग्राम थान — लेकिन भावना एक है।",
        "question": "आपके गाँव में इस पवित्र स्थान को क्या कहते हैं?",
        "tags": ["SarnaSthal", "SarnaDharma", "JaiSarna", "AdivasiCulture", "Jharkhand"],
    },
    "karam": {
        "title": "करम पर्व क्या है?",
        "story": "करम पर्व में करम पेड़ की डाल की पूजा होती है और रात भर अखाड़े में गीत-नृत्य चलता है। यह भाई-बहन के प्रेम और प्रकृति से जुड़ाव का पर्व है।",
        "question": "आपके गाँव में करम पर कौन-सा गीत गाया जाता है?",
        "tags": ["KaramParab", "SarnaDharma", "JaiSarna", "AdivasiCulture", "Jharkhand"],
    },
    "kharsawan": {
        "title": "1 जनवरी: जश्न या शोक?",
        "story": "1 जनवरी 1948 को खरसावां में अलग झारखंड राज्य की माँग को लेकर जुटे आदिवासियों पर गोली चली थी। सरकारी आँकड़ा 35 मौतों का है, गाँवों की याद में यह संख्या सैकड़ों में है। इसलिए झारखंड में यह दिन शहीदों की याद का दिन भी है।",
        "question": "आपके गाँव में 1 जनवरी को खरसावां के शहीदों को याद किया जाता है या नहीं?",
        "tags": ["Kharsawan", "JharkhandHistory", "AdivasiCulture", "Jharkhand", "JaiSarna"],
    },
    "jaipal-singh": {
        "title": "मरांग गोमके जयंती",
        "story": "जयपाल सिंह मुंडा 1928 के ओलंपिक में भारतीय हॉकी टीम के कप्तान थे और बाद में आदिवासी अधिकारों की सबसे बुलंद आवाज़ बने। उन्हें मरांग गोमके, यानी महान नेता, कहा जाता है।",
        "question": "क्या आपके स्कूल में जयपाल सिंह मुंडा के बारे में पढ़ाया गया था?",
        "tags": ["JaipalSinghMunda", "MarangGomke", "AdivasiCulture", "Jharkhand", "JaiSarna"],
    },
}

HOOK = "जल, जंगल, जमीन — यही हमारी पहचान है। 🌿"
AI_NOTE = "नोट: यह वीडियो AI से बनाया गया है।"


def make_caption(topic_key, question=None, ai_note=True):
    topic = TOPICS[topic_key]
    lines = [HOOK, topic["title"], topic["story"],
             question or topic["question"]]
    if ai_note:
        lines.append(AI_NOTE)
    lines.append(" ".join("#" + tag for tag in topic["tags"]))
    return "\n".join(lines)


def check_hashtags(text):
    """Return hashtag-like words that are missing their leading '#'."""
    words = re.findall(r"[A-Za-z][A-Za-z0-9_]{2,}", text)
    tagged = set(re.findall(r"#([A-Za-z][A-Za-z0-9_]*)", text))
    return [w for w in words if w not in tagged and re.search(r"[a-z][A-Z]", w)]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="list topics")
    parser.add_argument("--topic", choices=sorted(TOPICS), help="topic key")
    parser.add_argument("--question", help="custom comment question")
    parser.add_argument("--no-ai-note", action="store_true")
    parser.add_argument("--check", help="check a caption for broken hashtags")
    args = parser.parse_args(argv)

    if args.list:
        for key, topic in TOPICS.items():
            print(f"{key:14s} {topic['title']}")
        return 0
    if args.check:
        broken = check_hashtags(args.check)
        if broken:
            print("इन शब्दों से पहले # गायब हो सकता है:", ", ".join(broken))
            return 1
        print("सभी hashtags ठीक लग रहे हैं।")
        return 0
    if args.topic:
        print(make_caption(args.topic, args.question, not args.no_ai_note))
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
