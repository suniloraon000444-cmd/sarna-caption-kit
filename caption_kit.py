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
    "dhumkuria": {
        "title": "धुमकुड़िया क्या थी?",
        "story": "धुमकुड़िया गाँव के युवाओं की पाठशाला थी, जहाँ बुज़ुर्ग कहानियों, गीतों और काम के ज़रिए जीवन की सीख देते थे। आज यह परंपरा कई गाँवों में बंद हो रही है।",
        "question": "आपके गाँव में धुमकुड़िया / गितिओड़ा अब भी चलता है, या बंद हो गया?",
        "tags": ["Dhumkuria", "SarnaDharma", "JaiSarna", "AdivasiCulture", "Jharkhand"],
    },
    "hadiya": {
        "title": "हड़िया क्यों चढ़ाई जाती है?",
        "story": "पूजा में हड़िया का अर्पण नशे के लिए नहीं, धरती माँ और पूर्वजों के प्रति कृतज्ञता का प्रतीक है। चावल से बनी यह पारंपरिक पेय-भेंट प्रकृति की देन को लौटाने का भाव है।",
        "question": "आपके गाँव में पूजा में अर्पण की कौन-सी परंपरा है?",
        "tags": ["Hadiya", "SarnaPuja", "SarnaDharma", "JaiSarna", "AdivasiCulture"],
    },
    "sarna-code": {
        "title": "सरना कोड क्यों चाहिए?",
        "story": "2011 की जनगणना में करीब पचास लाख लोगों ने अपना धर्म सरना लिखा, फिर भी जनगणना में सरना का अलग कोड नहीं है। 2020 में झारखंड विधानसभा ने अलग कोड का प्रस्ताव पारित किया था।",
        "question": "क्या सरना धर्म को अपना अलग कोड मिलना चाहिए?",
        "tags": ["SarnaCode", "SarnaDharma", "JaiSarna", "AdivasiCulture", "Jharkhand"],
    },
    "parha": {
        "title": "पढ़ा व्यवस्था क्या है?",
        "story": "पढ़ा व्यवस्था आदिवासी गाँवों की अपनी स्वशासन परंपरा है, जहाँ मुंडा, पाहन और मांझी मिलकर गाँव के फैसले और परंपराएँ संभालते हैं।",
        "question": "आपके गाँव में पढ़ा व्यवस्था में सबसे बड़ी ज़िम्मेदारी किसकी होती है — मुंडा, पाहन या मांझी?",
        "tags": ["ParhaVyavastha", "SarnaDharma", "JaiSarna", "AdivasiCulture", "Jharkhand"],
    },
    "naam-alag": {
        "title": "एक जैसी परंपरा, फिर इतने नाम क्यों?",
        "story": "कहीं सरना, कहीं जाहेर थान, कहीं देसाउली, कहीं ग्राम थान — नाम समुदाय के हिसाब से अलग हैं, लेकिन प्रकृति, जल-जंगल-जमीन और पूर्वजों के प्रति श्रद्धा एक है।",
        "question": "आपके गाँव में पवित्र स्थान को किस नाम से बुलाते हैं?",
        "tags": ["SarnaDharma", "JaherThan", "JaiSarna", "AdivasiCulture", "Jharkhand"],
    },
}

HOOK = "जल, जंगल, जमीन — यही हमारी पहचान है। 🌿"
AI_NOTE = "नोट: यह वीडियो AI से बनाया गया है।"


NAGPURI_HOOK = "जल, जंगल, जमीन — हामर पहचान हेके। 🌿"


def make_caption(topic_key, question=None, ai_note=True, nagpuri=False):
    topic = TOPICS[topic_key]
    lines = [NAGPURI_HOOK if nagpuri else HOOK, topic["title"], topic["story"],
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
    parser.add_argument("--nagpuri", action="store_true", help="Nagpuri/Sadri touch in the hook")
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
        print(make_caption(args.topic, args.question, not args.no_ai_note, args.nagpuri))
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
