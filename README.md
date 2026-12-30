# Sarna Caption Kit

A free, open-source toolkit for creators making content about the Sarna
religion and Adivasi culture of Jharkhand.

Many small creators in Jharkhand post reels about Sarhul, Karam, the Pahan
tradition and village life, but struggle with captions, hashtags and
comment prompts in Hindi. This kit generates ready-to-post Hindi captions
with a question that invites comments, correct hashtags, and an AI-visual
disclosure line.

## Features

- Hindi caption generator for Sarna / Adivasi culture reels
- Built-in topic bank: Sarhul, Karam, Pahan, Sarna Sthal, Kharsawan,
  Jaipal Singh Munda, Dhumkuria, Hadiya arpan and more
- Comment question included in every caption
- Hashtag checker: warns if any hashtag is missing its `#`
- No dependencies: pure Python 3 standard library

## Usage

```bash
python3 caption_kit.py --list
python3 caption_kit.py --topic sarhul
python3 caption_kit.py --topic pahan --question "आपके गाँव में पाहन को किस नाम से बुलाते हैं?"
python3 caption_kit.py --check "मेरा कैप्शन #SarnaDharma JaiSarna"
```

## Why this exists

Sarna is one of India's oldest nature-based faiths, followed by Adivasi
communities across Jharkhand, Odisha, West Bengal, Chhattisgarh and Assam.
Its traditions are carried orally, village to village. Small creators
documenting them on social media keep this heritage visible. This kit
lowers the effort of posting well, so more of those voices can be heard.

## Contributing

Corrections about community-specific names and customs are welcome.
Traditions differ between communities; please note which community and
region your correction comes from.

## License

MIT

## Indigenous Creator Toolkit

This project is growing into a toolkit for Indigenous and Adivasi creators
worldwide, starting from the Sarna community of Jharkhand:

- `data/festivals.json` — festival calendar (Sarhul, Karam, Mage, Sohrai,
  Matariki, Inti Raymi, Sami National Day and more)
- `communities/` — add your own community with a simple JSON template
- `CONTRIBUTING.md` — respect rules for documenting living traditions

If you create content in a small or Indigenous language, you are welcome
here. Add your community, correct our mistakes, and help the next creator
from your village post with confidence.
