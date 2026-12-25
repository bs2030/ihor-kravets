"""Робить uk.html з index.html. Запускати після кожної зміни index.html: python3 make-uk.py"""
from pathlib import Path

root = Path(__file__).parent
s = (root / "index.html").read_text(encoding="utf-8")
SITE = "https://ihor.ikravets.com.ua/"
DESC = "Ігор Кравець, адвокат і правозахисник з України. Лекції, тренінги, експертна робота і партнерства: захист правозахисників, права людини під час війни і мобілізації, доступ до правничої допомоги."

for en, uk in [
    ('<html lang="en" data-lang="en">', '<html lang="uk" data-lang="uk">\n<!-- Файл створює make-uk.py. Правити index.html, не цей файл. -->'),
    ("<title>Ihor Kravets: human rights defender, trainer, lawyer</title>", "<title>Ігор Кравець: правозахисник, тренер, адвокат</title>"),
    ('content="Ihor Kravets, lawyer and human rights defender from Ukraine. Lectures, training, expert missions and partnerships: protection of human rights defenders, rights during war and mobilisation, access to a lawyer."', f'content="{DESC}"'),
    (f'<link rel="canonical" href="{SITE}">', f'<link rel="canonical" href="{SITE}uk.html">'),
    (f'<meta property="og:url" content="{SITE}">', f'<meta property="og:url" content="{SITE}uk.html">'),
    ('content="Ihor Kravets, lawyer and human rights defender"', 'content="Ігор Кравець, адвокат і правозахисник"'),
    ('content="Lectures, training, expert missions and partnerships."', 'content="Лекції, тренінги, експертна робота і партнерства."'),
    ('content="en_GB"', 'content="uk_UA"'),
    (f'"@type":"ProfilePage","url":"{SITE}","inLanguage":"en"', f'"@type":"ProfilePage","url":"{SITE}uk.html","inLanguage":"uk"'),
    ('"name":"Ihor Kravets","alternateName":"Ігор Кравець","jobTitle":"Lawyer, human rights defender, trainer"', '"name":"Ігор Кравець","alternateName":"Ihor Kravets","jobTitle":"Адвокат, правозахисник, тренер"'),
    ('["Protection of human rights defenders","Human rights during war and mobilisation","Right to defence and access to legal aid"]', '["Захист правозахисників","Права людини під час війни і мобілізації","Право на захист і доступ до правничої допомоги"]'),
    ('hreflang="en" aria-current="page">EN', 'hreflang="en">EN'),
    ('hreflang="uk">УКР', 'hreflang="uk" aria-current="page">УКР'),
    ('alt="Ihor Kravets"', 'alt="Ігор Кравець"'),
    ('aria-label="Main"', 'aria-label="Головне меню"'),
    ('aria-label="94 decisions: 26 granted, 21 granted in part, 40 refused, 7 sent for retrial"', 'aria-label="94 рішення: 26 задоволено, 21 частково, 40 відмовлено, 7 на новий розгляд"'),
]:
    if s.count(en) != 1:
        raise SystemExit(f"Очікував рівно один збіг, знайшов {s.count(en)}: {en[:90]}")
    s = s.replace(en, uk)
(root / "uk.html").write_text(s, encoding="utf-8")
