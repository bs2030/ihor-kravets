# ihor-kravets

Особистий сайт Ігоря Кравця, адвоката і правозахисника. Лекції, тренінги, експертна робота, партнерство. Українська та англійська.

Живий сайт: https://ihor.ikravets.com.ua

- `index.html`: увесь сайт (тексти, стилі, скрипт), англійська адреса `/`.
- `uk.html`: українська адреса. Створюється з `index.html`, руками не правити.
- `robots.txt`, `sitemap.xml`: для пошукових систем.
- `hero.webp`, `hero-m.webp`: фото. `doc-*.webp`: документи. `og.jpg`: картка для соцмереж. `fonts/`: шрифти.
- `Ihor-Kravets-CV-EN.pdf`, `Ihor-Kravets-CV-UA.pdf`: резюме.

Після кожної зміни `index.html` запустити `python3 make-uk.py`, щоб оновити `uk.html`.
