# ديموات سكيب روم — Escape-room booking demos

أربع صفحات حجز بشكل تطبيق موبايل، كلها مبنية من مولد واحد.
Four mobile-style booking demos, all generated from one Python script.

| المكان / Venue | اللينك / Live | المجلد |
|---|---|---|
| سكيب روم سوهاج | https://escape-room-sohag.pages.dev/ | `sites/sohag` |
| Trapped Egypt — الشيخ زايد | https://trapped-egypt.surge.sh/ | `sites/trapped` |
| Paradox Escape — القاهرة الجديدة | https://paradox-escape-demo.surge.sh/ | `sites/paradox` |
| Doors Egypt — الإسكندرية | https://doors-alexandria.surge.sh/ | `sites/doors` |

## إعادة البناء / Rebuild

`generator/` فيه السكربت `build_demo.py` والصور والأصوات اللي بيستخدمها:

```bash
cd generator
python3 build_demo.py
```

بيطلع نفس المواقع تاني، أوفلاين ومن غير أي حاجة تانية.
It regenerates the same sites offline with nothing else needed.

## المحتوى / Layout
- `generator/` — المولد + صور كل قاعة + لوجو كل مكان + الأصوات
- `sites/` — النسخ المنشورة زي ما هي على النت
