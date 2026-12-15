# -*- coding: utf-8 -*-
"""
Gmail Offline – e-mailový klient pro jeden účet Gmail (verze v73)
v73: volba „Při zavření okna jen sbalit na lištu“ – okno zmizí, ikona na hlavním panelu zůstane a ukazuje počet nepřečtených
v72: zástupci dalších účtů (barevná ikona, označení pro hlavní panel) se po instalaci nové verze obnoví sami; instalátor zavře i okna dalších účtů
v71: zástupce dalšího účtu jde připnout na hlavní panel – běžící okno se zobrazí přímo na připnuté ikoně (zástupce nese stejné označení aplikace jako okno)
v70: další účet má vlastní barevnou ikonu (červená, oranžová, zelená, fialová) – na ploše, v okně i na hlavním panelu
v69: další účet v samostatném okně – Účet → Další účet v novém okně… (vlastní nastavení, pošta i zástupce na ploše)
v68: odpověď na přeposlanou poštu odejde z adresy, na kterou zpráva původně přišla (přednost má pole Komu před adresou schránky)
v67: odeslaná zpráva už nezůstane v Odchozí poště (a neodejde podruhé), když je databáze zrovna zaneprázdněná stahováním; odeslaný koncept se v Gmailu spolehlivě smaže
v66: hromadná zpráva – příjemce a oslovení lze psát ručně (Přidat příjemce, Upravit, Odebrat; dvojklik na řádek)
v65: hromadná zpráva – adresy a oslovení z Excelu (xlsx, csv, schránka), jeden text s {osloveni}, každý příjemce dostane vlastní e-mail
v64: oprava chyby „UID command error: BAD Could not parse command“ – po přesunu zpráv do složky se zastavila synchronizace (chyba od v59)
v63: pojistky synchronizace – kliknutí na složku ji vždy zkontroluje celou, každá složka se celá ověří nejpozději po 10 minutách, chyba v jedné složce nezastaví ostatní
v62: ruční Synchronizovat (F2, tlačítko Přijmout) zkontroluje proti Gmailu úplně všechny složky – nic nepřeskakuje; zprávy přesunuté filtrem zmizí hned
v61: veřejná verze pro GitHub (licence MIT) – odstraněny osobní adresy a ukázky; v „O programu“ uveden původ
v60: hlídání nové pošty pro VŠECHNY štítky – Gmail u nové zprávy sdělí její štítky a program hned stáhne právě tyto složky
v59: nová pošta se objeví do pár sekund (program hlídá Doručenou poštu průběžně); nezměněné složky se při synchronizaci přeskakují
v58: sloupce jde zobrazit / schovat – pravým tlačítkem na záhlaví sloupců nebo Zobrazit → Sloupce
v57: Vybrat všechny zprávy (Ctrl+A) a Přesunout / Kopírovat do štítku… (okno s výběrem a hledáním složky)
v56: pozvánka (Google Meet, .ics) → tlačítko „📅 Přidat do kalendáře“ (otevře Google Kalendář s vyplněnou událostí)
v55: oprava – adresy se jménem obsahujícím čárku (např. „Pekařová Klára, MUDr. <…>“) už nehlásí Neplatnou adresu
v54: připomínka – výběr data z kalendáře a času kliknutím (i kolečkem myši / šipkami)
v53: přílohy v nové zprávě vlevo pod tlačítky, každá na svém řádku (velikost, Otevřít, ✕ odebrat)
v52: přílohy přetažením myší z plochy a Průzkumníka (do okna zprávy; do hlavního okna = nová zpráva)
v51: přílohu jde otevřít jedním kliknutím (tlačítka 📄 s názvem souboru nad zprávou)
v50: Odeslat = zpráva odchází hned (nečeká na probíhající stahování pošty)
v49: vkládání textu do zprávy (Ctrl+V i pravé tlačítko → Vložit), výběr odesílatele přes nabídku (i na levém monitoru)
v48: výchozí odesílatel v Nastavení účtu – je vždy první v nabídce Od; varování při jiném odesílateli
v47: nadřazená složka s nepřečtenou poštou v podsložce – podbarvená, tučná, s ● a počtem ve sloupci Ne
v46: tlačítko Přeložit do češtiny je u každé stažené zprávy (u cizojazyčné zvýrazněné)
v45: pravým tlačítkem na soubor/složku ve Windows → „Odeslat e-mailem (Gmail Offline)“ / Odeslat do → Gmail Offline
v44: nápověda „Jak vytvořit heslo“ přímo u řádku Heslo pro aplikace v Nastavení
v43: předmět zprávy jde označit a kopírovat, výraznější posuvníky, Kopírovat předmět v nabídce zprávy
v42: faktury z nové pošty se samy uloží na Google Disk (Můj disk\\Faktury\\RRRR-MM), ve seznamu ikona 🧾
v41: okno Přílohy se přizpůsobí obrazovce – tlačítko Uložit vybrané je vždy vidět
v40: tlačítko Uložit přílohy je vždy vidět vlevo (dlouhý seznam příloh ho už neodsune mimo okno)
v39: okno Přílohy – všechny přílohy najednou do jedné složky (i nové podsložky), výběr, otevření jedné přílohy
v38: adresy Od/Komu/Kopie v hlavičce zprávy jdou označit a kopírovat (dvojklik = adresa, pravé tlačítko = nabídka)
v37: nový vzhled (světlý/tmavý motiv, barva, hustota), přehledná data, hlavička zprávy, klávesové zkratky,
     Ctrl+K paleta příkazů, kopírování ověřovacích kódů, blokování sledovacích obrázků, čištění odkazů,
     rychlejší hledání a databáze
v36: jména s diakritikou se v Komu/Kopie zobrazují čitelně (ne =?utf-8?…)
v35: oprava našeptávače adres – adresa se vloží kliknutím myší (i Enter/Tab)
v34: při neplatném hesle pro aplikace se ukáže okno s návodem (jednou, ne při každé synchronizaci)
v33: kliknutím na složku se složka hned stáhne (i když se dosud nestahovala);
     automatické mazání až po stažení nové pošty a nejvýš 1000 zpráv najednou
v32: podle Meru – Nerušit, časy upozornění, zvuk, barvy složek, potvrzení odkazů
v31: tisk zpráv (tlačítko Tisk, Ctrl+P, pravé tlačítko; i více zpráv najednou)
v30: tlačítko u mazání ukládá jen mazání – podpisy a odesílatelé složek zůstanou
v29: oprava – mazání a podpisy složek jdou uložit i během synchronizace; chyby se zobrazí
v28: automatické mazání starých zpráv v Gmailu (např. starší než 24 měsíců) po složkách
v27: nadřazená složka se obarví modře, když je nepřečtená zpráva v některé podsložce
v26: překlad cizojazyčných zpráv do češtiny (Google Překladač v prohlížeči, nebo přímo v programu přes Mistral)
v25: našeptávání známých adres v polích Komu, Kopie a Skrytá kopie
v24: zpráva v novém okně (dvojklik), zobrazení HTML zprávy v prohlížeči, lepší převod HTML na text
v23: stahují se jen hlavičky, celá zpráva až po kliknutí (volitelné v Nastavení)
v22: stažení pošty při návratu do okna; automatická kontrola každé 3 minuty
v21: budík / připomínky se zvukem a výrazným oknem (u zprávy, v rozepsané zprávě i samostatně)
v20: počet nepřečtených na ikoně hlavního panelu, ikona u hodin, oznámení o nové poště, spouštění s Windows, skrytí k hodinám
v19: odkazy mailto: z prohlížeče otevřou novou zprávu; vkládání obrázků do textu zprávy (Ctrl+V z výstřižku nebo ze souboru) – odesílají se jako obrázky v těle e-mailu
v18: seznam pojmenovaných podpisů; výběr podpisu v každé zprávě i konceptu; výchozí podpis odesílatele i složky
v17: klikací odkazy v textu zprávy (otevřou se v prohlížeči), kopírování odkazu pravým tlačítkem
v16: záloha a obnova (ruční i automatická denní záloha nastavení na Google Disk)
v15: odkazy google.com/url?q=… převedeny zpět na čisté adresy; lišta bez „?“ když Gmail skrývá Všechny zprávy
v14: tlačítko Odeslat nahoře v okně zprávy (Ctrl+Enter); Koncepty – Otevřít / Odeslat hned z pravého tlačítka
v13: Koncepty se kontrolují každou minutu a hned po kliknutí na složku (rychlá synchronizace jedné složky)
v12: podpis při odpovědi/přeposlání nahoře nad citací, oddělený přerušovanou čarou; kratší citace
v11: přetažení zpráv myší do jiné složky (přesun, s Ctrl kopie)
v10: okno si pamatuje polohu, velikost a rozložení (i na druhém monitoru); sloupce se přizpůsobí šířce
v09: posouvání složek (pravé tlačítko, Alt+šipky, přetažení myší); hlášení složek smazaných v Gmailu
v08: nabídka na pravém tlačítku myši v seznamu zpráv (Smazat, Odpovědět, Přeposlat…)
v07: hromadné nastavení podpisu a odesílatele pro více složek najednou
v06: mazání zpráv (koš Gmailu), lišta s počty zpráv v počítači / v Gmailu, stažení celé složky; filtry jen v Gmailu
v05: filtry z Gmailu – aktualizace jedním kliknutím (bez duplicit), neprovádějí se podruhé; automatická nabídka po exportu
v04: více odesílatelů (Od:), podpis a výchozí odesílatel pro každou složku, výběr podpisu v okně zprávy
v03: vzhled podobný The Bat! (strom složek, ikony, praporky, záložky), filtry jako v Gmailu (vč. importu/exportu mailFilters.xml), úprava a odeslání konceptů, uložení konceptu do Gmailu
v02: oprava pádu na zprávách s nestandardní hlavičkou (diakritika bez kódování),
     chybná zpráva se přeskočí a zapíše do chyba.log; okno nezamrzá při synchronizaci

Program vznikl na zadání Michala Opletala; veškerý kód vytvořila AI Claude od společnosti Anthropic.
Licence MIT – viz soubor LICENSE.

Co umí:
  * stáhne poštu ze zvolených štítků Gmailu do místní databáze -> čtení i bez internetu
  * odesílá poštu; bez připojení zpráva počká v "Odchozí poště" a odejde při další synchronizaci
  * každý štítek může mít vlastní (volitelný) podpis, který se vloží do nové zprávy / odpovědi
  * odpovědět, odpovědět všem, přeposlat, přílohy (odesílání i uložení přijatých)

Přihlášení: IMAP/SMTP s heslem pro aplikace (účet Google -> Zabezpečení -> Hesla aplikací).
Data: %APPDATA%\\GmailOffline (posta.db, nastaveni.json, odchozi\\)
Spuštění: instalace: Gmail_Offline_v26.zip -> Instalovat.bat   (stačí Python 3.10+ z python.org, žádné další balíčky)
"""
import os, re, json, base64, html, ssl, sqlite3, imaplib, smtplib, shutil
import threading, queue, mimetypes, datetime, traceback, time, socket, sys, zipfile, tempfile, glob, subprocess
import email
from email.header import decode_header, make_header
from email.utils import parsedate_to_datetime, formataddr, getaddresses, make_msgid, formatdate, parseaddr
from email.message import EmailMessage

VERZE = "v73"
ICONS = {"print": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAAx0lEQVR4XmNgGOqAEZcHoqKi/pPiuWXLlmE1iwWfIUuXLiXKjujoaJzqmIgygQIwagFBgBLzGm4VJKUcXODGrg64uXAGyHA5DSOCLiIGPLpxDm4J1SLZKO8cVrupYgHMcGyWUMWCc5MgQQujkQFVLMBlOAjgLCpE3mwgJj7h4I1IAFb1Q78sgvsAkjkQGU1EBOLj6dOnY/U6DGRmZoKZoLQPA8gZDScA1QfEAnx1B944IMUHuABBC2BBQC6gWj4gywf4qsJBAwDWFV3Pd9E09QAAAABJRU5ErkJggg==", "alarm": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAF1ElEQVR4XoVWfYxcVRX/nXvfzHvztTud3X5s2S1L2X4ETYvRoKnBUj/QBIIJYf/AFGqIrVT9w9patw12mdAU0Zj9o6nVGkNIMRg3mPgPHwJWI6IhS1ICYittSattt+1OZ3e+33v33mPunZllMBhO8ua+mXd/55zfOb8z9wEAJich7GqNfzpc4J7vH2UfhSXrjIow/5oo3JmS8hEDXisFroaKfrH60LWf4VGQff5hgazzYhHmnT2FO3N+DzamY6sfv3bEYS3w7EThi7lAvmQM0FQMTxAKKcKlii6ueaL0KI9D0jQ0M9x+i+JxCPvb2X2FL2WT8g/M72MH0hZrDoz9aO4xy8A7Gw7+JZukT1dCVkTwwDCeABiI2Oj1F4LypTsA08tkZgcSfT6ETA++mk7Sp6oRx11sQgLacNNE5hbvdDWbFwle31Sw6XlkF4KMNUx/QKmKxvCWIi7YzMtTN+bz9ubW0Rpt+XN8YhLeqhDrWspRW8RGCpxKiGyU1BvptV1ILU0OvJlO0upG5OhL60MQ2BOoRSz2Jjzvk9DxxiiKxwQBQsjLiaR/KjLm90ap/YGHdc0YhgiCGSwJ2qZpoG91NT0zMfDwUJ88Ols1MKa90T4wJJXHkZfmBmIvA+27/CFVHV44D0U+QpEKwdq3PbDO7TLcL8TFBf3MmidKX+uqiM/uG5hMEO0WgrLNmJmkIG5WIPpWcH7TVp1ed4cICisJJBBVStw8P8Pzfz1O8cW3BAV9tl9ICIYk0gaYJi/89ggq844Bd4RxYX/hBpD4nIb4lWrWguyGuzB4zw/JW3IjoFuoVxYcg0wuB3gpcFRB+Y9HUXr5iMmkfVIGByWZXw8fLJ3u+nUDZlXHO5BYdej6xSbLe5OqmspuuNus2HaMvOwAOCyjtlDCAw/tdle9UgZH87D1LHzlAJbePYGoUSUNcf+sLP3bytrNF8AugNP5McRn9i37Ql5G97X85WbpVx+RiBvguAWSnktjoVJzl9UMCa9d9OZl5DdvF/Lm23WeamP9avmEnQ+rEycWx3m8M6ckt3HU4PxntxqZX+WcQzhROfM8D1JKGDuRnYlzNQZh8PM7qRYLZsX3vz2JJIouyGIAw5ObPRj1ceVlyDYUJgS1K/gBIyJkMmkwczuQ3RM34I9sJCwZhTStlaRGh1zZJyGsbi2G3wrfy7GOR42/BIn+FQQdt1vfMWYDpTRarRB/f/0kKBFApjPtPUZDpHIkCsPsk0r7wow52Mdc+LYJ37R7Yn32ZO6ia410Nof939+BarWO7+x6DLu+ewAzr5+EIQF2InXA9qdq99b5tXgr0wxkA0LOirgO3Shzb+3tDikIt2/+DL61cytWDi3Dc8+fwAPbvocjR4+D/Cx0qw5TK1HMItSgi877eEdFGIe4qXi+RSJ5SoZlbp1/w0AGALs+ORbQGklB+Mb2B/H0U1PY94OdGBkZwic2rAMoQHztnOG5MxSLoDTXMu91K9umcktbDCzwrPB8uv7qU4SoCrYKsvzaUdyiGwtYks/h6w9txe+eOYxNt21wo7rwt6dNYOogz3th09R/mk761GVQbP/Xc2X2txWTeldeeVteP/FzTf5y11zbxK5ZmbJS0PUyshkfIrMSjX++yLWZaWrJnFYm/kknaZfZ4iTb02ftYYRM/CCCPp5/5QiV/zRlKMgBqb7OvBuAjSuZTOWAoID6O8/x7G/2qIFsQoaa9qx/vHTKZd85Bd/XYXeip6FP7x3c3p+iY81aFd7YZlXY8k0RjGwkEeTIlSpqcOvqOSy8dlxXZ6blYDZBpSjxy7FDV3Z0T78u4w8E6A3y7t6lX/Z9+WTaVIeaSgCFUVB+xAoOXJ8jnjsD39QRyT6lCHtvOnh1yr0sFMFW7/83QG+Qk7szywrp/ofZxPfpKFwlWPUTMWKWraQfXBJe4qVm0xxe8+Mr/+i8PFjHi86dNha79z/WS9Xel28bHW429FoIkFZ8SUKfu6F4udGb0If5+i+VYsQC+XBSawAAAABJRU5ErkJggg==", "trash": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAADCUlEQVR4XuVVPWhTURQ+5+W+vzTNT2ljSEtBdBAyC04WRHG0IOni0K2OgoM/U9uxg6uri4M0KFYodOhSXVqLJRRcBG0Q1DZI0yRtk7z37r1y7st/mnYouvgt7+T+fN859/wE4C8DO/klgvRX6EObs3NzmEylBo0jHQ8AIAoA6huNgpP/cnR/ZsZrnG0Csc4CoHUKoFSbiBLr31QqFfQqRtYJaDlDip1jkDlTim+8Usl59ujV9rONu+2crQikxMdPFsKl0oF2bJgyaFtYLBbhYjIZHRsf3zYMI+R5HiAiSCHAsoOwv1+4s5nd+hCLhLVCsST0+r24WS3Pz897JIRSkrMopx/MRiO2tcUYiwoh1J56KUTNtq1BBOx4ThKqVKuHgnMiUmclgGQBhhXHmXy+8PR9enExwBrhuE4NtdDA0KVLlyOaRnQ+H90iDilJy9ckPvrNGBtsP0d7v3Z3ofDjQG/wNgVsy0TJubWXz4Nbq0ohZTPRQN53lYPvMsn40BBJEIUEsC2rmVumkgkAgSvJMs/9vpXf+xljTH9pWdagUiHq9jLptH1hCdKVgIVi8WHQGMiCFt4mzkw6LVp+UfjKnwn2aG5yb/re3SFD1ykOJO+EoCeiWDptzgUYhi7eLq9qG+ufrr168WyjvYqaTwRCYHoqo1XYapQSb1kWmIYOHufAPQ+CQVORUSW1bA62bZCAX10oQ+n0YiCf/4xra34VdfRBJjPFJQY4bXDOQdcZ7Ox8h9dLKxC0bfjaZb95twKBgKbO+s0pBXHE46l+jdbVdojqcs1xlIf97NPQ1cm9IGLKgWqMPva5BM6LMyM4L/4Tgca8aSS6gfb1fjjziaiDXddVXXySfRZOFajVHBgdTcDtmxNQPjyGsR77OjiOe6pGa1R0QtB80RmTsVgER4aHFNFQLAI9ds0B0zSF34g0SzvRI5C4EEfXccJLy6saDT91Q/pNpobBiTZohWIZ4iPDPXythfrYHgtDqVB1b3xc32Q02KBvkC144EEikQBjIJSl1Uwmrf4S/wn+AFvXek0zgHEkAAAAAElFTkSuQmCC", "sync": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAADpklEQVR4XsVVW2hcVRRd55x7507mkZlJmjiTTFKLNAZpqYJKwQ9fiMZ8pNJOLVqhCApiERQMbRVDEVE/ahHBfgiCSH9SBJFGEH8Uq/UvbT5isaWpY0IyUZPMJHPncc85W86NmeYxypAoLrhwX3uttfddswf4j8G2yM9AhJssjLbItxUMDXEQGUcNH+mXf2jqPjaW6H5hLHH7sxeifq3hWd3T5jyZMkL3S5cHudN8jJQH5bnfTX5w58B6Psu/MTTE++1HU7GWiDtyIevfisUA5M3JRgtBlRRlMaOIaBu4SDDSRrJt4PRovFLhkVKp+fdvT+4om0pf4DH0dVQ1G53OuaL/nhQ8BVSlBjfN1oHSmgWsWyg7T8GpQp6MQDzE7i4V3GuwwsGQyB0G8HlmmIQvsFDQblu7FQw1hyLREMfgvp1oDtlYLEkIzmohMRHxZ8qARFjg9JczeG9kBrGwBaWVvS0WbNXCweRUcWnFl+/xp+s5HRBMvvNUL6Viln7l40s0MV2g7haLwjZRKACKBEBRB9Rkg4plj6RUpBQR44DUhGiTheNP9KjOhENXZ121IuB3EI/HzUvMshh7bX8Phi9Os+Nnx3HovjQO35+GW9WoeGZkDI7F8OHXv+H8aB6OzRBxhN9ZvgQ8fSbLypqzO7oiLPeXQm3KjAFaAwtFif17Uzh1ZDe+ujyLwU/HUfEU4mELUmkEbI5X+5PgTOOPRQlLMAgOLLgSxYrCnjSHlJXal1vzGY2ImfncksRtyTDOPL8HLREbRz8aw/dX5tCRsDGRc/H2Z1fQtyuAjoSDsumMMXiS8NbBTuxOO/h5yg+Qj7o5Ma7civQFXz+wE8880IVTX1zDyeGrOHF2HLe2h/H+kV6cGEhCafINPfdQG57cm8DckkI4uJz+WkzrwbjSBH8Mj9/Vjp5UBJ98k8WLfTvw4K5WzBYkDtwbx1jWxegNF2/s60ChpCHEWrabUnVgImlGNl+U6GxpwpuHelFVwNzicnzniwpHH2lHVRFKnkZAbFwM/yiwAkNmfnhlj/yxmTQZmA5tiyFgMXiK/IStxxoBIvKLzFFvSRnyZeLlrWwulTn1L03txm1dEzApDdpchx1OntYrXA3DkIcd4ReqVUq+QFfKYuWqjr57fpJzUqDN7FjTNSP+a55he6tj/bI6RcKRi2XJHx75cUJIKRt2vT4vEhLbk62INuOSeXYuA71JssZRG0YmMyyQabzw75HBuYPG+f/6//wv4k+HXYoMHqn/ywAAAABJRU5ErkJggg==", "new": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAEf0lEQVR4XtVVW2xURRj+Zs6cs9tzttvdQi9LuBjJFkxUJAQCEtgQE0UwaoTlwZjIi8Yo+GAJEYUsmOAlhhANQoIJRokE4UkBA1Fbk3JpDFioUqkihNKApS1t6d7PzPzmnLYrlZuX+OCXMzknc/75v//yzQzwfwOlwPfsgfGfxE0ENuL4RpJUioOI/aMBYo2phPCcN30w9anmbVOWjhCVGP8NPCfkOd8av9s2RItlsXC2oOuzkm/3Wb3oF5uPxCoqQ9kDhzv8qYoKAAPex22oh//rYpbNGQ/LxLpdhsHCUpIGoR55+YlPsBCPjitq1nK5K2ssnhmDq4Ci1OD8TnkxMO2yghGnhPGe4YhCOF10dEAQkcDjC1b93OMT9F/T2apqEbTDdqjc5lj9ZBxh28RgTsLgrFSC6+vplYSUhGkHMPDLIaSPfomMLJMVZUr0ZmjVvBXtJxobE8KP8adzXdoymHz76akUqxD6lR0n6fzlazSxUpBjEtkWqNwCORYoNPx2hKLqaIBw7QJlj79KLgUogEHenJmL53q/O5pKgW/tfol8gkgkAqmJCcHY60vq2LK549maT9vYRw2dzAkK5qGgiGkCKypiShML2SY72t7HWvetZLrQz4gksyJxtIbqofranQ0boIEkSlVmDNAa6M9ILJkdw6bl9+HQqStYvbMNBVchYgu4ilBmGXAsYMvXfThxIIUa+T2UEfIdVc/bDMseC5W+rEe6N6qNHolX86tpicm1DrY9Pw2VIRMrPmzFkTNXEYsIXOpN4+Wdnbh4ajceLv8crhgDne/B2JlrYY+fBlXoB0SopI4hmf4JwmDIFoYavHZpHPtPXMGmL86iqa0Cpy4WMWdCGousHcjmHMhcL8LxJKL3L4fKuQAf7fKmBB44Y9AE9A5KLJpejbqYg4+/7cCLCychfuEFXOrqATNMBKJxVD/4BkgqsCHNjMJtle7J0suiLyMxLmrhzWfuQd3AVnS2N0AEysFAqJ2/GaIsAlIKfo3/DsEfjVLQwkTHjwfReXwLLKcGMteDqlnrYI97AKpQwK125agSEZFfFm+MxMJIg5kBFPo60H1sDYQVhpvrQXjyUkTufRZurgAwA9pf622/0SgReCoNmlw7AU6u1qVkNXkmef7bkVVws30QwtCRmimYuGCjHzRZYphAwQkY/kJ1HZNPMCEmWL6oy9/Z38k5KZB/PBK4MJHr74bZugmPTW5BTTSoM67Jd2VWI78/DS67Qdy7W8h/GCN+cYBh0piAuDCciE9gBORgXvKHDjSfN6SUQyqCa2gRVaFzO2eJrrNv/XCmtrB8XiZYVWVv/OzXu77h+RZDI6SAIXtAQEJiUu0YlIdx0pvZm4S+432QmD19pWFH31dKw+TyqzONh5/oBHI32z83Q6kHyeQeA8nrTE6fNvauX+/q+YlF3iEUtGT9wdfat7MG5BPrG0V1WzeNsi8hib3LvHOI+R2/VQb+/IwZM8LBYHA35/rdpqZjDcM+Ri6wv4RbbTT/uK+srJREtMxznkgkxLB6b9TibfA7vKH5BsqxJ+kAAAAASUVORK5CYII=", "reply": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAADZElEQVR4Xu2UX2gcVRTGv3PvnZ3tTPZPN7YmrSWxqEQqiEKfFLEaNCVKnlYFfRARRPBNqA8WQq0PKopUkIIv/kFQGhStLShYaMGH5EENttQWSqNutd1okt1Nsrszc+ceubPJJmmbGDAvgj+4wzAz53znfufMBf5n3QwPCzDThiyA1q37b2kpDQ+LQefh7lyho378u9+SR7kcgOpCenu/BtUqkjXUv505NF61Xps+dWBP04YoexnA3m2hoR8vl+tycHc3ohgIdAxBgCABBq+anhkgAnxX0pVKMxaOl/Zk6ikAXxSPsEwEKjVT37JVpb2s15H1BF4cugWbfQexJjR0tCByrbGxYaQcAVcJfHSyhJNnJuF3uChdrs0tViTszc8XyyYlSb/2ZB/fkBHmpQ/O8B/lkEcmPuRzlR+4sIk5rSJOO/HSUoa35RUbrfnlj0/z+MUpfueZXXFPp8sTfwbxokCyg3w+D22YSBg6+EQf3vu2RI9/uQ8zma/xaf/n8FMKklRimcXaIh3g1NlpvHn0Au7pK+CFgZ3wXEFhzOQKa1qLRCCBGPlUCucmSzgRHUBQ+B5ZswWfnP8M41NjaGoDG2e7oaTB7KU7MXZa4fmBXuy9aytm5jVExEk/ltPqASpQIoevfjmBQz+9gXJ9ChknBxYG3/x+FMdKcXuwCQKBqeMh5yAOPT2EHV0K03M6Sbys8DbtHQgQzs9cQLlRhqc6kgDDDEEKjrBvW9ipCmOJZ/tvxs4bHUzOhXCkTL69Hq0eII/IhNh393PY3XUb9o++ilpYhe/42FW4HflUFpo5ESESaOomFPuohwwlkjlZlaUegPBXI8Rg7x5s92/C/rFXMHplFIfvfxf3dd+B2chWv5QniBmBMaCrTb+KFfJKSEw1AvRtvhXvP3AYj/Y+gkpQQV0bzEcB5qOovWI2a1a+yLIdtDxXpFALQqSVj7fvfQvVcBYNbXshVyRkXvl/29jr9aEtYHu6yRHGcwU7RhJzDEWErlQuqZZgBVav2ib3XWmsY/EypURgR7eiZmgyrx+7JATHYGodC4uDYYNWP40WSM4kFqUqoafTVb8uPE4EpKtnm1o8eHx0Qmqt1+XttShoaPR0dSKTxbh9P1JcY8sbRXvwisUjEsWNSFvEyGO2cvpHV/8b/A0gMofK2912bwAAAABJRU5ErkJggg==", "replyall": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAD5klEQVR4Xu1UW2gcVRj+/jmze/a+k2y0uRATlWAlkCZIwQdR2ghaapsHWUERCopQX3ywD0YRg+L1IQiKkYoVqaTFVMs+2Jc8pTW1W21t0lZESy8xxTRpLrub7GVmZ84vM5ssSeNDwPog+MEZZs7l//7//74zwP/YMPr6NDDTbRkAbZj3n6LC1Nen7fQ91hCvjRSOjf7hTcXjALLuyyoK99tbXEubzcIbPY82MVsqlC3k5o+/ua3k7tLdx+PY0WgpOjc1XRA7tzag7DBM24GuCTB4uWKGYgVBK3MVMANEQFgKupEpOZovFAgJ/7MAUskhFh5BJqcKd9ypB0KxUCQaIuzb3Ya6sB8LRQs+IaCYQUQI+QXyZhkaaV5wRzH8Pg1S13BwZBIjF2cQjkhMTuWWVmr0dv56ZVpJQfY7z7RxQ8yv+r+d4IHxz/lG+QIngsyxAHFjTPD+k5/whT/TnAgz+4TF9YbGllXiVw6e43NXZvmj59qdloTkqzdNZw2BYRgwlU01QUn7eppppu5Len/sPTrze4kk6WQ5RXpxqJdeT/VSRMYpJHWqDQXpp98ceu2r69TVchcNvNBF9UaALIdJam7TKqi0CBmEtM24vDCJt39+A+P5Mdwdb8L+81/j2uJFjE8M4/ilH5AwmjB45hDSEycwt1RG6vQU7tkUQV7W4NLN3bh/U4uryhoHeASdRiem/cPYO5rCfGEGYV8cZUfB9n+Pz06moNk66iIJOMrBobOHUVY23CSjQR1nZwjD3yygbe8WdDW1gF3VV8EjMIxWTGkTmDNnIIX0vEvEyGVtsKVBSlk9qAu9KnK+xBCkQfPJ6tyt8AhGrqWwI7wHL23rRv/4u5grZRDxhfFg+1aE7/Vj9PyPmM3PIiqj2NLYgZpQHLZiLxHXUcVyEUbQgK3cxNZe4koFMFDgeexq3Y72RDNePfUW0tNpDDz8MR5p7cCpB37By0d7kb58Aof3DGL7fZ1YLAJiJRYBBUuhZKt1BBVDu5lAYLZkYnNtG77o/hS7Wp9ArryIpbxCR0M7jj4/iJ7OJ7FQmEfRUliySliyypVhluFw1ZnrNahainTkTAtSRPDhQ/3IWjmYimGVTQR9MRx4+gAyxQwKptt7r/gqXHHdC/m3GrggQAV8pGIBP5uOQ65L6v0GHFaQPgnFDoQgNPprYCu3FQKAqsZzg4elUK4EziomL43mBp1Klop+8N11TWMH7PZ2ORn3QPVvdMvc2hI852mTWUJLQuoTy4segZD2YsnWuo+lrwrbtteVuTHosGGjpT6BaAxj7pkjyVUl/luomjaZHBJI3g6aJI485WZO6xX/T+IvrpG/vtEnPlYAAAAASUVORK5CYII=", "forward": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAADYElEQVR4Xu1UXWgcVRT+zr13Zqcz+xOSqNlqjNgfpKEo1kIlUpEW/OmDQtmCVfCxPlcRSquL4IM+1idf1AeJYJdSHyxIwaiQB4OCVaTtg3XbJjUN0bq72Ux2Z+/cI3c2m+yWRtPqi+AHd+7MvXPO993vnBngf6wbxaIAM/0rA6B18/5TtJmKRbHPeTKf60+HpyevJEu5HICqvfkLCru//Fq1Cjy7927myPjVsHb96zefaNg9ZS9P4emNkaHvZ+dCuW9nHq0YiLSBEH+nn8CGQQT4nqS5SiMWju/50n0RwKeFEywTgkrNhHfcqTw/66czvsBrz21B1newsKQhBSXH5JsYG8cMZ4OEQ4TxiSv46tw8gnQK07O1ekdaovH8L3PGlaTfPvgA53PKHP7gLJdna3xvv+LAYfYdcKCYfbk8BHPaA2e15ksfnefjpy7wD79W+PhL2+KRwRSX55txD0FfXx+0YVKK6Oj+rXRg7B46Mn6OPpyYocBTJCSRTCtycoqcbHtWvqTvfgtp6pOfKXfyEr2+5366b2gDRU1DKWFNayOxyMIuGQNUFjX278pjdDiLt0oX8NN0Da88swlXT82gEbZAghLbqksaZ76dxZZAIVPT+OLwJPjYDiDtoNlVuhWCDokNvl7X2DQU4L1DD+Hdz8t49f0fMTZxDQhjWFNtPazIBz2FSADaFYgXW/jy6BS87Xdh64CHq8skN+0TJQlhUyevHCtsxgu7h2GfpCMgHJHMJAn1KIZhgJghXYlWqOHNNzDYDgVKpd4TdMMqtMGVeozHtw+CduXRXGyBZKelCEYb/HGxilYYQ7c0Hn15FB+7LqYmL7ZTFQprE3Qss340ifDYG48kdUpgVSsgWtA4+fwZSFdg7MjD2LZ3I0rjZajkE2ujpwZrQRCglzrnbhMIV6BRidC/OYcdh0YxONqHRj0GWxFdWXsImDmxJfH1RrbuBdtxMUMFCruLO+FmXIS/Rwh8618vVtsUMJ4jTJAS3DJmtZHXgm0l1207pg2ULxGkZBIYG7a7qxYN5xU1IpN557MZIXj5mOtBJ83yv4SIxXSVMDKQUpe7CWRKLzS02HP6m7LUusvrW4KChsbI0AAyWZy1oaUCzC2luB2slK5QOCFRuJ0UN6KA0gGrnFbq8N/Gn+tZYrfyIwDzAAAAAElFTkSuQmCC", "draft": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAD1UlEQVR4Xr1VXWhcRRT+Zu7P3rvdbLY1bVlBTRNbYWsf60+FtqtiC2Kbl13wUQlSqIE8KOQtrE8VfCti+iDSF61Z4pMPaotpayCgoGkgsbEptImRkLrppu5udufemSNzN2k22duNCPrB3LmcO2e+M9+cew7wH4M17k9EbGBgIL64uMiKxX/KXERnZycSiUQpl8v5W71MbdAbM8aov7+/3XXdie7urgTVoe2PZCIiMMaUUooLId4A8EMmkzHy+bxcdwoI1jE7e48dPrx/V39/b5ttR0Ak9QbbEFi4dOkrXLkyZoUt3ESgwTn3HMcmy3IJEAybVQyBo7SbUorCvvKtRi2LlIoBkgEWA+y1Wb83Dm3X7P7aXEcqNWUMD8MIlWgdnHMopTA/Px/MW0+hVdMBJ5O74brtD/1oEJzlpoU2aJJsFrJJIg2tu1ISExO/olYTAWEj9HfP85FOvwDX3RlctmNKi+Wgrp9PveUY8sFz2ZkR7RNKoKOORFycPq0To0nFBqwC8GAaDHeX4/fvfv7EwUKZhkzDsH/85Jn3y9IYanmCublbgRRbUT+hQjK5B9FoG6sKomcf/7OrULLPKWKWjomIvRMl9dk2Et2EEI+W6OX084hGH2OMfPVa9/QQwUooRVIpVqwx3nO0b7rQUqKenu0kqoDIRyo2zo3aXwmfYl40AqtQFm8e75udHh08Zv5riaQv8OS+QyhMngcWLwPOTr8twqxiyT9zvG/28ujoMTOdvua3JJicnAkkYmzLRZMEzAS8pXGUJj8GWe0q5jJzpSwvHHl35gINw2Dpa0FdaiGRg1OnTjT9A4AuMzF4xRuY+PI9SGXI9h3cqKyKb148e+vM6CBMZIJF9crQlCINUEqAqGGoKogMiNUF3Bjphe8JGFyypXIc3y2dPKejuXcwQ4zhYeq1JNDpuDG0uw2SAr99fRZeZRmMGXBiu3CbTmJqIaH3onx+c8gtCTZAIOJgzMGd6x9g5fefYER2QHplPH3iIzgdKaA4FSpGKIH+9RFsWh9KKpCyMTf+If6Y+AJWtAOiVEDXKzm4e47CX10GzFgoQdglK8exFRAhzoNKCWaYgF9EZWEMEdeF8law70gvkofe1qVCccOClDK0XG8iOHBgL6tWa20XL45wfYiNXkNgsCHE63hKlsB4BN/O7Id581MogBcK95FMJkMzMjDqdqnneDz+oFKpvHr16pglhCLOdV9Yy2a/Ct/pQPfelxAzC/j59veIoArFbUomdzPHsX7RK/P5vK7v/x+aGq5u2plMJjQCnYGZ4AnkkUHjqmw2qyNvuoe/AVrZw79W6IUpAAAAAElFTkSuQmCC", "labels": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAACbklEQVR4Xu2Vv2sTYRjHv89zdyZ6TdKIUGvcBFEHB0dXTes/cJOLg43iqINuaTdxchNKK7WbySwIasUfk8FBVxFRCoUqjUmUXLwfj7xvLtc0ppcojv3CwYX3ve/n+fW+AfY0QtRbF9l+H1dEkHH3/pNEJA5wN5lqQUU/fwm5tAdyLUjHS84mZUHUXiKqawiR+mBoNjqC2yXkLjrn32UPZrJ+x4fByYGJSGjYJje/tipHzz29KuIYQDUcVjKdQbsDymbtQ9mpvI22ByiAYiRVWIDMqdyV9bUiE1VLCiLyJ0QDlIIw8MK2J/LLEyKDIB5A0bIMkCI4++wXThTm1teK2A3CPYAqJDOpahKLS2xmieETIyRm1mvxQ913hGKh4fUgi0TVAHC4fyJjgBapVnWA/Axw7C5w+HLydOlMxByEEOucdSP7AMrcB8w8MF0CDBvIF4GJ00D4c+fWfvUgTc8vHD8yt/FiZnX1zpQNKZOC9AHUTwMIWsD3J12L9geg/RGgdHLHCQiDUNtZlnUmzVYKmBdlGTdZS/eSgI1loPkGcD8BQQOgVDJAxOd82tz6sllbWnlUvLWIhlxXxwSyE6BldKv34y3AqbHMManMv9UePng9q83L0CMw0IOeopFkO6p7wmEQ0eZ1bf5y9tq9Rl2kzLTQNVeKMyDmEEQhM6trLzr5CSdaEGIyFUXeZ04LsXkMSB8AuW4nk4PPepJGXWEqqf0mb33erK0svbpwY7nZjXzAPOoo8LwMk6dPnrUn9hm+25/XcIn4YtkGP3v8vnbzPloi2zX/7xr1PxIXo1JxDAdAdcwQ1F44w2/QPf2VfgPB5Q78fEqlpQAAAABJRU5ErkJggg==", "filter": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAC+klEQVR4XrVVS2gTURS9981kmrFGa5WiIuJCUNyoULAuShXdKFVBnIK6sIJY7EqxC3UzxpWICzdiW8HPxoUBcSdKoA2KhdoS6g9NP8aqjbG20cQxCZ15V27SfxuTYD2rgXnvns+79z2A/wycqk/TvhcCSAtRJS+yqk1TbP20YWWwp8cCO4UAZQAyXZwjUUKZPVa/3FRt6BZYPz7ePZ5Cw7iv+ACgapV+efW69Y2OnbaQpAuwSIuESCRtl7tUG4lGOgfeBo36LafjCJw9p1XZoB4wTj2vWLu+MhkfBlTUvPYnwFaldEDTPZCIjSbCodeVL64fDJkmiWwMlD3gpdWXy3bs2/to6fIV28ZSlg2ISkEsRFLV3JBMJmP9b17uCbYaXZlkfHWOyBTgOC4C/nx2PuZ/+GB/IjY6rC3yqMTMecDbFZeGtkNK+N2rw1y8xmxTuTj/yxIwvCiZ1erwfhvs6639nYiPujQdiEjmckFEJBTVkYTi64e+k103DvlrTFID3p32xJ4pAgBgVsMgpbvlYGdfT1dtOplExaVxAvP2NArFVt0e9ctA75m2K7tusvKAFyeLz3QwDp8PHVYRvHW0I/o53ECEQlE1h9XOcmJruscV/Ri6Gbiy+5qZVZ6JZTpy9npWzU67usnfsG7jpmZppyRJmXHMsbkXl4uhcOjuY3N7vXGfFF8dcpRznM6IaDq4ODt5enV3S3Swv1koGhJwVtwxOo5+/dTxuPl2o0kkfHUXufC8MeYkYAS84HAvP7l0+uyv2MhPVS0RAoV0bAcH3r87B5HW3+072gWAN2cj/JUg01xelEuqat0EzqRCbizXIl3lIa2oGP7rpZaXgBG30gSzjgsdPvT810lBBP+CIghYc+6hy4XCCJw0SimXaXqpACyOKA8BZ0wIupX4Home+B4Zei1Ud4nLXSpAzBm8eVHAnYwE3TD2vLv1DgDcq2nyH/GUr7gAkrR/OZs54GlFnBj8NfrmY7fLxhcV9/LlATJRvkULgMwDVZDyP7lhYMih8u9hAAAAAElFTkSuQmCC", "settings": "iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAFTUlEQVR4Xr1WTWxUVRQ+975773vzZmqnlJYOlBA2xAARU5WESERlocaNMRlNTDAutLR0kkYiBCWmHTRSDCw6rbZUSVyZxm6MG9BIJDEsjCSgiyZKjZC2FJj+0Zl5P/e9d685rzMNf3WndzF/95zznfOd75w3AP/xIavF11oTQoiu3R840JPiHBjAIgCkIZ2Gcj6fD/G+p6eH9vb2osOKfe3QhwGgAxojCH5GG8b8rxlT15SyrhpGdG1uTu7C39vb23k+n1c1+/vjPQCAAdFh376uxmpGsY3WUG8YRj0h0IjvAIqj7cjISNDVdaitq+vQerSvJVQ79yDWgnd2Hnmirs76zvO8jwqFvuGenh62sOD9wLl4Vko/4FzwKFIv9fd/8n0ud3inEPyCUuoP39fPDw31LQBoArBM1wrAXcGfsix2llLSiNdBIDsRJJc7/KNt23sRgDHOb9+e3V5fn9BC2BejKEozxiEMg1+k9F9vakpN5vO9GkGqAJpoDdDd/UEzIfpPxvgjUsqAUsoxi8bGNZ9xLl7lnGe01kopRaMo+urmzZsvGAbLhGGgtIYgnU6bi4uLHw4Onvg4m/3GGBt7LbqnAgCg8/PeO0KYnweBBOS0qakJ1qxpJPhdShlTaxgGWJYF5XIZbt26pX3f18lkirquc7qhwcwBgMI+ou0DTR4YODHkebLTMIygublZJ5NJcJxyWCqVNOc8Dux5HpRKpYgxptetW6cTiQR1nMqZQqGvY3x8mx4f34aJx8mvOgfHjp0cWLu2KVeplEOtNdu160nYsWMbIMjExN/w008XwXVdZdtJurR05/LRo++2PUzyMQAOEeqcEJrSWoFSmm7YsH6LbdsZzHzPnqfJ7t077/G/fn0SRke/1UIIEkWRc+PG9KUgiCJCiBJC0DB0Dvb3n7zCljXuc631y5Zl0igKY46FEDHnqVSKtLVtx8nGWcC+ACaxadNGaG3dQCYnpyCRSNi2nXrGdZ34XggTgiBojAcUX4QwtVL+vJRefRRF2jAYUUoZ2CMEYyw2i50JiYcuPkLwKrDWQSBDKX2glGJzqdZhvEbiJkvpo1uac5MLYQrGGEcpMmbA0lIJJiaurWSulMIgsLh4ByYnp+NKlVIEJS2EyRnjJsYhZDn5+KW52SwVi97eMPQNrSkPgqgUhkFHXV3dm1IG0fnzPxuJhAmbN2+KM5+dnYezZ88jhSqVStFKxfm9UinvJwTqtDZCrX0gxL68qopyuYOPCpE8l8m0bDQMgwRBEC++1tb1BFU0PT0Dvu9jM+ONWywW3YWFxbeHh0+N3q+kFZniVsxkMtH8vLuTMXEOAHCx6ZaWFm3bNsWGe56PkoilalkJpBZmZ4u6UnEIzofjOB2Dg5+ebm8/zUdG9mMP/nVVoP5pImHTdLr+smmaWwzDSGKLldIkDMPfisXiYwgcl0eIsqwE8zx3f6HQN5LNZo2xsbGoOslE9/b2koYGMaeUPhJ3n9J4/D3PPYNDNDU1dWl2dg5mZmbCYrEIV69OvFUuV96wLAtpUpQaLAzlPAD5CwW3devWWGvL+gMA3B3VTIZyufdlKmV/6TiVLwYGTrTjvVKRQp0jLahz27abCoXjo7nc4XrbTg5LKe+4rvfi0NCpX2ub+YFdhA3D0gYHj59x3fJzDQ1mB1a/PIyATy1V1TluzxADIedISxB4r1SDs9qiu6eC2kHeqhlcwN/Gx8dx4CJCIGmaJlVKmaZpgpSegYGy2axAztG26hcPWO2suuyqTcIyYy67u997nLFkWkoHHzIkDOFKf38e/wGQbDZLkfO7M//fzj9nntn6Liq3FgAAAABJRU5ErkJggg==", "folder": "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAACRUlEQVR4XqVSz0tVQRT+zszc96OnvufzR2pppbioyFqIJQZFtWqZCKUQtIh2gS2jQgqConAt7WoR9F+4LCUoAgVJgwwjNN+7Pr3Pe2fmxFzzmWlB9MEwDHPO+b5zzgf8JwgMar/RXjP7epYqtQrAgRNZHD7XEATf95k/cYyPjBs6NthWW9+Rncw31dSxtswMEkLaoByIxYWlM29GP737m0hlIktCUT5Tnc6a0IABSCkQRiGsoVsnhzvmQCDL8VcMYmIvScQq8UL5RR/7RUOUSidZS8OCBAGMhuYcWjv3XnVPZgshJKSQMMZAeQpfvyxiamJuQvm+j2TKo5a2RtKhhjaaJHuorc5jbX3NuHxPJRCGIYpBAdVVGVeAlxaKZIIoVE6SZYZLjkIN1oQPkzO4M/AI3Z29MozW4QcFDD+7jvzBFDxPgS3YWkssQKLSF5FjR12uHncHHuPhq9uYmZ+GJ5K4OXYN/aeG0Hf0LErlEqSUlbnGCjYhhMBqUEJPz2ncHxzFvZfDsNbiUu8V9PcNYeztA8gtzhjbCji4QZXCIo4f6sbI5adYWJ7H+a6LsGwhRUXw7gq2lEgYa3CktSs+2oSQYgfXdgXOQRsHSFAyVrIJJRMb+3fG/SWu0oIQZL2EsgywpYieTz2BJAnnnTjp5/2t/Bl70hl4ScVSEpEFq5amFlorlWvmPs4LE1pnM0ybGTgz/Q63EUEiHvbKyipS2bRSmcZmf7WwfGFifMmD1vFcldq9Xx3/6zisKpeCl8u838Hyr/gBYUr1ryXDOL4AAAAASUVORK5CYII=", "inbox": "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAACGUlEQVR4XqVSMWtUQRD+Znb3vbtL7uUuiRBDLAKpJI2cpLG4gKWdYOEf0Mq/oKViaSFoayGkEm1EEExlEbSIIIgSPDAXkzuOS/K4u7zb3ZF9yakxIIF8sMXOznzzfTMLnBGU19fv6TqWT1L9FVp9B9T/yVhdXXZn7A/Q3I2VIgb7d5xHicSJiJAHoJkxN1OBZqDZTtEbZOCjdkQkZGJikmd699O30mxt4f784mV2wyw8wnpBUlR4fHsB5SJw9/km1r7uYbyg4LxAaYXWzzYanz+u6f20JSa+uJMkhWmbsTAJeQEmSgqTJSDWwGTZoFopoGAYznsYE0u35Sjr9zMdVIkXbYdDbYeZKCbq9hzsUGGQWURKo5MeoNUdYKZiQi4IJCKewEw5QUCQHk54vnllClPjCrFhEAHXLlVQmx/Dm/VddFKLiA+XFzCay+GFgH7mYZ3g+lIVkQ6SgauLZVyYjtDatzCKIPJneccIgvexmLHyvoOXH7o5oWLgS3OABy+2ThSfUJDPQ4DKmMbTt21sbB9g6AQPX23n9jQHi8fxewYikp/wB0Jnaz0evd7BbFWj0TrItxJWOMob+cgJiNibyPgQ5TBiAEkENDoOG22HyYk4t2cAeBFEJhJmRfBedPn8ORr0esmP75vsbBZWdGjlSElAKB7NPcQVM9K0jygpa6rdemKaW7zU20tDg9PBWhTGKzAJ1k9X8B/8AjLi4gwLMdVCAAAAAElFTkSuQmCC", "account": "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAB8ElEQVR4Xq1Ty2oUQRQ991Z19yRjzDCSCYiDj/hixF38ESFocKHgwp2/MMR/0I2bgAsZ3foDWRhx4UZIxigB3URFiZmH48xU6l6p7nklKAHxQEN3161Tp849lzCCEkAKgCt31wvFeFf3c5bCsu3mdbf/k358/dT9/OJeB+NapAWoKmOF5NLN54scRY8hcrLvfpF4SdeJWeM4Fra5ju+2H2zVlleHeyhlU+D0ndUk5/JvTTJzwXUaKM2XMDdXBDNjb6+JnZ0vUDIwBLh+t/KhtlyvVqtsUwVEml96Ni0R5n2vLYvXruLc2TIRUSox3Ov7tzJerr/xTow11pYB1Dc3rxAPLTCRUwX2mZkLszMURRGpKokqMTPNFo5THEesKmoMueG+TMEA4UARwdraaywsnEGpVAQRo9FoYXv7I1rNNuKpY+R6LvMuGDxJECSEO3vvsLHxHvU6B1J4L7DWwFqb1kziAMFYCSFJ4tG3HVSpyKBtY/yRIEAPH/UXjEz8V/xvgjTKRyIkc1g0UuBdNEjlkZcXAcwhAiXfa4ZwKJmUSIKNBx5FaAERG4ZKc9Sx9GUwTJdv1W6TyT2CynTW8GFeMsXEFt51Hm5dvHE//bFC2bRlyMb5/NKTSjJ14pTvtxUmxAiAV0VsCQ6td0+vv5o06TfsI8rFNLD9BgAAAABJRU5ErkJggg==", "outbox": "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAAB/ElEQVR4XqVSLW8VQRQ9d+bu5/togUcoFAR1iEJNawgfCZZgSPgJdQgECEyDQpDg0TgcohqBIIQUUQSBlGAoLV/hkb73lp3ZnUtmtn2kNAjKSUbM7r3nnHvuAP8J8v1PlsD74bl4B/V++naBHt04nlX94jq5KrdCQiLBFaAAZ+CcgYq7gKvGjSIkWaJJa/WQ11Y/5HOz03fPzh9TpXGg0E6As6D0ECiZRP39DSjKAecgAJgVNtb7eLay/oK/bECSef05n2j3tHECCIEYUn5D+8IScPAUhstXARGE71IjSSJxmwMqftZGeT0RsLUVG1OxrYjN1iark9dYps4z4sPMZ26xGfbZVjVb60Kdc8JKgwJBME0EUhqoh4imzyFfuA3yql5x5jKy04uAHYQaX7uDMUGA+AwY8YlLqL++AqSC1/AZ6N4cVGsqBBsy2sbe/esExco9gFvoXnkMirsoXt6H/fgUKj8CkPZKf3Gw7QIqAkWt4Ci40imIs+b+B8YORCScMYlfmc7CCAKCOE/W1DSnKQ0EisjFCTuBX6MfUAGqhH1+M2SiR2ugvA1SCuIIScqimcjVEJ452qHBsOy+f/tJmcpr7UAgr981F50EIj+7V9BKYfSjQKcTMz1YRNQqDyxs9UeRf6y7UuW0Iaj8n99P2V97kyl0Kqt7QvlX/ALtLtflIbrpXgAAAABJRU5ErkJggg==", "unread": "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAACL0lEQVR4XqVRS2hTQRQ9d+a+fNqk4WlMVWoo1IXgB0x1IWgI2Cq4kkIVu3EnFdSNIN1I3SriwoVUQRAXLQhdVbELUShIsf6tuFLBhVrRtM1Lk7zENzPyXjQYKRb0wCxmmHt+F/hPkD8/PAzO/QNR7hxUQNCMZZ6aYJpudGUoYbcY60wozK6zuIhK0SXBy9vRGmAmxFe3G0voWLWqxzgiRQwKQ1KXsDObQ3J9GtWlIkgKUODGVyRorcCRFtQqJbx6eA8sDIyhJ/zh9UJxU6ZzbuO2bPLt7HOzYcseSu/aAdScug0iQCkg0oba/GfcvXEJ7V3bTdnJ0/tnL78JhCCMUZzZ18fdvQf59vWLPDM+wlCKTWWJlbPAkILfTU/y6PnTvDbdxdmB4xyORNmrKG6k9ZYK6OrejVRHJyZvXsb8l4/oGRgEt9l4PDGKNzNT6DkyiI7NGcB1oZQHYcE0CISQQMlB3E6i7+Qw7o9dxcS1C2hNrEIhP4e+E2cRT62DcgqQ0VaQHw1Ac99SwlRdSMtC79FTmH1wB87CV+w9fAwyFIYuFSGkbFpRg8AYA/iHCMbzAM/D1twBgATglqHdMkiI4B/5/37iF4GWoYhGOGrI8yho3offPhRghf289aX4w5GoISLSGoaTqTjVqm58anxEaOPv/u8ItEmglP8Euz3OHPpedLQn9z+dfmSZGozWK3LAT2KvSZAdS7z4Q3Al/d9R7yGYuNUPif4VvC+D/kPQPwA0Js9X5F7mpwAAAABJRU5ErkJggg==", "read": "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAACMklEQVR4Xo1TwWrbQBCdXa2FbGidUNMYfDE2VAkNhEAIhd6K+wmh/YD+gs/uP/jYi4/Gh1AfDbkEelBCTpUvwURgG5OQg7wRjmRb8k6ZpTLuoSYPRrsazXv7ZhYBbAEi8k6nY2yr+S8QcU38u2cvEkJElpJbrdb7brf7mYiMMWg0GnyrCNmlQsLFxcXX+/t7PwgCdBynAQCC8pvO/gEi6oJarZbv9/s/5vM5Pj8/YxAECSLiYDD41Ww236Ui5HQtkFprt9sfh8PhLRGenp4S3/fVdDpFKWW8Wq3w8fFRXl5efkuJWoQeZPvq6ur7w8NDnCQJ+r6fSCmJuA7KRVGkXfX7/fb5+fkbPZt6vf7q6Ojo59nZ2ScSms1mijHG01lsglxYloW5XI73ej3v5ubmiwjD0Dw4OPhwfX29siyL2bbNDcOA5XKpuSSEiCCEgEwmw0ajEUVSqVQqURS95YPBAAuFwuz09NQwTZM5jgPj8RhM09QkErAsC6SUQN+CIICTkxNjb29PxXEci3w+D3EcczqlWq1CqVSCu7s7mEwmYNs2ZLNZcF2X7MP+/j7s7Ozo/XK5pDaZvrrU5nw+J5tweHgI0+kUPM/TrZTLZSgWi7qVxWIBnHPNIWgBzrmiEEIg6cVxDLu7u3B8fAxKKS1KQkSi+XDOUSnFaBU0uDAMX9PkUzdUmCSJXilIkE7dBL0rpYTIZrOB67o1z/My1AINLgWJaJsbOQLlKSel/P2iH2wb/gDn9kUvyJRTQQAAAABJRU5ErkJggg==", "clip": "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAACF0lEQVR4XoVTv4sTQRj95kc22SL+yl8glyr2coWQQuTSXeOGZTZEOBsxBsFWdFmwtrhOi0DOpAipgoVyXTpLq1QiHMQQUOQqMbMz38gXsiE/UB8MzMx+89773uwA/AO1Wi0fBMHVjRK2W853N+I4Xu5FUfSiVCrNPM+bNRqNM6XU9VXtFsnWIggCMRwObRiGrwqFwnOt9RPn3LdcLndqrb0ol8tVIkmSBDPhTQJSxmazeeCc+6K1PhoMBudUeHx8fK1YLP4AgJNer/euWq2K8Xhs6Nu6hcy6MeautfY7HVZKJWEY3hqNRpfW2o+IeB8AXKvVcpmDjICcYLvdzgPAQwD4AADM87yXQogDmgPAe875YaPRuFmv1zETXDugvubzeYFzfhsA3pLSYrHQAPCb5saYPiLecM5VaD2ZTJbtb92C53kOETXnnJwQJCJmOXkAYBljRLrG3jUSqTHLfPbgnGM0/kcAjDG7KkLO+TIwrTVd3Tq83RA3gUIIn0KSUlILkkL0fT/POReMsS3Xey0IITxr7TMKFRGPfN//vFJ+zBi7EEJ8IvLhcLj8mTICssan0+kvY8yJlPJeFEWH/X7/vNPpzKIouiKlfIqIb7rd7uXq3LKdrUCImZSVUqdSylaapmeMsZ+c8weI+DVN0zuVSsUkSUKH9wkIcRzLJEmMUioQQjxCRHqNA631a3onK9G9MHex92z/hj9NouXXuqwYeAAAAABJRU5ErkJggg==", "flag": "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAABvElEQVR4Xp1TwUocQRB91TXjimsi7NWAAdeD60EECXjypkJEEFwvfoPkkEtu4iXgT4TkPJfgDyQGIqKCIroeAtH1pBhBJO7M6HSX1MQdXNk16qObprvrvVfd1U1oDfo2Osq6/X1lxS0C7oFYoDg/n5ubnPywMzg4/adYfNUkWAU9KZd5ATD1fQLSLqVyuTAUx2cfq1VIFNUsUYWBnwz8MMZsdlcqR80y8OqL7PsiUXR6kSSFF0BHzpjhHNGwFXl36dzl7/7+HQOsMbAlzm3bKPr1ulqNM4FbeETEDnChcxKKWF3PGZMvMI9YYOTc2l0xZilqbz8EcHVfAKJNxAkRdzKzT4SatSenSfKVjfnUs7+/fvcoDQJK9omoy/O8vyK4Flm1zn1O4ni59+DgRIkCUACYWSDNLhO48H0xIkzAcejc8hXzl769vdW6m94+gkDoXzlT8t1K4M3ExMuZqanr9+PjbzMSQErUsdUbyOpZ0Bshkt18Pk5rXSq1ESAUBFbH/woo1CZvLSupMjDQkOajBBSOqKVbM2RHeC7uCzzJXdEgQERtRPSkrDQ4dQ3DsGatHRORDZ0HQfDw973FDfK2tqBuNONMAAAAAElFTkSuQmCC", "flag_off": "iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAYAAAAf8/9hAAABlUlEQVR4XpVSy2rCUBCdid5YhFKELlqQlK66yKqILnTlR5h9d/6FZt8f8Bfc+Qv1kQT8AKWFUoqFliqlUCLp7UyZYCC+WjxwF3PnzjlnZi7AP2i1WoYcZsZdT+NLSSIie553g4gLrfUkn88ver3e3HVdShcKmcTJfUJgICJ5njdh5ttsNttn5iIRmYi4JKJ3Zn6dzWZzx3F+0oTZdCDqAPBSqVSmADBlZmM0Gp0S0blSyrYsC4MgCInoSyn1UCqVwjUCAMggohKbtm1L7rtWq70BgBwYj8eW1voaEU9M03wGgC0CAa76iyQYDAbHmUzmEhHPtNafRNSvVqviNMaaAxmmYRhLSQyHwwvTNItRFB1JW2EY3tXr9TgnDl3XZZn/ZguaiK583/+QtSil7svlcmw/KWy327Kytc2Icrwa3/eDIAia3W7XTA0X9/0BQVy4sYknx3GiTqejVoWiKHZ3YouAiHLyslAo0F+FCbYIZDD71HZhF8FB2CQ4SH1riMycQ8SDXCX/IFFuaq0fhbnRaKzveg9+AfQpvFxtRSCCAAAAAElFTkSuQmCC"}
APP = "Gmail Offline"


def clean_profile(name):
    """Název dalšího účtu (profilu): jen písmena, číslice, pomlčka a podtržítko."""
    return re.sub(r"[^\w-]", "", (name or "").strip().replace(" ", "_").replace("@", "_").replace(".", "_"))[:30]


def _profile_from_argv():
    if "--profile" in sys.argv:
        i = sys.argv.index("--profile")
        if i + 1 < len(sys.argv):
            return clean_profile(sys.argv[i + 1])
    return ""


PROFILE = _profile_from_argv()              # v69: prázdné = hlavní účet; jinak další účet s vlastními daty
DATA_ROOT = os.environ.get("APPDATA", os.path.expanduser("~"))
DATA_DIR = os.path.join(DATA_ROOT, "GmailOffline" + (f"_{PROFILE}" if PROFILE else ""))
TITLE_SUFFIX = f" – {PROFILE}" if PROFILE else ""


PROFILE_COLORS = {"red": "Červená", "orange": "Oranžová", "green": "Zelená", "purple": "Fialová"}


def profile_dir(name):
    return os.path.join(DATA_ROOT, "GmailOffline" + (f"_{name}" if name else ""))


def profile_color(name):
    """Barva ikony dalšího účtu (soubor barva.txt v jeho složce); výchozí je červená."""
    try:
        with open(os.path.join(profile_dir(name), "barva.txt"), encoding="utf-8") as f:
            color = f.read().strip()
    except OSError:
        color = ""
    return color if color in PROFILE_COLORS else "red"


def profile_icon(name):
    """Cesta k ikoně účtu: hlavní účet modrá, další účty barevná (když soubor chybí, modrá)."""
    folder = os.path.dirname(os.path.abspath(sys.argv[0]))
    if name:
        path = os.path.join(folder, f"gmail_offline_{profile_color(name)}.ico")
        if os.path.exists(path):
            return path
    return os.path.join(folder, "gmail_offline.ico")


def list_profiles():
    """Názvy už založených dalších účtů."""
    try:
        return sorted(n[len("GmailOffline_"):] for n in os.listdir(DATA_ROOT)
                      if n.startswith("GmailOffline_") and os.path.isdir(os.path.join(DATA_ROOT, n)))
    except OSError:
        return []
DB_PATH = os.path.join(DATA_DIR, "posta.db")
CFG_PATH = os.path.join(DATA_DIR, "nastaveni.json")
OUT_DIR = os.path.join(DATA_DIR, "odchozi")
FIRST_SYNC_LIMIT = 300          # kolik nejnovějších zpráv stáhnout z každého štítku při první synchronizaci
FETCH_BATCH = 25
IMAP_HOST, IMAP_PORT = "imap.gmail.com", 993
SMTP_HOST, SMTP_PORT = "smtp.gmail.com", 465
# Gmailové systémové složky, které se ve výchozím stavu nesynchronizují (dají se zapnout ve "Štítky a podpisy")
SKIP_FLAGS = {"\\all", "\\junk", "\\trash", "\\flagged", "\\important"}
OUTBOX = "__OUTBOX__"
SEPARATOR = "- " * 30          # přerušovaná čára mezi podpisem a citovanou zprávou


def sig_title(raw, name):
    """Hezký název složky v nabídce podpisů: INBOX/AceIT -> Doručená pošta / AceIT."""
    if raw.upper() == "INBOX":
        return "Doručená pošta"
    return re.sub(r"^INBOX/", "Doručená pošta / ", name).replace("/", " / ").replace("  ", " ")


def quote_lines(text):
    """Citace: '> ' před každým řádkem, řady prázdných řádků sloučené do jednoho."""
    out, empty = [], 0
    for line in (text or "").strip().splitlines():
        if line.strip():
            empty = 0; out.append("> " + line)
        else:
            empty += 1
            if empty == 1:
                out.append(">")
    return "\n".join(out)


# ============================================================ nastavení a databáze
def load_cfg():
    cfg = {"name": "", "email": "", "password": "", "interval": 3, "drafts_interval": 1, "headers_only": True}
    try:
        with open(CFG_PATH, encoding="utf-8") as f:
            cfg.update(json.load(f))
    except Exception:
        pass
    if not cfg.get("v22_interval"):            # jednorázově: kontrola pošty z 10 na 3 minuty
        if cfg.get("interval") == 10:
            cfg["interval"] = 3
        cfg["v22_interval"] = True
    return cfg


def save_cfg(cfg):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(CFG_PATH, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)


def db(timeout=30):
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)
    con = sqlite3.connect(DB_PATH, timeout=timeout)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA synchronous=NORMAL")      # rychlejší zápis, ve WAL režimu bezpečné
    con.execute("PRAGMA temp_store=MEMORY")
    con.execute("PRAGMA cache_size=-16000")       # 16 MB mezipaměť – svižnější seznamy a hledání
    con.executescript("""
    CREATE TABLE IF NOT EXISTS labels(
        raw TEXT PRIMARY KEY, name TEXT, sync INTEGER DEFAULT 1,
        signature TEXT DEFAULT '', use_sig INTEGER DEFAULT 1,
        uidvalidity INTEGER DEFAULT 0, last_uid INTEGER DEFAULT 0, special TEXT DEFAULT '');
    CREATE TABLE IF NOT EXISTS messages(
        id INTEGER PRIMARY KEY, label TEXT, uid INTEGER, msgid TEXT, sender TEXT,
        recipients TEXT, cc TEXT, subject TEXT, date TEXT, ts REAL, body TEXT,
        attachments TEXT, raw BLOB, seen INTEGER DEFAULT 0, UNIQUE(label, uid));
    CREATE INDEX IF NOT EXISTS ix_msg_label ON messages(label, ts);
    CREATE TABLE IF NOT EXISTS outbox(
        id INTEGER PRIMARY KEY, label TEXT, to_addr TEXT, cc TEXT, bcc TEXT, subject TEXT,
        body TEXT, in_reply_to TEXT, refs TEXT, attachments TEXT, created TEXT, error TEXT DEFAULT '');
    CREATE TABLE IF NOT EXISTS pending_seen(label TEXT, uid INTEGER, PRIMARY KEY(label, uid));
    CREATE TABLE IF NOT EXISTS filters(
        id INTEGER PRIMARY KEY, f_from TEXT DEFAULT '', f_to TEXT DEFAULT '', f_subject TEXT DEFAULT '',
        has_words TEXT DEFAULT '', not_words TEXT DEFAULT '', has_att INTEGER DEFAULT 0,
        size_op TEXT DEFAULT 'větší než', size_mb REAL DEFAULT 0,
        add_label TEXT DEFAULT '', skip_inbox INTEGER DEFAULT 0, mark_read INTEGER DEFAULT 0,
        star INTEGER DEFAULT 0, important INTEGER DEFAULT 0, forward_to TEXT DEFAULT '',
        trash INTEGER DEFAULT 0, active INTEGER DEFAULT 1, ord INTEGER DEFAULT 0);
    CREATE TABLE IF NOT EXISTS actions(id INTEGER PRIMARY KEY, kind TEXT, label TEXT, uid INTEGER, data BLOB);
    CREATE TABLE IF NOT EXISTS folder_order(iid TEXT PRIMARY KEY, pos INTEGER);
    CREATE TABLE IF NOT EXISTS signatures(id INTEGER PRIMARY KEY, name TEXT, text TEXT);
    CREATE TABLE IF NOT EXISTS invoices(msgid TEXT PRIMARY KEY, label TEXT, uid INTEGER, folder TEXT, files TEXT, saved TEXT);
    CREATE TABLE IF NOT EXISTS reminders(id INTEGER PRIMARY KEY, due REAL, text TEXT, msg_id INTEGER DEFAULT 0,
        sound INTEGER DEFAULT 1, done INTEGER DEFAULT 0, created TEXT);
    CREATE TABLE IF NOT EXISTS identities(
        id INTEGER PRIMARY KEY, name TEXT, email TEXT, mode TEXT DEFAULT 'gmail',
        smtp_host TEXT DEFAULT 'smtp.gmail.com', smtp_port INTEGER DEFAULT 465, smtp_user TEXT DEFAULT '',
        smtp_pass TEXT DEFAULT '', is_default INTEGER DEFAULT 0);
    """)
    for table, col, decl in (("labels", "identity_id", "INTEGER DEFAULT 0"), ("outbox", "from_id", "INTEGER DEFAULT 0"),
                             ("filters", "source", "TEXT DEFAULT 'local'"), ("filters", "never_spam", "INTEGER DEFAULT 0"),
                             ("labels", "server_count", "INTEGER DEFAULT -1"), ("labels", "fetch_all", "INTEGER DEFAULT 0"),
                             ("labels", "sig_id", "INTEGER DEFAULT 0"), ("identities", "sig_id", "INTEGER DEFAULT 0"),
                             ("outbox", "html", "TEXT DEFAULT ''"), ("outbox", "inline", "TEXT DEFAULT '[]'"),
                             ("messages", "full", "INTEGER DEFAULT 1"), ("messages", "size", "INTEGER DEFAULT 0"),
                             ("messages", "translation", "TEXT DEFAULT ''"),
                             ("labels", "auto_months", "INTEGER DEFAULT 0"), ("labels", "auto_last", "TEXT DEFAULT ''"),
                             ("labels", "color", "TEXT DEFAULT ''"),
                             ("labels", "modseq", "INTEGER DEFAULT 0"), ("labels", "uidnext", "INTEGER DEFAULT 0"),
                             ("labels", "checked", "REAL DEFAULT 0")):
        if col not in [r[1] for r in con.execute(f"PRAGMA table_info({table})")]:
            con.execute(f"ALTER TABLE {table} ADD COLUMN {col} {decl}")
            con.commit()
    migrate_signatures(con)
    if "flagged" not in [r[1] for r in con.execute("PRAGMA table_info(messages)")]:
        con.execute("ALTER TABLE messages ADD COLUMN flagged INTEGER DEFAULT 0")
        con.commit()
    cols = [r[1] for r in con.execute("PRAGMA table_info(outbox)")]
    if "draft_label" not in cols:
        con.execute("ALTER TABLE outbox ADD COLUMN draft_label TEXT DEFAULT ''")
        con.execute("ALTER TABLE outbox ADD COLUMN draft_uid INTEGER DEFAULT 0")
        con.commit()
    return con


# ============================================================ pomocné funkce pro poštu
def imap_utf7_decode(s):
    """Názvy složek v IMAP jsou v 'modified UTF-7' (např. &AWE-títek = Štítek)."""
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == "&":
            j = s.find("-", i)
            if j == -1:
                out.append(s[i:]); break
            if j == i + 1:
                out.append("&")
            else:
                b = s[i + 1:j].replace(",", "/")
                b += "=" * (-len(b) % 4)
                try:
                    out.append(base64.b64decode(b).decode("utf-16-be"))
                except Exception:
                    out.append(s[i:j + 1])
            i = j + 1
        else:
            out.append(c); i += 1
    return "".join(out)


def imap_utf7_encode(s):
    out, buf = [], []
    def flush():
        if buf:
            b = base64.b64encode("".join(buf).encode("utf-16-be")).decode().rstrip("=").replace("/", ",")
            out.append("&" + b + "-"); buf.clear()
    for c in s:
        if 0x20 <= ord(c) <= 0x7e:
            flush(); out.append("&-" if c == "&" else c)
        else:
            buf.append(c)
    flush()
    return "".join(out)


def display_name(raw):
    if raw.upper() == "INBOX":
        return "Doručená pošta"
    n = imap_utf7_decode(raw)
    for p in ("[Gmail]/", "[Google Mail]/"):
        if n.startswith(p):
            n = n[len(p):]
    return n


def imap_quote(raw):
    return '"' + raw.replace("\\", "\\\\").replace('"', '\\"') + '"'


LIST_RE = re.compile(r'\((?P<flags>[^)]*)\)\s+(?P<delim>"[^"]*"|NIL)\s+(?P<name>.+)$')


def parse_list_item(item):
    if isinstance(item, tuple):          # název poslaný jako literál
        head = item[0].decode("utf-8", "replace")
        m = LIST_RE.match(head.rsplit("{", 1)[0] + "X")
        if not m:
            return None
        return m.group("flags").lower().split(), item[1].decode("utf-8", "replace")
    if item is None:
        return None
    line = item.decode("utf-8", "replace")
    m = LIST_RE.match(line)
    if not m:
        return None
    name = m.group("name").strip()
    if name.startswith('"') and name.endswith('"'):
        name = name[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    return m.group("flags").lower().split(), name


def split_address_field(text):
    """Rozdělí pole Komu/Kopie na jednotlivé příjemce. Čárka ve jménu bez uvozovek
    („Pekařová Klára, MUDr. <x@y.cz>“) adresu nerozdělí – dělí se jen za částí, která obsahuje @."""
    parts, current, in_quotes, in_angle = [], "", False, False
    for char in str(text or ""):
        if char == '"' and not in_angle:
            in_quotes = not in_quotes
        elif char == "<" and not in_quotes:
            in_angle = True
        elif char == ">" and not in_quotes:
            in_angle = False
        if char in ",;" and not in_quotes and not in_angle and "@" in current:
            parts.append(current.strip()); current = ""
            continue
        current += char
    if current.strip():
        parts.append(current.strip())
    return [part for part in parts if part.strip(" ,;")]


def normalize_addresses(text):
    """Adresy do hlavičky e-mailu – jména s čárkou dá do uvozovek, aby se adresa nerozdělila."""
    return ", ".join(display_addr(name, address) for name, address in addrs(text))


def addrs(*values):
    """Seznam (jméno, adresa) z polí adres; snese prázdná pole i čárky ve jménech."""
    out = []
    for v in values:
        if not v or not str(v).strip():
            continue
        for part in split_address_field(v):
            angle = re.search(r"<([^<>]+)>\s*$", part)
            if angle:                                  # „Jméno, s čárkou <adresa>“ – jméno beze změny
                name, address = part[:angle.start()].strip().strip('"').strip(), angle.group(1).strip()
                if "=?" in name:
                    name = dh(name)
                out.append((name, address))
                continue
            name, address = parseaddr(part)
            if not address or ("@" not in address and "<" in part):
                name, address = parseaddr(part.replace(",", " "))
            if address:
                name = name.strip().strip(",").strip()
                out.append((name, address))
    return out


def dh(v):
    if not v:
        return ""
    try:
        return str(make_header(decode_header(str(v))))
    except Exception:
        return str(v)


def fix8(v):
    """Hlavička s diakritikou bez kódování (8bit) -> správný text (UTF-8, jinak Windows-1250)."""
    if not isinstance(v, str):
        return v
    if any("\udc80" <= c <= "\udcff" for c in v):
        b = v.encode("ascii", "surrogateescape")
        try:
            return b.decode("utf-8")
        except UnicodeDecodeError:
            return b.decode("cp1250", "replace")
    return v


def hget(msg, name):
    """Bezpečné čtení hlavičky (i nestandardní 8bit)."""
    for k, v in getattr(msg, "_headers", []):
        if k.lower() == name.lower():
            return dh(fix8(v)).replace("\r", "").replace("\n", " ").strip()
    return ""


def att_name(part):
    for h in ("Content-Disposition", "Content-Type"):
        raw = hget(part, h)
        m = re.search(r'(?:file)?name\*?=\s*"?([^";]+)"?', raw, re.I) if raw else None
        if m and not raw.lower().count("*="):
            return dh(m.group(1))
    try:
        fn = part.get_filename()
    except Exception:
        fn = None
    return dh(fn) if fn else ""


GOOGLE_REDIRECT = re.compile(r"https?://(?:www\.)?google\.[a-z.]+/url\?(?:[^\s]*?&)?q=([^&\s]+)[^\s,;)<>\]]*", re.I)


def clean_links(text):
    """Gmail přepisuje odkazy na https://www.google.com/url?q=http://example.cz&… – vrátí původní example.cz."""
    if not text or "url?" not in text:
        return text
    from urllib.parse import unquote
    def fix(m):
        url = unquote(m.group(1))
        bare = re.match(r"^https?://([^/\s]+)/?$", url)
        return bare.group(1) if bare else url
    return GOOGLE_REDIRECT.sub(fix, text)


URL_RE = re.compile(r"""(?:https?://|www\.)[^\s<>"'\]\)]+""", re.I)


def looks_like_html(t):
    return bool(t) and len(re.findall(r"(?i)<(p|div|td|tr|table|br|span|a|h\d)\b", t)) >= 3


def html_to_text(h):
    h = re.sub(r"(?s)<!--.*?-->", "", h)
    h = re.sub(r"(?is)<(script|style|head|title)\b.*?</\1>", "", h)
    h = re.sub(r"(?i)<br\s*/?>", "\n", h)
    h = re.sub(r"(?i)<(h\d)[^>]*>", "\n\n", h)
    h = re.sub(r"(?i)</(p|div|tr|li|h\d|table|blockquote|ul|ol)>", "\n", h)
    h = re.sub(r"(?i)</t[dh]>", "  ", h)
    h = re.sub(r"(?i)<img[^>]*alt=[\"']([^\"']+)[\"'][^>]*>", r"[\1]", h)
    h = re.sub(r"(?i)<li[^>]*>", " • ", h)
    h = re.sub(r"(?i)<a [^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", r"\2 [\1]", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    h = re.sub(r"[ \t\xa0]+", " ", h)
    h = re.sub(r" *\n *", "\n", h)
    h = re.sub(r"\n\s*\n\s*\n+", "\n\n", h)
    return h.strip()


def part_text(part):
    try:
        payload = part.get_payload(decode=True) or b""
    except Exception:
        payload = b""
    if not isinstance(payload, bytes):
        payload = str(payload).encode("utf-8", "replace")
    try:
        cs = part.get_content_charset() or "utf-8"
    except Exception:
        cs = "utf-8"
    try:
        return payload.decode(cs, errors="replace")
    except LookupError:
        return payload.decode("utf-8", errors="replace")


def iter_attachments(msg):
    for part in msg.walk():
        if part.is_multipart():
            continue
        disp = hget(part, "Content-Disposition").lower()
        fn = att_name(part) if ("name" in disp or "attachment" in disp or "name" in hget(part, "Content-Type").lower()) else ""
        if fn or "attachment" in disp:
            yield (fn or "priloha.bin"), part


def parse_message(raw):
    msg = email.message_from_bytes(raw)
    plain = htm = None
    for part in msg.walk():
        if part.is_multipart():
            continue
        disp = hget(part, "Content-Disposition").lower()
        if "attachment" in disp or (("name" in disp or "name" in hget(part, "Content-Type").lower())
                                    and part.get_content_maintype() != "text"):
            continue
        ct = part.get_content_type()
        if ct == "text/plain" and plain is None:
            plain = part_text(part)
        elif ct == "text/html" and htm is None:
            htm = part_text(part)
    if plain is not None and looks_like_html(plain):        # odesílatel poslal HTML jako prostý text
        plain = None if htm else html_to_text(plain)
    if plain is not None and not plain.strip() and htm:
        plain = None
    body = clean_links(plain if plain is not None else html_to_text(htm or ""))
    try:
        dt = parsedate_to_datetime(hget(msg, "Date"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=datetime.timezone.utc)
        ts, ds = dt.timestamp(), dt.astimezone().strftime("%d.%m.%Y %H:%M")
    except Exception:
        ts, ds = 0, ""
    return {
        "msgid": hget(msg, "Message-ID"),
        "sender": hget(msg, "From"), "recipients": hget(msg, "To"), "cc": hget(msg, "Cc"),
        "subject": hget(msg, "Subject") or "(bez předmětu)", "date": ds, "ts": ts,
        "body": body.replace("\r\n", "\n"),
        "attachments": json.dumps([n for n, _ in iter_attachments(msg)], ensure_ascii=False),
    }


def log_error(where, exc=None):
    try:
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(os.path.join(DATA_DIR, "chyba.log"), "a", encoding="utf-8") as f:
            f.write(f"\n--- {datetime.datetime.now():%d.%m.%Y %H:%M:%S} {where}\n{traceback.format_exc() if exc else ''}")
    except Exception:
        pass


def migrate_signatures(con):
    """v18: dosavadní podpisy složek převede do seznamu pojmenovaných podpisů (jen jednou)."""
    if con.execute("SELECT COUNT(*) FROM signatures").fetchone()[0]:
        return
    texts = []
    for r in con.execute("SELECT DISTINCT signature FROM labels WHERE signature IS NOT NULL"):
        t = (r["signature"] or "").strip()
        if t and t not in texts:
            texts.append(t)
    names = set()
    for t in texts:
        first = next((l.strip() for l in t.splitlines() if l.strip()), "Podpis")[:40]
        name, k = first, 2
        while name in names:
            name = f"{first} ({k})"; k += 1
        names.add(name)
        sid = con.execute("INSERT INTO signatures(name,text) VALUES(?,?)", (name, t)).lastrowid
        con.execute("UPDATE labels SET sig_id=? WHERE TRIM(signature)=? AND use_sig=1", (sid, t))
    con.commit()


def signatures_list(con):
    return con.execute("SELECT * FROM signatures ORDER BY name COLLATE NOCASE").fetchall()


def signature_text(con, sid):
    r = con.execute("SELECT text FROM signatures WHERE id=?", (sid or 0,)).fetchone()
    return (r["text"] or "").rstrip() if r else ""


THEMES = {
    "light": {"bg": "#f3f4f6", "panel": "#ffffff", "fg": "#1f2328", "muted": "#6b7280", "border": "#d8dce2",
              "stripe": "#f7f8fa", "head": "#eef0f3", "card": "#f8fafc", "unread_fg": "#0f172a"},
    "dark": {"bg": "#1b1d21", "panel": "#24272c", "fg": "#e5e7eb", "muted": "#9ca3af", "border": "#3a3f47",
             "stripe": "#2a2d33", "head": "#2c3036", "card": "#2a2e34", "unread_fg": "#ffffff"},
}
ACCENTS = {"Modrá": "#2563eb", "Zelená": "#16a34a", "Fialová": "#7c3aed", "Oranžová": "#ea580c",
           "Červená": "#dc2626", "Tyrkysová": "#0891b2", "Šedá": "#475569"}
DENSITIES = {"Kompaktní": (22, 9), "Normální": (28, 10), "Vzdušná": (34, 11)}
CZ_WEEKDAYS = ("po", "út", "st", "čt", "pá", "so", "ne")


def display_sender(sender):
    """V seznamu stačí jméno odesílatele (adresa je v hlavičce zprávy)."""
    name, address = parseaddr(sender or "")
    return name or address or sender or ""


def blend_colors(color, base, ratio):
    """Smíchá barvu s pozadím (ratio = podíl barvy) – jemné podbarvení řádku."""
    try:
        first = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
        second = [int(base[i:i + 2], 16) for i in (1, 3, 5)]
    except (ValueError, IndexError, TypeError):
        return base
    return "#" + "".join(f"{round(a * ratio + b * (1 - ratio)):02x}" for a, b in zip(first, second))


def friendly_date(ts, fallback="", now=None):
    """Datum v seznamu: dnes jen čas, včera, den v týdnu, jinak datum."""
    try:
        moment = datetime.datetime.fromtimestamp(float(ts))
    except (TypeError, ValueError, OSError, OverflowError):
        return fallback
    now = now or datetime.datetime.now()
    days = (now.date() - moment.date()).days
    if days == 0:
        return moment.strftime("%H:%M")
    if days == 1:
        return "včera " + moment.strftime("%H:%M")
    if 1 < days < 7:
        return CZ_WEEKDAYS[moment.weekday()] + " " + moment.strftime("%H:%M")
    if moment.year == now.year:
        return f"{moment.day}. {moment.month}."
    return f"{moment.day}. {moment.month}. {moment.year}"


LOGIN_CODE_RE = re.compile(
    r"(?i)(?:k[óo]d|code|pin|otp|heslo|password|ov[ěe][řr]ovac\w*|verification|potvrzovac\w*)[^0-9]{0,40}?\b(\d{4,8})\b")


def find_login_code(text):
    """Jednorázový kód (např. ověřovací kód 123456) – pro tlačítko Kopírovat kód."""
    for match in LOGIN_CODE_RE.finditer((text or "")[:3000]):
        if not re.fullmatch(r"(19|20)\d\d", match.group(1)):
            return match.group(1)
    return ""


TRACKING_PARAMS = re.compile(r"^(utm_\w+|fbclid|gclid|dclid|msclkid|mc_eid|mc_cid|_hsenc|_hsmi|mkt_tok|yclid|igshid)$", re.I)


def strip_tracking_params(url):
    from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
    try:
        parts = urlsplit(url)
        kept = [(key, value) for key, value in parse_qsl(parts.query, keep_blank_values=True) if not TRACKING_PARAMS.match(key)]
        return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(kept), parts.fragment))
    except ValueError:
        return url


TRACKING_PIXEL_RE = re.compile(r"<img\b[^>]*?(?:width\s*=\s*[\"']?[01](?:px)?[\"'\s>/]|height\s*=\s*[\"']?[01](?:px)?[\"'\s>/]"
                               r"|display\s*:\s*none)[^>]*>", re.I)
REMOTE_IMG_RE = re.compile(r"(<img\b[^>]*?)\ssrc\s*=\s*([\"'])(https?://[^\"']+)\2", re.I)


def block_remote_images(htm):
    """Odstraní sledovací pixely a obrázky z internetu nahradí – dají se zobrazit tlačítkem."""
    htm = TRACKING_PIXEL_RE.sub("", htm)
    blocked = len(REMOTE_IMG_RE.findall(htm))
    htm = REMOTE_IMG_RE.sub(lambda match: f'{match.group(1)} data-src={match.group(2)}{match.group(3)}{match.group(2)}', htm)
    return htm, blocked


def html_for_browser(raw, header="", block_remote=False):
    """HTML verze zprávy pro prohlížeč – vložené obrázky (cid:) převedené do souboru."""
    msg = email.message_from_bytes(raw)
    htm, cids = None, {}
    for part in msg.walk():
        if part.is_multipart():
            continue
        ct = part.get_content_type()
        cid = (part.get("Content-ID") or "").strip("<> ")
        if cid and ct.startswith("image/"):
            data = part.get_payload(decode=True) or b""
            cids[cid] = f"data:{ct};base64," + base64.b64encode(data).decode()
        elif ct == "text/html" and htm is None:
            htm = part_text(part)
        elif ct == "text/plain" and htm is None and looks_like_html(part_text(part)):
            htm = part_text(part)
    if htm is None:
        p = parse_message(raw)
        htm = "<pre style='white-space:pre-wrap;font-family:Segoe UI,Arial;font-size:11pt'>" + html.escape(p["body"]) + "</pre>"
    for cid, uri in cids.items():
        htm = htm.replace(f"cid:{cid}", uri)
    banner = ""
    if block_remote:
        htm, blocked = block_remote_images(htm)
        if blocked:
            banner = ('<div id="imgbar" style="font-family:Segoe UI,Arial;font-size:10pt;background:#fff7e6;'
                      'border:1px solid #f0c36d;border-radius:6px;padding:8px 12px;margin:0 0 12px">'
                      f'🛡 Obrázky z internetu ({blocked}) jsou skryté – odesílatel tak nepozná, že jste zprávu otevřeli. '
                      '<button onclick="document.querySelectorAll(\'img[data-src]\').forEach(function(i){i.src=i.dataset.src;});'
                      'document.getElementById(\'imgbar\').remove();" style="margin-left:8px">Zobrazit obrázky</button></div>')
    head = ('<meta charset="utf-8"><div style="font-family:Segoe UI,Arial;font-size:10pt;background:#f2f4f7;'
            'border-bottom:1px solid #ccd;padding:10px 14px;margin:-8px -8px 12px">' +
            html.escape(header).replace("\n", "<br>") + "</div>")
    return head + banner + htm


def html_for_print(items):
    """Stránka k tisku: jedna nebo více zpráv (každá na nové stránce), po otevření se sama vytiskne.
    items = [(hlavička: list dvojic, tělo HTML)]"""
    css = ("body{font-family:Segoe UI,Arial,sans-serif;font-size:11pt;color:#000;margin:18px}"
           ".msg{page-break-after:always}.msg:last-child{page-break-after:auto}"
           "table.h{border-collapse:collapse;margin-bottom:10px;width:100%}"
           "table.h td{padding:2px 8px 2px 0;vertical-align:top;font-size:10pt}"
           "table.h td.k{font-weight:bold;white-space:nowrap;width:1%}"
           "h1{font-size:14pt;margin:0 0 8px}hr{border:0;border-top:1px solid #888;margin:8px 0 12px}"
           "pre{white-space:pre-wrap;font-family:Segoe UI,Arial,sans-serif;font-size:11pt;margin:0}"
           "img{max-width:100%}@media print{body{margin:0}}")
    out = [f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Tisk – {APP}</title><style>{css}</style></head><body>']
    for title, rows, body in items:
        out.append('<div class="msg"><h1>' + html.escape(title or "(bez předmětu)") + '</h1><table class="h">')
        for k, v in rows:
            if v:
                out.append(f'<tr><td class="k">{html.escape(k)}</td><td>{html.escape(v)}</td></tr>')
        out.append("</table><hr>" + body + "</div>")
    out.append("<script>window.onload=function(){setTimeout(function(){window.print();},300);};</script></body></html>")
    return "".join(out)


def print_body(raw, translation=None):
    """Tělo zprávy pro tisk: HTML verze (s obrázky), nebo text; případně překlad."""
    if translation:
        return "<p><b>🌐 Překlad do češtiny</b></p><pre>" + html.escape(translation) + "</pre>"
    full = html_for_browser(raw)
    return full.split("</div>", 1)[1] if "</div>" in full else full


DND_OPTIONS = (("30 minut", 30), ("1 hodinu", 60), ("2 hodiny", 120), ("4 hodiny", 240), ("8 hodin", 480),
               ("do zítřka 7:00", "tomorrow"), ("dokud ho nevypnu", "forever"))
DAY_NAMES = ("Po", "Út", "St", "Čt", "Pá", "So", "Ne")


def dnd_until_for(choice, now=None):
    now = now or datetime.datetime.now()
    if choice == "forever":
        return -1
    if choice == "tomorrow":
        return (now + datetime.timedelta(days=1)).replace(hour=7, minute=0, second=0, microsecond=0).timestamp()
    return (now + datetime.timedelta(minutes=int(choice))).timestamp()


def is_dnd_active(cfg, now=None):
    until = cfg.get("dnd_until") or 0
    if until == -1:
        return True
    return bool(until) and (now or time.time()) < until


def parse_hhmm(text, fallback):
    match = re.match(r"^\s*(\d{1,2})(?:[:.](\d{2}))?\s*$", str(text or ""))
    if not match or int(match.group(1)) > 24 or int(match.group(2) or 0) > 59:
        return fallback
    return int(match.group(1)) * 60 + int(match.group(2) or 0)


def is_within_notify_times(cfg, now=None):
    if not cfg.get("notify_times_on"):
        return True
    now = now or datetime.datetime.now()
    days = cfg.get("notify_days", [0, 1, 2, 3, 4])
    start_minutes = parse_hhmm(cfg.get("notify_from"), 7 * 60)
    end_minutes = parse_hhmm(cfg.get("notify_to"), 19 * 60)
    current_minutes = now.hour * 60 + now.minute
    if start_minutes <= end_minutes:
        return now.weekday() in days and start_minutes <= current_minutes < end_minutes
    if current_minutes >= start_minutes:
        return now.weekday() in days
    return (now.weekday() - 1) % 7 in days and current_minutes < end_minutes


def url_host(url):
    from urllib.parse import urlparse
    try:
        return (urlparse(url).hostname or "").lower()
    except ValueError:
        return ""


def is_trusted_host(host, trusted_hosts):
    return any(host == trusted or host.endswith("." + trusted) for trusted in trusted_hosts if trusted)


def parse_invitation(raw_message):
    """Najde ve zprávě pozvánku (text/calendar nebo příloha .ics) a vrátí údaje první události, jinak None."""
    if not raw_message or b"BEGIN:VCALENDAR" not in raw_message:
        return None
    calendar_text = ""
    try:
        for part in email.message_from_bytes(raw_message).walk():
            filename = (part.get_filename() or "").lower()
            if part.get_content_type() == "text/calendar" or filename.endswith(".ics"):
                payload = part.get_payload(decode=True) or b""
                calendar_text = payload.decode(part.get_content_charset() or "utf-8", "replace")
                if "BEGIN:VEVENT" in calendar_text:
                    break
    except Exception:
        return None
    if "BEGIN:VEVENT" not in calendar_text:
        return None
    unfolded = re.sub(r"\r?\n[ \t]", "", calendar_text)          # pokračovací řádky ICS
    event_text = unfolded.split("BEGIN:VEVENT", 1)[1].split("END:VEVENT", 1)[0]
    fields = {}
    for line in event_text.splitlines():
        if ":" not in line:
            continue
        key_part, value = line.split(":", 1)
        key, *params = key_part.split(";")
        key = key.upper()
        if key not in fields:
            fields[key] = (value.strip(), {p.split("=", 1)[0].upper(): p.split("=", 1)[1] for p in params if "=" in p})

    def unescape(value):
        return value.replace("\\n", "\n").replace("\\N", "\n").replace("\\,", ",").replace("\\;", ";").replace("\\\\", "\\")

    start, start_params = fields.get("DTSTART", ("", {}))
    end, _end_params = fields.get("DTEND", ("", {}))
    if not start:
        return None
    description = unescape(fields.get("DESCRIPTION", ("", {}))[0])
    location = unescape(fields.get("LOCATION", ("", {}))[0])
    meet = re.search(r"https://meet\.google\.com/[a-z0-9-]+", calendar_text + " " + description)
    return {"summary": unescape(fields.get("SUMMARY", ("Schůzka", {}))[0]), "start": start, "end": end or start,
            "tzid": start_params.get("TZID", ""), "location": location or (meet.group(0) if meet else ""),
            "description": description, "meet": meet.group(0) if meet else "",
            "method": re.search(r"METHOD:(\w+)", unfolded).group(1).upper() if re.search(r"METHOD:(\w+)", unfolded) else ""}


def google_calendar_url(invitation):
    """Odkaz „Přidat do Google Kalendáře“ s vyplněným názvem, časem, místem a popisem."""
    from urllib.parse import urlencode

    def clean(value):
        return re.sub(r"[^0-9TZ]", "", value)

    start, end = clean(invitation["start"]), clean(invitation["end"])
    if len(start) == 8 and len(end) == 8 and end == start:            # celodenní, konec = další den
        end = (datetime.datetime.strptime(start, "%Y%m%d") + datetime.timedelta(days=1)).strftime("%Y%m%d")
    parameters = {"action": "TEMPLATE", "text": invitation["summary"], "dates": f"{start}/{end}",
                  "details": (invitation["description"] or "")[:1500], "location": invitation["location"]}
    if not start.endswith("Z") and len(start) > 8:
        zone = invitation["tzid"].strip('"')
        parameters["ctz"] = zone if "/" in zone else "Europe/Prague"   # Outlook píše např. „Central Europe Standard Time“
    return "https://calendar.google.com/calendar/render?" + urlencode(parameters)


def has_html(raw):
    try:
        for p in email.message_from_bytes(raw).walk():
            ct = p.get_content_type()
            if ct == "text/html" or (ct == "text/plain" and looks_like_html(part_text(p))):
                return True
        return False
    except Exception:
        return False


def build_address_book(con):
    """Známé adresy ze stažené pošty; komu jsem psal já, má větší váhu."""
    mine = {r["email"].lower() for r in con.execute("SELECT email FROM identities")}
    sent = {r["raw"] for r in con.execute("SELECT raw FROM labels WHERE special LIKE ?", ("%\\sent%",))}
    book = {}
    for r in con.execute("SELECT label, sender, recipients, cc FROM messages"):
        w_to = 3 if r["label"] in sent else 1
        for field, w in ((r["sender"], 1), (r["recipients"], w_to), (r["cc"], w_to)):
            for name, a in addrs(field):
                a = a.strip().lower()
                if "@" not in a or a in mine or a.startswith(("no-reply", "noreply", "mailer-daemon", "notifications@")):
                    continue
                e = book.setdefault(a, {"name": "", "n": 0})
                e["n"] += w
                name = name.strip().strip('"')
                if name and "@" not in name and len(name) > len(e["name"]):
                    e["name"] = name
    return sorted(((v["name"], a, v["n"]) for a, v in book.items()), key=lambda x: -x[2])


CZ_WORDS = {"a", "je", "v", "na", "se", "že", "pro", "do", "to", "jsem", "jste", "dobrý", "den", "pozdravem", "vám",
            "děkuji", "prosím", "nebo", "který", "která", "také", "jako", "není", "bude", "byl", "vás", "váš", "vaše", "od", "po"}


def is_foreign(text):
    """Hrubý odhad: text zjevně není česky."""
    t = (text or "")[:4000]
    words = re.findall(r"[a-zA-Záčďéěíňóřšťúůýž]+", t.lower())
    if len(words) < 12:
        return False
    cz_chars = len(re.findall(r"[ěščřžýáíéůúťďň]", t.lower()))
    cz_words = sum(1 for w in words if w in CZ_WORDS)
    return cz_chars / max(1, len(t)) < 0.01 and cz_words / len(words) < 0.04


def translate_mistral(text, key):
    import urllib.request
    body = json.dumps({"model": "mistral-small-latest", "temperature": 0.2, "messages": [
        {"role": "system", "content": "Přelož následující e-mail do přirozené češtiny. Zachovej odstavce, odkazy, čísla, "
                                      "jména a adresy beze změny. Vrať jen překlad bez komentářů."},
        {"role": "user", "content": text[:20000]}]}).encode("utf-8")
    req = urllib.request.Request("https://api.mistral.ai/v1/chat/completions", data=body, method="POST",
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=90) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"].strip()


def google_translate_url(text):
    from urllib.parse import quote
    return "https://translate.google.com/?sl=auto&tl=cs&op=translate&text=" + quote(text[:4500])


def signature_for(con, label_raw):
    r = con.execute("SELECT signature, use_sig FROM labels WHERE raw=?", (label_raw,)).fetchone()
    if r and r["use_sig"] and (r["signature"] or "").strip():
        return r["signature"].rstrip()
    return ""


def extract_attachments(raw):
    """Uloží přílohy zprávy do složky odchozí pošty (pro přeposlání / úpravu konceptu)."""
    paths = []
    for name, part in iter_attachments(email.message_from_bytes(raw)):
        safe = re.sub(r'[\\/:*?<>|"]', "_", name)
        p = os.path.join(OUT_DIR, f"{datetime.datetime.now():%Y%m%d%H%M%S%f}__{safe}")
        with open(p, "wb") as f:
            f.write(part.get_payload(decode=True) or b"")
        paths.append(p)
    return paths


def special_label(con, flag):
    r = con.execute("SELECT raw FROM labels WHERE special LIKE ?", (f"%\\{flag}%",)).fetchone()
    return r["raw"] if r else None


def expunge_uids(M, uids):
    """Odebere zprávy z právě vybrané složky (v Gmailu = odebrání štítku / archivace)."""
    if not uids:
        return
    uset = ",".join(map(str, uids))
    M.uid("STORE", uset, "+FLAGS", "(\\Deleted)")
    try:
        M._simple_command("UID", "EXPUNGE", uset)
    except Exception:
        M.expunge()


def process_actions(M, con, log):
    """Úkoly čekající na server: mazání zpráv, praporky, koncepty, kopie odeslaných."""
    con.execute("DELETE FROM actions WHERE uid < 0")                   # úkoly nad dočasnou kopií po přesunu nejdou provést
    con.commit()
    # mazání po skupinách (rychlejší při větším počtu zpráv)
    groups = {}
    for a in con.execute("SELECT * FROM actions WHERE kind IN ('trash','purge') ORDER BY id").fetchall():
        groups.setdefault((a["kind"], a["label"]), []).append(a)
    trash_raw = special_label(con, "trash")
    for (kind, label), acts in groups.items():
        try:
            uids = [x["uid"] for x in acts]
            if M.select(imap_quote(label))[0] == "OK":
                log(f"Mažu zprávy: {len(uids)}")
                if kind == "trash" and trash_raw and trash_raw != label:
                    M.uid("COPY", ",".join(map(str, uids)), imap_quote(trash_raw))
                expunge_uids(M, uids)
            con.executemany("DELETE FROM actions WHERE id=?", [(x["id"],) for x in acts])
            con.commit()
        except Exception as e:
            log_error(f"Mazání ve složce {label}", e)
    # přesun / kopie do jiné složky (štítku)
    groups = {}
    for a in con.execute("SELECT * FROM actions WHERE kind IN ('move','copy') ORDER BY id").fetchall():
        groups.setdefault((a["kind"], a["label"], bytes(a["data"]).decode("utf-8")), []).append(a)
    for (kind, label, target), acts in groups.items():
        try:
            uids = [x["uid"] for x in acts]
            if M.select(imap_quote(label))[0] == "OK":
                log(f"{'Přesouvám' if kind == 'move' else 'Kopíruji'} zprávy: {len(uids)}")
                M.uid("COPY", ",".join(map(str, uids)), imap_quote(target))
                if kind == "move":
                    expunge_uids(M, uids)
            con.executemany("DELETE FROM actions WHERE id=?", [(x["id"],) for x in acts])
            con.commit()
        except Exception as e:
            log_error(f"Přesun ze složky {label} do {target}", e)
    for a in con.execute("SELECT * FROM actions WHERE kind NOT IN ('trash','purge','move','copy') ORDER BY id").fetchall():
        try:
            if a["kind"] == "delete":
                if M.select(imap_quote(a["label"]))[0] == "OK":
                    if trash_raw and a["label"] == special_label(con, "drafts") and trash_raw != a["label"]:
                        try: M.uid("COPY", str(a["uid"]), imap_quote(trash_raw))     # koncept: do Koše, jinak může v Gmailu zůstat
                        except imaplib.IMAP4.error: pass
                    expunge_uids(M, [a["uid"]])
            elif a["kind"] == "flag":
                if M.select(imap_quote(a["label"]))[0] == "OK":
                    M.uid("STORE", str(a["uid"]), "+FLAGS" if bytes(a["data"]) == b"+" else "-FLAGS", "(\\Flagged)")
            elif a["kind"] == "seen":
                if M.select(imap_quote(a["label"]))[0] == "OK":
                    M.uid("STORE", str(a["uid"]), "+FLAGS" if bytes(a["data"]) == b"+" else "-FLAGS", "(\\Seen)")
            elif a["kind"] == "append_sent":
                sent_box = special_label(con, "sent")
                if sent_box:
                    M.append(imap_quote(sent_box), "(\\Seen)", imaplib.Time2Internaldate(time.time()), bytes(a["data"]))
            elif a["kind"] == "append_draft":
                drafts = special_label(con, "drafts")
                if drafts:
                    log("Ukládám koncept do Gmailu")
                    M.append(imap_quote(drafts), "(\\Draft \\Seen)",
                             imaplib.Time2Internaldate(time.time()), bytes(a["data"]))
            con.execute("DELETE FROM actions WHERE id=?", (a["id"],))
            con.commit()
        except Exception as e:
            log_error(f"Úkol {a['kind']}", e)


MESICE_IMAP = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
AUTO_SKIP = ("\\all", "\\trash", "\\junk", "\\important", "\\flagged")


def months_ago(n, today=None):
    d = today or datetime.date.today()
    y, m = divmod(d.year * 12 + (d.month - 1) - n, 12)
    m += 1
    last = [31, 29 if (y % 4 == 0 and (y % 100 or y % 400 == 0)) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return datetime.date(y, m, min(d.day, last))


def auto_clean(M, con, log, limit=1000):
    """Automatické mazání: zprávy starší než nastavený počet měsíců -> Koš v Gmailu.
    Zprávy s hvězdičkou se nemažou. Každá složka nejvýš jednou denně."""
    trash_raw = special_label(con, "trash")
    if not trash_raw:
        return 0
    today = datetime.date.today().isoformat()
    total = 0
    for lab in con.execute("SELECT raw, name, auto_months, special, auto_last FROM labels WHERE auto_months>0").fetchall():
        if lab["auto_last"] == today or lab["raw"] == trash_raw:
            continue
        if any(f in (lab["special"] or "") for f in AUTO_SKIP):
            continue
        try:
            d = months_ago(lab["auto_months"])
            before = f"{d.day:02d}-{MESICE_IMAP[d.month - 1]}-{d.year}"
            if M.select(imap_quote(lab["raw"]))[0] != "OK":
                continue
            typ, data = M.uid("SEARCH", None, "BEFORE", before, "UNFLAGGED")
            found = sorted(int(x) for x in (data[0] or b"").split()) if typ == "OK" else []
            uids = found[:limit - total]          # najednou nejvýš 1000 zpráv, zbytek při další synchronizaci
            for i in range(0, len(uids), 500):
                chunk = uids[i:i + 500]
                log(f"Automatické mazání – {lab['name']}: {i + len(chunk)}/{len(uids)}")
                M.uid("COPY", ",".join(map(str, chunk)), imap_quote(trash_raw))
                expunge_uids(M, chunk)
                con.executemany("DELETE FROM messages WHERE label=? AND uid=?", [(lab["raw"], u) for u in chunk])
                con.commit()
            total += len(uids)
            if len(uids) == len(found):
                con.execute("UPDATE labels SET auto_last=? WHERE raw=?", (today, lab["raw"]))
                con.commit()
            if total >= limit:
                break
        except Exception as e:
            log_error(f"Automatické mazání ve složce {lab['name']}", e)
    return total


def run_actions(cfg, log):
    con = db()
    try:
        if not con.execute("SELECT COUNT(*) FROM actions").fetchone()[0]:
            return
        M = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT, timeout=60)
        try:
            M.login(cfg["email"], cfg["password"])
            process_actions(M, con, log)
        finally:
            try: M.logout()
            except Exception: pass
    finally:
        con.close()


# ============================================================ odesílání
# ---------------------------------------------------- odesílatelé (identity)
def ensure_identities(con, cfg):
    """Při prvním spuštění založí odesílatele podle účtu v Nastavení ."""
    if con.execute("SELECT COUNT(*) FROM identities").fetchone()[0]:
        sync_main_identity(con, cfg)
        return
    account = (cfg.get("email") or "").strip()
    if not account:
        return                                     # účet ještě není vyplněný – odesílatel vznikne po uložení Nastavení
    rows = [(cfg.get("name") or "", account, 1)]
    con.executemany("INSERT INTO identities(name,email,is_default) VALUES(?,?,?)", rows)
    con.commit()


def sync_main_identity(con, cfg):
    """Adresa účtu z Nastavení musí být mezi odesílateli. Dokud si uživatel výchozího odesílatele
    sám nevybral, je výchozí právě adresa účtu (oprava, kdy se nabízela cizí adresa)."""
    account = (cfg.get("email") or "").strip()
    if not account:
        return
    row = con.execute("SELECT id FROM identities WHERE lower(email)=lower(?) ORDER BY id LIMIT 1", (account,)).fetchone()
    if not row:
        con.execute("INSERT INTO identities(name,email,is_default) VALUES(?,?,0)", (cfg.get("name") or "", account))
        row = con.execute("SELECT id FROM identities WHERE lower(email)=lower(?) ORDER BY id LIMIT 1", (account,)).fetchone()
    if not cfg.get("default_sender_set"):
        set_default_identity(con, row["id"])
    con.commit()


def set_default_identity(con, identity_id):
    con.execute("UPDATE identities SET is_default=CASE WHEN id=? THEN 1 ELSE 0 END", (identity_id,))
    con.commit()


def default_identity(con):
    return con.execute("SELECT * FROM identities ORDER BY is_default DESC, id").fetchone()


def identities(con):
    return con.execute("SELECT * FROM identities ORDER BY is_default DESC, id").fetchall()


def get_identity(con, iid):
    r = con.execute("SELECT * FROM identities WHERE id=?", (iid or 0,)).fetchone()
    return r or con.execute("SELECT * FROM identities ORDER BY is_default DESC, id").fetchone()


def display_addr(name, address):
    """Adresa pro zobrazení v poli (bez kódování =?utf-8?…?=, diakritika zůstane čitelná)."""
    name = (name or "").strip()
    if not name:
        return address
    if re.search(r'[,;<>"@()\[\]:\\]', name):
        name = '"' + name.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return f"{name} <{address}>"


def ident_label(r):
    return display_addr(r["name"], r["email"]) if r else ""


def identity_for_message(con, msg):
    """Odpověď odejde z adresy, na kterou původní zpráva přišla."""
    idents = identities(con)
    # pořadí je důležité: u přeposlané pošty je v Delivered-To adresa hlavní schránky, ale zpráva přišla na adresu z pole Komu
    for header in ("To", "Cc", "X-Original-To", "X-Forwarded-For", "Delivered-To"):
        values = [str(v) for v in (msg.get_all(header) or [])]
        found = {a.lower() for _, a in addrs(*values)} if values else set()
        if not found:
            continue
        for r in idents:
            if r["email"].lower() in found:
                return r["id"]
    return 0


def build_email(cfg, row, ident=None):
    msg = EmailMessage()
    if ident:
        msg["From"] = formataddr((ident["name"] or "", ident["email"]))
    else:
        msg["From"] = formataddr((cfg.get("name") or "", cfg["email"]))
    msg["To"] = normalize_addresses(row["to_addr"])
    if row["cc"]:
        msg["Cc"] = normalize_addresses(row["cc"])
    if row["bcc"]:
        msg["Bcc"] = normalize_addresses(row["bcc"])           # smtplib.send_message hlavičku Bcc sám odstraní
    msg["Subject"] = row["subject"]
    msg["Date"] = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid(domain=cfg["email"].split("@")[-1])
    if row["in_reply_to"]:
        msg["In-Reply-To"] = row["in_reply_to"]
        msg["References"] = (row["refs"] or row["in_reply_to"]).strip()
    msg.set_content(row["body"])
    keys = row.keys() if hasattr(row, "keys") else []
    html_body = row["html"] if "html" in keys else ""
    inline = json.loads((row["inline"] if "inline" in keys else "") or "[]")
    if html_body:
        msg.add_alternative(html_body, subtype="html")
        html_part = msg.get_payload()[-1]
        for im in inline:                     # obrázky vložené do textu (Ctrl+V)
            with open(im["path"], "rb") as f:
                html_part.add_related(f.read(), maintype="image", subtype="png", cid=f"<{im['cid']}>",
                                      filename=os.path.basename(im["path"]).split("__", 1)[-1])
    for path in json.loads(row["attachments"] or "[]"):
        with open(path, "rb") as f:
            data = f.read()
        ctype, _ = mimetypes.guess_type(path)
        maintype, subtype = (ctype or "application/octet-stream").split("/", 1)
        fname = os.path.basename(path).split("__", 1)[-1]
        msg.add_attachment(data, maintype=maintype, subtype=subtype, filename=fname)
    return msg


# ------------------------------------------------------------ v65: hromadná zpráva
MASS_PAUSE = 1.0            # s – pauza mezi zprávami při větší dávce, aby Gmail odesílání nezastavil
MASS_LIMIT = 500            # nejvíc příjemců v jedné dávce
MASS_EMAIL_RE = re.compile(r"[\w.+'-]+@[\w-]+(?:\.[\w-]+)+")
XLSX_NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def _xlsx_col(ref):
    """'B12' -> 1 (pořadí sloupce od nuly)."""
    n = 0
    for ch in ref:
        if ch.isalpha():
            n = n * 26 + (ord(ch.upper()) - 64)
        else:
            break
    return max(n - 1, 0)


def read_xlsx(path):
    """První list sešitu .xlsx jako seznam řádků (seznamy textů). Bez dalších knihoven."""
    import xml.etree.ElementTree as ET
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        shared = []
        if "xl/sharedStrings.xml" in names:
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(XLSX_NS + "si"):
                shared.append("".join(t.text or "" for t in si.iter(XLSX_NS + "t")))
        sheets = sorted((n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n)),
                        key=lambda n: int(re.search(r"(\d+)\.xml$", n).group(1)))
        if not sheets:
            return []
        rows = []
        for row in ET.fromstring(z.read(sheets[0])).iter(XLSX_NS + "row"):
            cells = {}
            for c in row.iter(XLSX_NS + "c"):
                kind, v = c.get("t"), c.find(XLSX_NS + "v")
                if kind == "s" and v is not None:
                    try: text = shared[int(v.text)]
                    except (ValueError, IndexError): text = ""
                elif kind == "inlineStr":
                    text = "".join(t.text or "" for t in c.iter(XLSX_NS + "t"))
                else:
                    text = (v.text or "") if v is not None else ""
                cells[_xlsx_col(c.get("r") or "A")] = text.strip()
            if any(cells.values()):
                rows.append([cells.get(i, "") for i in range(max(cells) + 1)])
        return rows


def parse_table_text(text):
    """Text z CSV nebo ze schránky (Excel kopíruje s tabulátory) -> seznam řádků."""
    import csv, io
    text = text.replace("\r\n", "\n").replace("\r", "\n").lstrip("﻿")
    first = text.split("\n", 1)[0]
    delim = "\t" if "\t" in first else ";" if first.count(";") >= first.count(",") and ";" in first else ","
    rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(text), delimiter=delim)]
    return [r for r in rows if any(r)]


def read_table(path):
    """Adresy ze souboru .xlsx, .csv nebo .txt."""
    ext = os.path.splitext(path)[1].lower()
    if ext in (".xlsx", ".xlsm"):
        return read_xlsx(path)
    if ext == ".xls":
        raise ValueError("Starý formát .xls program neumí. V Excelu dejte Uložit jako → Sešit Excelu (.xlsx), "
                         "nebo adresy v Excelu označte, zkopírujte (Ctrl+C) a použijte „Vložit ze schránky“.")
    with open(path, "rb") as f:
        data = f.read()
    for enc in ("utf-8-sig", "cp1250"):
        try:
            return parse_table_text(data.decode(enc))
        except UnicodeDecodeError:
            continue
    return parse_table_text(data.decode("latin-1"))


def detect_columns(rows):
    """Vrátí (má_záhlaví, názvy_sloupců, sloupec_e-mail, sloupec_oslovení | -1)."""
    if not rows:
        return False, [], -1, -1
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    has_header = not any(MASS_EMAIL_RE.search(c) for c in rows[0])
    data = rows[1:] if has_header else rows
    hits = [sum(1 for r in data if MASS_EMAIL_RE.search(r[i])) for i in range(width)]
    email_idx = hits.index(max(hits)) if hits and max(hits) else -1
    headers = [(rows[0][i] or f"Sloupec {i + 1}") if has_header else f"Sloupec {i + 1}" for i in range(width)]
    salut_idx = -1
    for i, h in enumerate(headers):
        if i != email_idx and "oslov" in h.lower():
            salut_idx = i; break
    if salut_idx < 0:
        for i in range(width):
            if i != email_idx and any(r[i] for r in data):
                salut_idx = i; break
    return has_header, headers, email_idx, salut_idx


def mass_records(rows, has_header, headers, email_idx, salut_idx):
    """Příjemci: [{email, osloveni, fields}], a seznam vynechaných řádků (číslo, důvod)."""
    width = len(headers)
    data = rows[1:] if has_header else rows
    out, skipped, seen = [], [], set()
    for n, r in enumerate(data, start=2 if has_header else 1):
        r = r + [""] * (width - len(r))
        m = MASS_EMAIL_RE.search(r[email_idx]) if 0 <= email_idx < width else None
        if not m:
            if any(r):
                skipped.append((n, "chybí platná e-mailová adresa"))
            continue
        address = m.group(0)
        if address.lower() in seen:
            skipped.append((n, f"adresa {address} je v seznamu dvakrát")); continue
        seen.add(address.lower())
        out.append({"email": address, "osloveni": r[salut_idx] if 0 <= salut_idx < width else "",
                    "fields": {headers[i]: r[i] for i in range(width)}, "row": n - 1})
    return out, skipped


def merge_text(template, record, fallback="Dobrý den"):
    """Doplní {osloveni} a {název sloupce} (na velikosti písmen nezáleží)."""
    values = {k.strip().lower(): v for k, v in record.get("fields", {}).items()}
    salutation = record.get("osloveni") or fallback
    values.update({"osloveni": salutation, "oslovení": salutation, "email": record.get("email", ""),
                   "e-mail": record.get("email", "")})
    return re.sub(r"\{([^{}\n]{1,60})\}", lambda m: values.get(m.group(1).strip().lower(), m.group(0)), template)


def queue_mass_mail(con, records, subject, body, from_id=0, attachments=(), fallback="Dobrý den", label="INBOX"):
    """Pro každého příjemce uloží do Odchozí pošty vlastní zprávu (příjemci se navzájem nevidí)."""
    os.makedirs(OUT_DIR, exist_ok=True)
    created = f"{datetime.datetime.now():%d.%m.%Y %H:%M}"
    count = 0
    for rec in records:
        copies = []
        for src in attachments:                 # po odeslání se příloha maže -> každá zpráva má vlastní kopii
            name = os.path.basename(src).split("__", 1)[-1]
            dst = os.path.join(OUT_DIR, f"{datetime.datetime.now():%Y%m%d%H%M%S%f}{count:04d}__{name}")
            shutil.copy2(src, dst); copies.append(dst)
        con.execute("""INSERT INTO outbox(label,to_addr,cc,bcc,subject,body,in_reply_to,refs,attachments,created,
                       draft_label,draft_uid,from_id,html,inline) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (label, rec["email"], "", "", merge_text(subject, rec, fallback) or "(bez předmětu)",
                     merge_text(body, rec, fallback), "", "", json.dumps(copies, ensure_ascii=False), created,
                     "", 0, from_id or 0, "", "[]"))
        count += 1
    con.commit()
    return count


SEND_LOCK = threading.Lock()      # odesílání hned i odesílání při synchronizaci se nesmí potkat (dvojí odeslání)


def send_outbox(cfg, log, wait=True):
    """wait=False: když už jiné vlákno odesílá (např. hromadnou zprávu), nečekat a vrátit 0."""
    if not SEND_LOCK.acquire(blocking=wait):
        return 0
    try:
        con = db()
        try:
            return _send_outbox(con, cfg, log)
        finally:
            con.close()
    finally:
        SEND_LOCK.release()


def _smtp_connect(cfg, ident):
    ctx = ssl.create_default_context()
    if ident and ident["mode"] == "smtp":
        host, port = ident["smtp_host"] or SMTP_HOST, int(ident["smtp_port"] or 465)
        if port == 465:
            s = smtplib.SMTP_SSL(host, port, context=ctx, timeout=60)
        else:
            s = smtplib.SMTP(host, port, timeout=60); s.starttls(context=ctx)
        s.login(ident["smtp_user"] or ident["email"], ident["smtp_pass"])
    else:
        s = smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=ctx, timeout=60)
        s.login(cfg["email"], cfg["password"])
    return s


SENT_MARKS = os.path.join(DATA_DIR, "odeslano_ceka.json")     # zprávy, které už odešly, ale nepodařilo se je odškrtnout


def _sent_key(row):
    return f"{row['id']}|{row['created']}|{row['to_addr']}|{row['subject']}"


def _load_sent_marks():
    try:
        with open(SENT_MARKS, encoding="utf-8") as f:
            return set(json.load(f))
    except (OSError, ValueError):
        return set()


def _save_sent_marks(marks):
    try:
        if marks:
            with open(SENT_MARKS, "w", encoding="utf-8") as f:
                json.dump(sorted(marks), f, ensure_ascii=False)
        elif os.path.exists(SENT_MARKS):
            os.remove(SENT_MARKS)
    except OSError:
        pass


def _finish_sent(con, row, raw_copy=None, tries=180):
    """Po úspěšném odeslání: smaže zprávu z Odchozí pošty a naplánuje smazání konceptu.
    Databáze může být zaneprázdněná stahováním pošty – zkouší to opakovaně. Vrací True, když se povedlo."""
    for attempt in range(tries):
        try:
            if raw_copy is not None:        # cizí SMTP: kopii uložit i do Odeslané pošty tohoto účtu
                con.execute("INSERT INTO actions(kind,data) VALUES('append_sent',?)", (sqlite3.Binary(raw_copy),))
            if row["draft_label"] and row["draft_uid"]:
                con.execute("INSERT INTO actions(kind,label,uid) VALUES('delete',?,?)",
                            (row["draft_label"], row["draft_uid"]))
            con.execute("DELETE FROM outbox WHERE id=?", (row["id"],))
            con.commit()
            return True
        except sqlite3.OperationalError:
            try: con.rollback()
            except Exception: pass
            time.sleep(1)
    return False


def _send_outbox(con, cfg, log):
    rows = con.execute("SELECT * FROM outbox ORDER BY id").fetchall()
    marks = _load_sent_marks()
    if not rows:
        if marks:
            _save_sent_marks(set())
        return 0
    marks &= {_sent_key(r) for r in rows}           # zapomenout značky zpráv, které už v Odchozí nejsou
    sent, conns = 0, {}
    try:
        for row in rows:
            key_sent = _sent_key(row)
            if key_sent in marks:                   # už odešla dřív – jen ji odškrtnout, NEPOSÍLAT znovu
                if _finish_sent(con, row, tries=20):
                    marks.discard(key_sent); _save_sent_marks(marks)
                continue
            try:
                if sent and len(rows) > 5:
                    time.sleep(MASS_PAUSE)          # větší dávka: zvolnit, ať Gmail odesílání nezablokuje
                ident = get_identity(con, row["from_id"])
                key = (ident["mode"], ident["smtp_host"], ident["smtp_port"], ident["smtp_user"] or ident["email"]) \
                    if ident and ident["mode"] == "smtp" else ("gmail",)
                if key not in conns:
                    conns[key] = _smtp_connect(cfg, ident)
                log(f"Odesílám {sent + 1}/{len(rows)}: {row['subject']}  (od {ident['email'] if ident else cfg['email']})")
                msg = build_email(cfg, row, ident)
                conns[key].send_message(msg)
            except (ConnectionError, TimeoutError, socket.gaierror, smtplib.SMTPServerDisconnected) as e:
                try:
                    con.execute("UPDATE outbox SET error=? WHERE id=?", (str(e), row["id"])); con.commit()
                except sqlite3.OperationalError:
                    pass
                if not sent:
                    raise                       # bez připojení – zprávy zůstanou v Odchozí poště
                continue
            except Exception as e:
                log_error(f"Odeslání zprávy {row['subject']}", e)
                try:
                    con.execute("UPDATE outbox SET error=? WHERE id=?", (str(e), row["id"])); con.commit()
                except sqlite3.OperationalError:
                    pass
                continue
            # ---- zpráva ODEŠLA; od teď se nesmí poslat podruhé, ať se stane cokoli
            sent += 1
            marks.add(key_sent); _save_sent_marks(marks)
            for p in json.loads(row["attachments"] or "[]") + [i["path"] for i in json.loads(row["inline"] or "[]")]:
                try: os.remove(p)
                except OSError: pass
            if _finish_sent(con, row, msg.as_bytes() if key != ("gmail",) else None):
                marks.discard(key_sent); _save_sent_marks(marks)
            else:
                log_error(f"Odškrtnutí odeslané zprávy {row['subject']}", RuntimeError("databáze je dlouho zaneprázdněná"))
    finally:
        for c in conns.values():
            try: c.quit()
            except Exception: pass
    return sent


# ============================================================ příjem (synchronizace)
def attachments_summary(names, limit=110):
    """Krátký popis příloh pro lištu – dlouhý seznam se zkrátí, aby neodsunul tlačítka."""
    text = f"📎 {len(names)} " + ("příloha" if len(names) == 1 else "přílohy" if len(names) < 5 else "příloh") + ": " + ", ".join(names)
    return text if len(text) <= limit else text[:limit - 1].rstrip(", ") + "…"


def safe_filename(name):
    name = re.sub(r'[\\/:*?"<>|\r\n\t]', "_", (name or "").strip()).strip(". ")
    return name[:150] or "priloha"


def unique_path(folder, name):
    path = os.path.join(folder, name)
    base, ext = os.path.splitext(path)
    counter = 1
    while os.path.exists(path):
        path = f"{base} ({counter}){ext}"
        counter += 1
    return path


def human_size(size):
    for unit in ("B", "kB", "MB"):
        if size < 1024 or unit == "MB":
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} MB"


def default_download_dir():
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    return downloads if os.path.isdir(downloads) else os.path.expanduser("~")


INVOICE_WORDS = re.compile(
    r"faktur|invoice|receipt|účtenk|uctenk|daňov\w*[ _-]*doklad|danov\w*[ _-]*doklad|dobropis|vyúčtování|vyuctovani|"
    r"proforma|zálohov\w*[ _-]*list|zalohov\w*[ _-]*list|rechnung|quittung|platební doklad|isdoc|billing statement", re.I)
INVOICE_EXT = (".pdf", ".isdoc", ".isdocx", ".xml", ".zip")
INVOICE_SKIP = ("\\sent", "\\drafts", "\\trash", "\\junk", "\\all", "\\important", "\\flagged")


def invoice_root(cfg):
    """Složka pro faktury – výchozí Google Disk (G:\\Můj disk\\Faktury), jinak Stažené soubory\\Faktury."""
    if cfg.get("invoice_dir"):
        return cfg["invoice_dir"]
    for drive_root in ("G:\\Můj disk", "G:\\My Drive", os.path.join(os.path.expanduser("~"), "Google Drive")):
        if os.path.isdir(drive_root):
            return os.path.join(drive_root, "Faktury")
    return os.path.join(os.path.expanduser("~"), "Downloads", "Faktury")


def is_invoice_message(subject, sender, attachment_names, body):
    if not any(name.lower().endswith(INVOICE_EXT) for name in attachment_names):
        return False
    haystack = " ".join([subject or "", sender or "", " ".join(attachment_names), (body or "")[:3000]])
    return bool(INVOICE_WORDS.search(haystack))


def invoice_file_name(moment, sender, name):
    """Např. 2026-11-20 Wedos - faktura.pdf – podle data a odesílatele se faktura snadno najde."""
    who = parseaddr(sender or "")[0] or (parseaddr(sender or "")[1].split("@")[0] if sender else "")
    who = safe_filename(who)[:40] if who else ""
    return safe_filename(f"{moment:%Y-%m-%d} {who + ' - ' if who else ''}{name}")


def save_invoice_files(cfg, raw_message, fallback_ts=None):
    """Uloží přílohy faktury do <kořen>\\RRRR-MM\\. Vrátí (složka, [soubory]) nebo (None, [])."""
    msg = email.message_from_bytes(raw_message)
    parsed = parse_message(raw_message)
    attachments = [(name, part) for name, part in iter_attachments(msg)]
    names = [name for name, _part in attachments]
    if not is_invoice_message(parsed["subject"], parsed["sender"], names, parsed["body"]):
        return None, []
    try:
        moment = datetime.datetime.fromtimestamp(float(parsed["ts"] or fallback_ts or time.time()))
    except (TypeError, ValueError, OSError):
        moment = datetime.datetime.now()
    folder = os.path.join(invoice_root(cfg), moment.strftime("%Y-%m"))
    os.makedirs(folder, exist_ok=True)
    saved = []
    for name, part in attachments:
        if not name.lower().endswith(INVOICE_EXT):
            continue
        path = unique_path(folder, invoice_file_name(moment, parsed["sender"], name))
        with open(path, "wb") as handle:
            handle.write(part.get_payload(decode=True) or b"")
        saved.append(os.path.basename(path))
    return (folder, saved) if saved else (None, [])


def save_new_invoices(M, con, cfg, candidates, log):
    """Nové zprávy s přílohou: stáhne je celé, pozná fakturu a uloží ji na Google Disk."""
    if not cfg.get("invoice_auto", True) or not candidates:
        return []
    done, selected = [], None
    for label, uid, msgid in candidates[:40]:
        key = msgid or f"{label}/{uid}"
        if con.execute("SELECT 1 FROM invoices WHERE msgid=?", (key,)).fetchone():
            continue
        try:
            row = con.execute("SELECT id, raw, full, ts FROM messages WHERE label=? AND uid=?", (label, uid)).fetchone()
            if not row:
                continue
            raw_message = bytes(row["raw"] or b"")
            if not row["full"]:
                if selected != label:
                    if M.select(imap_quote(label), readonly=True)[0] != "OK":
                        continue
                    selected = label
                typ, resp = M.uid("FETCH", str(uid), "(BODY.PEEK[])")
                parts = [part[1] for part in resp or [] if isinstance(part, tuple)]
                if not parts:
                    continue
                raw_message = parts[0]
                store_full(con, row["id"], raw_message)
            folder, files = save_invoice_files(cfg, raw_message, row["ts"])
            con.execute("INSERT OR REPLACE INTO invoices(msgid,label,uid,folder,files,saved) VALUES(?,?,?,?,?,?)",
                        (key, label, uid, folder or "", json.dumps(files, ensure_ascii=False),
                         datetime.datetime.now().isoformat(timespec="seconds")))
            con.commit()
            if files:
                log(f"Faktura uložena: {', '.join(files)}")
                done.append((folder, files))
        except Exception as error:
            log_error(f"Ukládání faktury UID {uid} ve složce {label}", error)
    return done


SKIP_MAX_AGE = 600      # s; nejpozději po této době se složka ověří celá, i když se zdá nezměněná


def folder_status(M, raw):
    """Stav složky jedním dotazem: {MESSAGES, UIDNEXT, UIDVALIDITY, HIGHESTMODSEQ} (co server neposlal, chybí)."""
    out = {}
    for items in ("(MESSAGES UIDNEXT UIDVALIDITY HIGHESTMODSEQ)", "(MESSAGES UIDNEXT UIDVALIDITY)"):
        try:
            typ, st = M.status(imap_quote(raw), items)
        except imaplib.IMAP4.abort:
            raise
        except imaplib.IMAP4.error:
            continue
        if typ != "OK":
            continue
        blob = b" ".join(x for x in (st or []) if isinstance(x, bytes))
        for key in ("MESSAGES", "UIDNEXT", "UIDVALIDITY", "HIGHESTMODSEQ"):
            m = re.search(key.encode() + rb" (\d+)", blob)
            if m:
                out[key] = int(m.group(1))
        break
    return out


def parse_gm_labels(line):
    """Z odpovědi Gmailu 'N (X-GM-LABELS ("\\Inbox" Faktury "A B") UID 5)' vrátí (uid, [štítky]).
    Když odpověď nejde spolehlivě přečíst, vrátí (uid, None)."""
    if isinstance(line, tuple):                # štítek poslaný jako „literál“ – raději nehádat
        head = line[0] if line and isinstance(line[0], bytes) else b""
        mu = re.search(rb"UID (\d+)", head)
        return (int(mu.group(1)) if mu else 0), None
    if not isinstance(line, bytes):
        return 0, None
    mu = re.search(rb"UID (\d+)", line)
    uid = int(mu.group(1)) if mu else 0
    start = line.find(b"X-GM-LABELS (")
    if start < 0:
        return uid, None
    i, labels, n = start + len(b"X-GM-LABELS ("), [], len(line)
    while i < n:
        c = line[i:i + 1]
        if c == b")":
            return uid, [x.decode("ascii", "replace") for x in labels]
        if c == b" ":
            i += 1
        elif c == b'"':
            i += 1; buf = b""
            while i < n and line[i:i + 1] != b'"':
                if line[i:i + 1] == b"\\" and i + 1 < n:
                    i += 1
                buf += line[i:i + 1]; i += 1
            if i >= n:
                return uid, None
            labels.append(buf); i += 1
        elif c == b"{":
            return uid, None
        else:
            j = i
            while j < n and line[j:j + 1] not in (b" ", b")"):
                j += 1
            labels.append(line[i:j]); i = j
    return uid, None


GM_IGNORED = ("\\sent", "\\draft", "\\important", "\\starred", "\\muted")


def labels_to_folders(labels):
    """Štítky Gmailu -> názvy složek. Vlastní odeslané zprávy a koncepty se nepočítají."""
    out = []
    for lab in labels:
        low = lab.lower()
        if low == "\\inbox":
            lab = "INBOX"
        elif low in GM_IGNORED:
            continue
        elif lab.startswith("\\"):
            continue
        if lab not in out:
            out.append(lab)
    return out


class MailWatcher(threading.Thread):
    """v60: průběžně hlídá složku Gmailu „Všechny zprávy“ (malý dotaz každých pár sekund na trvalém spojení).
    U nové zprávy si přečte její štítky a zavolá notify([složky]); notify(None) = raději projít všechny složky.
    Když „Všechny zprávy“ nejsou v IMAP vidět, hlídá aspoň Doručenou poštu."""
    def __init__(self, get_cfg, notify, period=5):
        super().__init__(daemon=True)
        self.get_cfg, self.notify, self.period = get_cfg, notify, period
        self.stop_event = threading.Event()

    def _connect(self, key):
        M = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT, timeout=20)
        M.login(*key)
        all_raw = None
        typ, data = M.list()
        for item in data or []:
            parsed = parse_list_item(item)
            if parsed and "\\all" in parsed[0]:
                all_raw = parsed[1]
        next_uid = None
        if all_raw:
            next_uid = folder_status(M, all_raw).get("UIDNEXT")
            if not next_uid or M.select(imap_quote(all_raw), readonly=True)[0] != "OK":
                all_raw = None
        return M, all_raw, next_uid

    def _check_all(self, M, next_uid):
        """Vrátí (nové next_uid, složky | None | [])."""
        M.noop()
        typ, resp = M.uid("FETCH", f"{next_uid}:*", "(X-GM-LABELS)")
        folders, unsure, top = [], False, next_uid - 1
        for line in resp or []:
            if line is None or line == b")":
                continue
            uid, labels = parse_gm_labels(line)
            if uid < next_uid:                 # „*“ vrací poslední zprávu, i když žádná nová není
                continue
            top = max(top, uid)
            if labels is None:
                unsure = True
            else:
                for f in labels_to_folders(labels):
                    if f not in folders:
                        folders.append(f)
        return top + 1, (None if unsure else folders)

    def run(self):
        M, key, all_raw, next_uid, last, wait = None, None, None, None, None, self.period
        while not self.stop_event.is_set():
            cfg = self.get_cfg() or {}
            now_key = (cfg.get("email"), cfg.get("password"))
            if not all(now_key):
                self.stop_event.wait(10); continue
            try:
                if M is None or key != now_key:
                    if M is not None:
                        try: M.logout()
                        except Exception: pass
                        M = None
                    M, all_raw, next_uid = self._connect(now_key)
                    key, last = now_key, None
                elif all_raw:
                    new_next, folders = self._check_all(M, next_uid)
                    if new_next > next_uid:
                        next_uid = new_next
                        if folders is None or folders:
                            self.notify(folders)
                else:
                    info = folder_status(M, "INBOX")
                    state = (info.get("MESSAGES"), info.get("UIDNEXT"))
                    if None not in state:
                        if last is not None and state != last:
                            self.notify(["INBOX"])
                        last = state
                wait = self.period
            except Exception as e:
                try: M.logout()
                except Exception: pass
                M = None
                text = str(e).upper()         # špatné heslo: nezkoušet pořád dokola (hlášení ukáže běžná synchronizace)
                wait = 300 if ("AUTHENTICATIONFAILED" in text or "INVALID CREDENTIALS" in text) else 30
            self.stop_event.wait(wait)


def sync_mail(cfg, log, apply_all=False, only=None, force=False):
    """only = seznam složek pro rychlou synchronizaci (např. jen Koncepty)."""
    con = db()
    sync_mail.cleaned = 0
    sync_mail.errors = []
    sync_mail.invoices = []
    invoice_candidates = []
    M = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT, timeout=60)
    try:
        M.login(cfg["email"], cfg["password"])
        typ, data = M.list()
        on_server = set()
        for item in data or []:
            parsed = parse_list_item(item)
            if not parsed:
                continue
            flags, raw = parsed
            if "\\noselect" in flags or "\\nonexistent" in flags:
                continue
            on_server.add(raw)
            special = " ".join(f for f in flags if f in SKIP_FLAGS or f in ("\\sent", "\\drafts"))
            default_sync = 0 if any(f in SKIP_FLAGS for f in flags) else 1
            con.execute("INSERT OR IGNORE INTO labels(raw,name,sync,special) VALUES(?,?,?,?)",
                        (raw, display_name(raw), default_sync, special))
        con.commit()
        # počty zpráv na serveru (pro lištu dole) – i u složek, které se nestahují
        not_synced = set(r["raw"] for r in con.execute("SELECT raw FROM labels WHERE sync=0"))
        for raw_ in ((on_server & not_synced) if not only else []):
            try:
                typ, st = M.status(imap_quote(raw_), "(MESSAGES)")
                m_ = re.search(rb"MESSAGES (\d+)", st[0] or b"") if typ == "OK" else None
                if m_:
                    con.execute("UPDATE labels SET server_count=? WHERE raw=?", (int(m_.group(1)), raw_))
                    con.commit()
            except Exception:
                pass
        removed = 0
        for r in con.execute("SELECT raw FROM labels").fetchall():
            if r["raw"] not in on_server:           # složka smazaná v Gmailu -> pryč i z programu
                con.execute("DELETE FROM messages WHERE label=?", (r["raw"],))
                con.execute("DELETE FROM labels WHERE raw=?", (r["raw"],))
                con.execute("DELETE FROM actions WHERE label=?", (r["raw"],))
                con.execute("DELETE FROM folder_order WHERE iid=?", (r["raw"],))
                removed += 1
        con.commit()
        sync_mail.removed = removed

        process_actions(M, con, log)

        # přečtené zprávy -> označit na serveru
        pend = {}
        con.execute("DELETE FROM pending_seen WHERE uid <= 0")         # dočasné zprávy po přesunu na serveru nejsou
        for r in con.execute("SELECT label, uid FROM pending_seen").fetchall():
            pend.setdefault(r["label"], []).append(str(r["uid"]))
        for lab, uids in pend.items():
            if lab in on_server and M.select(imap_quote(lab))[0] == "OK":
                M.uid("STORE", ",".join(uids), "+FLAGS", "(\\Seen)")
            con.execute("DELETE FROM pending_seen WHERE label=?", (lab,))
        con.commit()

        total_new = 0
        new_unseen, seen_ids = [], set()
        NOTIFY_SKIP = ("\\sent", "\\drafts", "\\trash", "\\junk", "\\all", "\\important", "\\flagged")
        for lab in con.execute("SELECT * FROM labels WHERE sync=1 ORDER BY raw<>'INBOX', name").fetchall():
            if only and lab["raw"] not in only:
                continue
            raw, name = lab["raw"], lab["name"]
            try:
                log(f"Synchronizuji: {name}")
                info = folder_status(M, raw)
                uv = info.get("UIDVALIDITY", 0)
                last_uid = lab["last_uid"]
                # v59: ve složce se od minula nic nezměnilo -> přeskočit (1 dotaz místo 5)
                if (not apply_all and not force and info.get("HIGHESTMODSEQ") and info["HIGHESTMODSEQ"] == lab["modseq"]
                        and info.get("UIDNEXT", -1) == lab["uidnext"] and info.get("MESSAGES", -2) == lab["server_count"]
                        and uv == lab["uidvalidity"] and time.time() - (lab["checked"] or 0) < SKIP_MAX_AGE):
                    if not lab["fetch_all"] or con.execute(
                            "SELECT COUNT(*) FROM messages WHERE label=?", (raw,)).fetchone()[0] >= info["MESSAGES"]:
                        continue
                if uv != lab["uidvalidity"]:
                    con.execute("DELETE FROM messages WHERE label=?", (raw,))
                    last_uid = 0
                if M.select(imap_quote(raw), readonly=True)[0] != "OK":
                    continue
                typ, d = M.uid("SEARCH", None, "ALL")
                uids = [int(x) for x in (d[0] or b"").split()]
                server_set = set(uids)
                # zprávy smazané / přesunuté na serveru zmizí i tady
                local = [r["uid"] for r in con.execute("SELECT uid FROM messages WHERE label=?", (raw,))]
                gone = [u for u in local if u not in server_set]
                con.executemany("DELETE FROM messages WHERE label=? AND uid=?", [(raw, u) for u in gone])
                # stav přečtení ze serveru
                known = [u for u in local if u > 0 and u in server_set]    # bez dočasných (záporných) čísel po přesunu
                if known:
                    typ, fl = M.uid("FETCH", f"{min(known)}:*", "(FLAGS)")    # jen rozsah, který máme stažený
                    upd = []
                    for line in fl or []:
                        if isinstance(line, bytes):
                            mu = re.search(rb"UID (\d+)", line)
                            mf = re.search(rb"FLAGS \(([^)]*)\)", line)
                            if mu and mf:
                                upd.append((1 if b"\\Seen" in mf.group(1) else 0, 1 if b"\\Flagged" in mf.group(1) else 0,
                                            raw, int(mu.group(1))))
                    con.executemany("UPDATE messages SET seen=?, flagged=? WHERE label=? AND uid=?", upd)
                con.commit()                # nedržet zámek databáze během stahování
                first_sync = last_uid == 0
                new = [u for u in uids if u > last_uid]
                if first_sync:
                    new = new[-(1000 if cfg.get("headers_only", True) else FIRST_SYNC_LIMIT):]
                if lab["fetch_all"]:                    # „Stáhnout všechny zprávy složky“
                    have = set(r["uid"] for r in con.execute("SELECT uid FROM messages WHERE label=?", (raw,)))
                    pending = set(r["uid"] for r in con.execute(
                        "SELECT uid FROM actions WHERE label=? AND kind IN ('trash','purge','move')", (raw,)))
                    new = sorted(set(uids) - have - pending)
                    new.reverse()                       # nejdřív novější
                con.execute("UPDATE labels SET server_count=? WHERE raw=?", (len(uids), raw))
                con.commit()
                headers_only = cfg.get("headers_only", True) and "\\drafts" not in (lab["special"] or "")
                batch = 200 if headers_only else FETCH_BATCH
                for i in range(0, len(new), batch):
                    chunk = new[i:i + batch]
                    log(f"{name}: stahuji {'hlavičky ' if headers_only else ''}{i + len(chunk)}/{len(new)}")
                    items = "(UID FLAGS RFC822.SIZE BODY.PEEK[HEADER])" if headers_only else "(UID FLAGS RFC822.SIZE BODY.PEEK[])"
                    typ, resp = M.uid("FETCH", ",".join(map(str, chunk)), items)
                    for part in resp or []:
                        if not isinstance(part, tuple):
                            continue
                        head, rawmsg = part[0], part[1]
                        mu = re.search(rb"UID (\d+)", head)
                        if not mu:
                            continue
                        mf = re.search(rb"FLAGS \(([^)]*)\)", head)
                        seen = 1 if (mf and b"\\Seen" in mf.group(1)) else 0
                        flagged = 1 if (mf and b"\\Flagged" in mf.group(1)) else 0
                        ms = re.search(rb"RFC822\.SIZE (\d+)", head)
                        size = int(ms.group(1)) if ms else len(rawmsg)
                        try:
                            p = parse_message(rawmsg)
                            if headers_only:
                                ct = hget(email.message_from_bytes(rawmsg), "Content-Type").lower()
                                p["attachments"] = '["(příloha)"]' if ("multipart/mixed" in ct or "application/" in ct) else "[]"
                                p["body"] = ""
                        except Exception as e:
                            log_error(f"Zprávu UID {mu.group(1).decode()} ve štítku {name} nešlo přečíst", e)
                            p = {"msgid": "", "sender": "?", "recipients": "", "cc": "", "date": "", "ts": 0,
                                 "subject": "(zprávu nešlo zobrazit – viz chyba.log)", "body": "", "attachments": "[]"}
                        con.execute("""INSERT OR REPLACE INTO messages
                            (label,uid,msgid,sender,recipients,cc,subject,date,ts,body,attachments,raw,seen,flagged,full,size)
                            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                            (raw, int(mu.group(1)), p["msgid"], p["sender"], p["recipients"], p["cc"],
                             p["subject"], p["date"], p["ts"], p["body"], p["attachments"],
                             sqlite3.Binary(rawmsg), seen, flagged, 0 if headers_only else 1, size))
                        total_new += 1
                        if not first_sync and p["attachments"] not in ("[]", "", None) and \
                                not any(f in (lab["special"] or "") for f in INVOICE_SKIP):
                            invoice_candidates.append((raw, int(mu.group(1)), p["msgid"]))
                        if not first_sync and not seen and not any(f in (lab["special"] or "") for f in NOTIFY_SKIP):
                            key = p["msgid"] or f"{raw}/{mu.group(1).decode()}"
                            if key not in seen_ids:
                                seen_ids.add(key); new_unseen.append((p["sender"], p["subject"], raw))
                    con.commit()
                con.execute("UPDATE labels SET uidvalidity=?, last_uid=?, modseq=?, uidnext=?, checked=? WHERE raw=?",
                            (uv, max(uids) if uids else last_uid, info.get("HIGHESTMODSEQ", 0), info.get("UIDNEXT", 0), time.time(), raw))
                con.commit()
            except (imaplib.IMAP4.abort, OSError):
                raise                               # spadlé spojení – nemá smysl pokračovat
            except Exception as e:                  # chyba v jedné složce nesmí zastavit ostatní
                log_error(f"Synchronizace složky {name}", e)
                sync_mail.errors.append(name)
                try: con.rollback()
                except Exception: pass
        sync_mail.new_unseen = new_unseen
        sync_mail.invoices = save_new_invoices(M, con, cfg, invoice_candidates, log)
        sync_mail.cleaned = auto_clean(M, con, log) if not only else 0     # až po stažení nové pošty
        return total_new
    finally:
        try: con.rollback(); con.close()
        except Exception: pass
        try: M.logout()
        except Exception: pass


class FullFetcher:
    """Stažení celé zprávy po kliknutí; drží jedno IMAP spojení pro rychlost."""
    def __init__(self):
        self.M, self.lock, self.sel = None, threading.Lock(), None

    def _conn(self, cfg):
        if self.M is not None:
            try:
                self.M.noop(); return self.M
            except Exception:
                self.M = None
        self.M = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT, timeout=30)
        self.M.login(cfg["email"], cfg["password"]); self.sel = None
        return self.M

    def fetch(self, cfg, label, uid):
        with self.lock:
            for attempt in (1, 2):
                try:
                    M = self._conn(cfg)
                    if self.sel != label:
                        if M.select(imap_quote(label), readonly=True)[0] != "OK":
                            return None
                        self.sel = label
                    typ, resp = M.uid("FETCH", str(uid), "(BODY.PEEK[])")
                    for part in resp or []:
                        if isinstance(part, tuple):
                            return part[1]
                    return None
                except (imaplib.IMAP4.abort, OSError):
                    self.M = None
                    if attempt == 2:
                        raise


FULL_FETCHER = FullFetcher()


def store_full(con, msg_id, raw):
    p = parse_message(raw)
    con.execute("UPDATE messages SET raw=?, body=?, attachments=?, full=1, size=? WHERE id=?",
                (sqlite3.Binary(raw), p["body"], p["attachments"], len(raw), msg_id))
    con.commit()


def test_login(cfg):
    M = imaplib.IMAP4_SSL(IMAP_HOST, IMAP_PORT)
    M.login(cfg["email"], cfg["password"])
    M.logout()
    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, context=ssl.create_default_context(), timeout=30) as s:
        s.login(cfg["email"], cfg["password"])


# ============================================================ odkazy mailto:
MAILTO_PORT = 47219 + ((sum(ord(c) * (i + 1) for i, c in enumerate(PROFILE)) % 400) + 1 if PROFILE else 0)


def parse_mailto(url):
    """mailto:a@b.cz?subject=…&cc=…&body=… -> dict"""
    from urllib.parse import urlsplit, parse_qs, unquote
    u = urlsplit(url.strip())
    q = {k.lower(): v[0] for k, v in parse_qs(u.query, keep_blank_values=True).items()}
    to = unquote(u.path)
    if q.get("to"):
        to = ", ".join(x for x in (to, q["to"]) if x)
    return {"to": to, "cc": q.get("cc", ""), "bcc": q.get("bcc", ""),
            "subject": q.get("subject", ""), "body": q.get("body", "").replace("\r\n", "\n")}


def prepare_attachments(paths):
    """Soubory zkopíruje do Odchozí pošty, složky zabalí do ZIP. Vrací seznam cest pro Compose."""
    os.makedirs(OUT_DIR, exist_ok=True)
    prepared, skipped = [], []
    for source in paths:
        source = os.path.normpath(source.strip().strip('"'))
        stamp = f"{datetime.datetime.now():%Y%m%d%H%M%S%f}"
        try:
            if os.path.isdir(source):
                folder_name = os.path.basename(source.rstrip("\\/")) or "slozka"
                archive_base = os.path.join(OUT_DIR, f"{stamp}__{folder_name}")
                prepared.append(shutil.make_archive(archive_base, "zip", root_dir=source))
            elif os.path.isfile(source):
                target = os.path.join(OUT_DIR, f"{stamp}__{os.path.basename(source)}")
                shutil.copy2(source, target)
                prepared.append(target)
            else:
                skipped.append(source)
        except OSError as error:
            log_error(f"Příprava přílohy {source}", error)
            skipped.append(source)
    return prepared, skipped


START_LOCK = os.path.join(DATA_DIR, "spousteni.lock")


def hand_over_attachments(paths):
    """Více souborů = Windows spustí program víckrát najednou. První okno se spustí, ostatní mu soubory předají."""
    message = "attach:" + json.dumps(paths, ensure_ascii=False)
    if pass_to_running(message):
        return True
    os.makedirs(DATA_DIR, exist_ok=True)
    try:
        if os.path.exists(START_LOCK) and time.time() - os.path.getmtime(START_LOCK) > 30:
            os.remove(START_LOCK)                      # zapomenutý zámek
        os.close(os.open(START_LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        return False                                   # toto spuštění otevře okno
    except FileExistsError:
        for _attempt in range(60):                     # jiné spuštění právě otevírá okno – počkáme na něj
            time.sleep(0.25)
            if pass_to_running(message):
                return True
        return False
    except OSError:
        return False


def pass_to_running(url):
    """Když už program běží, předá mu odkaz a vrátí True."""
    try:
        with socket.create_connection(("127.0.0.1", MAILTO_PORT), timeout=1.5) as sck:
            sck.sendall(url.encode("utf-8"))
        return True
    except OSError:
        return False


# ============================================================ upozornění na novou poštu (Windows)
def badge_icon(n):
    """Malá červená ikona s číslem (pro hlavní panel). Vrací cestu k .ico nebo None."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except Exception:
        return None
    folder = os.path.join(DATA_DIR, "ikony"); os.makedirs(folder, exist_ok=True)
    txt = str(n) if n < 100 else "99+"
    path = os.path.join(folder, f"badge_{txt.replace('+', 'p')}.ico")
    if os.path.exists(path):
        return path
    S = 64
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, S - 1, S - 1], fill=(220, 38, 38, 255), outline=(255, 255, 255, 255), width=3)
    try:
        font = ImageFont.truetype("segoeuib.ttf", 40 if len(txt) == 1 else 30 if len(txt) == 2 else 22)
    except Exception:
        font = ImageFont.load_default()
    bb = d.textbbox((0, 0), txt, font=font)
    d.text(((S - (bb[2] - bb[0])) / 2 - bb[0], (S - (bb[3] - bb[1])) / 2 - bb[1]), txt, fill="white", font=font)
    im.save(path, sizes=[(16, 16), (24, 24), (32, 32), (48, 48)])
    return path


def tray_image(n):
    from PIL import Image, ImageDraw, ImageFont
    S = 64
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([2, 10, 62, 54], radius=8, fill=(30, 110, 210, 255))
    d.line([6, 16, 32, 36, 58, 16], fill="white", width=5)
    if n:
        txt = str(n) if n < 100 else "99"
        d.ellipse([30, 0, 63, 33], fill=(220, 38, 38, 255), outline="white", width=2)
        try:
            font = ImageFont.truetype("segoeuib.ttf", 22 if len(txt) == 1 else 17)
        except Exception:
            font = ImageFont.load_default()
        bb = d.textbbox((0, 0), txt, font=font)
        d.text((46.5 - (bb[2] - bb[0]) / 2 - bb[0], 16.5 - (bb[3] - bb[1]) / 2 - bb[1]), txt, fill="white", font=font)
    return im


class TaskbarBadge:
    """Číslo přes ikonu programu na hlavním panelu Windows (ITaskbarList3::SetOverlayIcon)."""
    def __init__(self, hwnd):
        import ctypes
        from ctypes import wintypes
        self.ct, self.wt, self.hwnd, self.ptr = ctypes, wintypes, hwnd, None
        ole32 = ctypes.windll.ole32
        ole32.CoInitialize(None)
        class GUID(ctypes.Structure):
            _fields_ = [("a", ctypes.c_ulong), ("b", ctypes.c_ushort), ("c", ctypes.c_ushort), ("d", ctypes.c_ubyte * 8)]
        clsid, iid = GUID(), GUID()
        ole32.CLSIDFromString("{56FDF344-FD6D-11d0-958A-006097C9A090}", ctypes.byref(clsid))
        ole32.CLSIDFromString("{ea1afb91-9e28-4b86-90e9-9e9f8a5eefaf}", ctypes.byref(iid))
        ptr = ctypes.c_void_p()
        hr = ole32.CoCreateInstance(ctypes.byref(clsid), None, 1, ctypes.byref(iid), ctypes.byref(ptr))
        if hr != 0 or not ptr.value:
            raise OSError("ITaskbarList3 není k dispozici")
        self.ptr = ptr
        self.vt = ctypes.cast(ptr, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p))).contents
        ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p)(self.vt[3])(ptr)          # HrInit
        self._set = ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, wintypes.HWND, wintypes.HICON,
                                       wintypes.LPCWSTR)(self.vt[18])                  # SetOverlayIcon
        self._icons = {}
        self.ct.windll.user32.LoadImageW.restype = wintypes.HANDLE
        self.ct.windll.user32.LoadImageW.argtypes = [wintypes.HINSTANCE, wintypes.LPCWSTR, wintypes.UINT,
                                                     ctypes.c_int, ctypes.c_int, wintypes.UINT]

    def set(self, n):
        hicon = None
        if n:
            path = badge_icon(n)
            if not path:
                return
            if path not in self._icons:
                self._icons[path] = self.ct.windll.user32.LoadImageW(None, path, 1, 16, 16, 0x10)
            hicon = self._icons[path]
        self._set(self.ptr, self.hwnd, hicon, f"{n} nepřečtených" if n else "")


def flash_window(hwnd, count=3):
    try:
        import ctypes
        from ctypes import wintypes
        class FLASHWINFO(ctypes.Structure):
            _fields_ = [("cbSize", wintypes.UINT), ("hwnd", wintypes.HWND), ("dwFlags", wintypes.DWORD),
                        ("uCount", wintypes.UINT), ("dwTimeout", wintypes.DWORD)]
        fi = FLASHWINFO(ctypes.sizeof(FLASHWINFO), hwnd, 0x2 | 0xC, count, 0)   # FLASHW_TRAY | FLASHW_TIMERNOFG
        ctypes.windll.user32.FlashWindowEx(ctypes.byref(fi))
    except Exception:
        pass


STARTUP_LNK = os.path.join(os.environ.get("APPDATA", ""), r"Microsoft\Windows\Start Menu\Programs\Startup",
                           f"Gmail Offline{TITLE_SUFFIX}.lnk")


def _pythonw():
    return sys.executable.replace("python.exe", "pythonw.exe")


def profile_app_id(name):
    """Označení aplikace pro Windows – stejné v okně i v zástupci, aby se okno ukázalo na připnuté ikoně."""
    return f"GmailOffline.{name}"


LNK_APPID_CS = r'''
using System;
using System.Runtime.InteropServices;
[ComImport, Guid("00021401-0000-0000-C000-000000000046")]
public class GoShellLink {}
[StructLayout(LayoutKind.Sequential, Pack = 4)]
public struct GoPropertyKey { public Guid fmtid; public uint pid; }
[StructLayout(LayoutKind.Explicit, Size = 24)]
public struct GoPropVariant { [FieldOffset(0)] public ushort vt; [FieldOffset(8)] public IntPtr p; }
[ComImport, InterfaceType(ComInterfaceType.InterfaceIsIUnknown), Guid("886D8EEB-8CF2-4446-8D02-CDBA1DBDCF99")]
public interface GoIPropertyStore {
    [PreserveSig] int GetCount(out uint count);
    [PreserveSig] int GetAt(uint index, out GoPropertyKey key);
    [PreserveSig] int GetValue(ref GoPropertyKey key, out GoPropVariant value);
    [PreserveSig] int SetValue(ref GoPropertyKey key, ref GoPropVariant value);
    [PreserveSig] int Commit();
}
[ComImport, InterfaceType(ComInterfaceType.InterfaceIsIUnknown), Guid("0000010b-0000-0000-C000-000000000046")]
public interface GoIPersistFile {
    [PreserveSig] int GetClassID(out Guid classId);
    [PreserveSig] int IsDirty();
    [PreserveSig] int Load([MarshalAs(UnmanagedType.LPWStr)] string file, uint mode);
    [PreserveSig] int Save([MarshalAs(UnmanagedType.LPWStr)] string file, [MarshalAs(UnmanagedType.Bool)] bool remember);
    [PreserveSig] int SaveCompleted([MarshalAs(UnmanagedType.LPWStr)] string file);
    [PreserveSig] int GetCurFile([MarshalAs(UnmanagedType.LPWStr)] out string file);
}
public static class GoLnkAppId {
    public static int Set(string lnk, string appId) {
        object link = new GoShellLink();
        int hr = ((GoIPersistFile)link).Load(lnk, 2);
        if (hr != 0) return hr;
        GoPropertyKey key = new GoPropertyKey();
        key.fmtid = new Guid("9F4C2855-9F79-4B39-A8D0-E1D42DE1D5F3"); key.pid = 5;
        GoPropVariant value = new GoPropVariant();
        value.vt = 31; value.p = Marshal.StringToCoTaskMemUni(appId);
        hr = ((GoIPropertyStore)link).SetValue(ref key, ref value);
        if (hr != 0) return hr;
        hr = ((GoIPropertyStore)link).Commit();
        if (hr != 0) return hr;
        return ((GoIPersistFile)link).Save(lnk, true);
    }
}
'''


def profile_shortcut_script(name, script, folder, ico):
    """PowerShell (pro -EncodedCommand): zástupce „Gmail Offline – název“ na ploše, s označením aplikace."""
    def q(text):
        return "'" + str(text).replace("'", "''") + "'"
    lines = [
        "$lnk = Join-Path ([Environment]::GetFolderPath('Desktop')) " + q(f"Gmail Offline – {name}.lnk"),
        "$s = (New-Object -ComObject WScript.Shell).CreateShortcut($lnk)",
        "$s.TargetPath = " + q(_pythonw()),
        "$s.Arguments = " + q(f'"{script}" --profile {name}'),
        "$s.WorkingDirectory = " + q(folder),
        "$s.IconLocation = " + q(f"{ico},0"),
        "$s.Description = " + q(f"Gmail Offline – {name}"),
        "$s.Save()",
        "try {",
        "Add-Type -TypeDefinition @'",
        LNK_APPID_CS.strip("\n"),
        "'@",
        "$hr = [GoLnkAppId]::Set($lnk, " + q(profile_app_id(name)) + ")",
        "if ($hr -ne 0) { [Console]::Error.WriteLine('AppUserModelID: kod ' + $hr) }",
        "} catch { [Console]::Error.WriteLine('AppUserModelID: ' + $_.Exception.Message) }",
    ]
    return base64.b64encode("\r\n".join(lines).encode("utf-16-le")).decode("ascii")


def make_profile_shortcut(name):
    """Vytvoří / obnoví zástupce dalšího účtu na ploše (barevná ikona + označení pro hlavní panel)."""
    if os.name != "nt":
        return False
    script = os.path.abspath(sys.argv[0])
    try:
        done = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-WindowStyle", "Hidden",
                               "-EncodedCommand",
                               profile_shortcut_script(name, script, os.path.dirname(script), profile_icon(name))],
                              creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0), timeout=90,
                              capture_output=True, text=True, errors="replace")
        problem = (done.stderr or "").strip()
        if done.returncode != 0 or (problem and "CLIXML" not in problem):
            log_error(f"Zástupce účtu {name}", RuntimeError(f"powershell kód {done.returncode}: {problem[:600]}"))
        return done.returncode == 0
    except Exception as e:
        log_error(f"Zástupce účtu {name}", e)
        return False


def refresh_profile_shortcuts():
    """Po instalaci nové verze jednou obnoví zástupce všech dalších účtů (hlavní okno, na pozadí)."""
    mark = os.path.join(DATA_DIR, "zastupci_verze.txt")
    try:
        with open(mark, encoding="utf-8") as f:
            if f.read().strip() == VERZE:
                return 0
    except OSError:
        pass
    count = sum(1 for name in list_profiles() if make_profile_shortcut(name))
    try:
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(mark, "w", encoding="utf-8") as f:
            f.write(VERZE)
    except OSError:
        pass
    return count


def open_profile(name, make_shortcut=True, color=None):
    """Spustí další účet v samostatném okně a (poprvé) mu vytvoří zástupce na ploše."""
    name = clean_profile(name)
    if not name:
        return False
    script = os.path.abspath(sys.argv[0])
    folder = os.path.dirname(script)
    if color in PROFILE_COLORS:
        try:
            os.makedirs(profile_dir(name), exist_ok=True)
            with open(os.path.join(profile_dir(name), "barva.txt"), "w", encoding="utf-8") as f:
                f.write(color)
        except OSError as e:
            log_error("Barva ikony dalšího účtu", e)
    if make_shortcut and os.name == "nt":
        make_profile_shortcut(name)
    subprocess.Popen([_pythonw(), script, "--profile", name], cwd=folder or None)
    return True


def set_autostart(on):
    if not on:
        try: os.remove(STARTUP_LNK)
        except OSError: pass
        return
    script = os.path.abspath(sys.argv[0])
    exe = sys.executable.replace("python.exe", "pythonw.exe")
    ico = profile_icon(PROFILE)
    profile_arg = f" --profile {PROFILE}" if PROFILE else ""
    ps = (f"$s=(New-Object -ComObject WScript.Shell).CreateShortcut('{STARTUP_LNK}');"
          f"$s.TargetPath='{exe}';$s.Arguments='\"{script}\"{profile_arg} --minimized';$s.WorkingDirectory='{os.path.dirname(script)}';"
          f"$s.IconLocation='{ico},0';$s.Save()")
    subprocess.run(["powershell", "-NoProfile", "-WindowStyle", "Hidden", "-Command", ps],
                   creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0), timeout=30)


# ============================================================ záloha a obnova
def default_backup_dir():
    for base in (r"G:\Můj disk", r"G:\My Drive", os.path.join(os.path.expanduser("~"), "Google Drive", "Můj disk")):
        if os.path.isdir(base):
            return os.path.join(base, "01_Offline_Gmail", "Zalohy")
    return os.path.join(os.path.expanduser("~"), "Documents", "GmailOffline_Zalohy")


def make_backup(path, with_mail=False):
    """ZIP: nastaveni.json + posta.db (bez pošty jen nastavení: složky, podpisy, odesílatelé, pořadí) + neodeslaná pošta."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmpdir = tempfile.mkdtemp(prefix="gmailoffline_")
    try:
        tmpdb = os.path.join(tmpdir, "posta.db")
        src = sqlite3.connect(DB_PATH, timeout=30)
        dst = sqlite3.connect(tmpdb)
        src.backup(dst)                        # konzistentní kopie i za běhu programu
        src.close()
        if not with_mail:
            dst.execute("DELETE FROM messages")
            dst.execute("DELETE FROM pending_seen")
            dst.execute("DELETE FROM actions WHERE kind IN ('trash','purge','move','copy','flag')")
            dst.execute("UPDATE labels SET last_uid=0, uidvalidity=0, server_count=-1, fetch_all=0")
            dst.commit()
            dst.execute("VACUUM")
        dst.close()
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(tmpdb, "posta.db")
            if os.path.exists(CFG_PATH):
                z.write(CFG_PATH, "nastaveni.json")
            for f in glob.glob(os.path.join(OUT_DIR, "*")):
                z.write(f, "odchozi/" + os.path.basename(f))
            z.writestr("info.txt", f"{APP} {VERZE}\nZáloha {'včetně pošty' if with_mail else 'nastavení'}\n"
                                   f"{datetime.datetime.now():%d.%m.%Y %H:%M}\n")
        return path
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def restore_backup(path):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        if "posta.db" not in names:
            raise ValueError("Soubor není záloha programu Gmail Offline.")
        os.makedirs(DATA_DIR, exist_ok=True)
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        for f in ("posta.db", "nastaveni.json"):            # pojistka: původní soubory schovat
            pth = os.path.join(DATA_DIR, f)
            if os.path.exists(pth):
                shutil.copy2(pth, pth + f".pred_obnovou_{stamp}")
        for f in ("posta.db-wal", "posta.db-shm"):
            try: os.remove(os.path.join(DATA_DIR, f))
            except OSError: pass
        for n in names:
            if n in ("posta.db", "nastaveni.json") or n.startswith("odchozi/"):
                target = os.path.join(DATA_DIR, *n.split("/"))
                os.makedirs(os.path.dirname(target), exist_ok=True)
                with z.open(n) as srcf, open(target, "wb") as out:
                    shutil.copyfileobj(srcf, out)


def auto_backup(cfg):
    """Jednou denně záloha nastavení do složky záloh; ponechá posledních 10."""
    if cfg.get("auto_backup", True) is False:
        return None
    today = datetime.date.today().isoformat()
    if cfg.get("last_backup") == today:
        return None
    folder = cfg.get("backup_dir") or default_backup_dir()
    path = os.path.join(folder, f"GmailOffline_zaloha_{datetime.datetime.now():%Y-%m-%d}.zip")
    make_backup(path, with_mail=False)
    old = sorted(glob.glob(os.path.join(folder, "GmailOffline_zaloha_*.zip")))
    for f in old[:-10]:
        try: os.remove(f)
        except OSError: pass
    return path


# ============================================================ GUI
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter import font as tkfont


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP} {VERZE}{TITLE_SUFFIX}")
        self.geometry("1150x720")
        self.minsize(800, 500)
        self.cfg = load_cfg()
        self.con = db(timeout=5)       # okno nikdy nečeká na databázi déle než 5 s
        self.report_callback_exception = self._callback_error
        ensure_identities(self.con, self.cfg)
        try:                                   # zprávy, kde se zobrazoval HTML kód místo textu
            for r in self.con.execute("SELECT id, raw FROM messages WHERE full=1 AND (body LIKE '%<td%' OR body LIKE '%<p %' OR body LIKE '%<table%')").fetchall():
                try:
                    self.con.execute("UPDATE messages SET body=? WHERE id=?", (parse_message(r["raw"])["body"], r["id"]))
                except Exception:
                    pass
            self.con.commit()
        except sqlite3.Error:
            pass
        try:                                   # jednorázová oprava už stažených zpráv
            rows = self.con.execute("SELECT id, body FROM messages WHERE body LIKE '%/url?%q=%'").fetchall()
            if rows:
                self.con.executemany("UPDATE messages SET body=? WHERE id=?", [(clean_links(r["body"]), r["id"]) for r in rows])
                self.con.commit()
        except sqlite3.Error:
            pass
        self.q = queue.Queue()
        self.busy = False
        self._pending_folders = set()
        self._folder_synced_at = {}
        self._last_only = []
        self.current = "INBOX"
        self.current_msg = None
        self._auto_job = None
        self._build()
        self._restore_window()
        self._start_listener()
        self._want_full = False
        self._force_next = False
        if not PROFILE:                          # v72: zástupci dalších účtů se po nové verzi obnoví sami
            threading.Thread(target=refresh_profile_shortcuts, daemon=True).start()
        self._watcher = MailWatcher(lambda: self.cfg, lambda folders: self.q.put(("mail_changed", folders)))
        self._watcher.start()
        self.after(1200, lambda: enable_file_drop(self, self.open_attach))
        self.tray = None; self.badge = None; self._last_unread = -1
        self.after(1500, self._init_notify)
        self._alarms_open = {}
        self._last_full_sync = 0
        self.bind("<Activate>", self._on_focus, add="+")   # okno se stalo aktivním (návrat z jiného programu)
        self.bind("<Map>", self._on_focus, add="+")        # obnovení z lišty / od hodin
        self.after(4000, self._check_reminders)
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.refresh_labels()
        self.after(200, self._poll)
        if not self.cfg.get("email") or not self.cfg.get("password"):
            self.after(300, self._first_start)
        else:
            self.after(500, self.start_sync)
        self._schedule_auto()
        self._schedule_drafts()

    # ---------------------------------------------------- vzhled
    def _build(self):
        bold = tkfont.nametofont("TkDefaultFont").copy(); bold.configure(weight="bold")
        self.bold = bold
        self.img = {k: tk.PhotoImage(data=v) for k, v in ICONS.items()}
        try:
            self.iconphoto(True, self.img["new"])
        except tk.TclError:
            pass
        if PROFILE and os.name == "nt":           # v70: další účet má vlastní barevnou ikonu okna i na hlavním panelu
            try:
                self.iconbitmap(default=profile_icon(PROFILE))
            except tk.TclError:
                pass

        # ---- nabídka jako v The Bat!
        mb = tk.Menu(self)
        m = tk.Menu(mb, tearoff=0)
        m.add_command(label="Nová zpráva\tCtrl+N", command=self.new_mail)
        m.add_command(label="Hromadná zpráva (adresy z Excelu)…", command=lambda: MassMail(self))
        m.add_command(label="Vybrat všechny zprávy\tCtrl+A", command=self.select_all_messages)
        m.add_command(label="Přesunout vybrané do štítku…\tM", command=lambda: self.move_to_folder_dialog(False))
        m.add_command(label="Kopírovat vybrané do štítku…", command=lambda: self.move_to_folder_dialog(True))
        m.add_command(label="Odpovědět\tCtrl+R", command=lambda: self.reply(False))
        m.add_command(label="Odpovědět všem\tCtrl+Shift+R", command=lambda: self.reply(True))
        m.add_command(label="Přeposlat\tCtrl+F", command=self.forward)
        m.add_command(label="Otevřít koncept", command=self.edit_draft)
        m.add_command(label="Odeslat koncept hned", command=self.send_draft_now)
        m.add_separator()
        m.add_command(label="Označit praporkem / zrušit\tCtrl+G", command=self.toggle_flag)
        m.add_command(label="Smazat (do koše)\tDelete", command=self.delete_selected)
        m.add_command(label="Uložit přílohy…", command=self.save_attachments)
        m.add_separator()
        m.add_command(label="Konec", command=self.quit_app)
        mb.add_cascade(label="Zpráva", menu=m)
        m = tk.Menu(mb, tearoff=0)
        m.add_command(label="Synchronizovat\tF2", command=self.sync_now)
        m.add_command(label="Podpis, odesílatel a mazání složky…", command=lambda: self.open_labels(self.current))
        m.add_command(label="Všechny složky – podpisy, odesílatelé a mazání…", command=self.open_labels)
        m.add_separator()
        m.add_command(label="Stáhnout všechny zprávy této složky", command=self.fetch_all)
        m.add_separator()
        m.add_command(label="▲ Posunout složku nahoru\tAlt+↑", command=lambda: self.move_folder(-1))
        m.add_command(label="▼ Posunout složku dolů\tAlt+↓", command=lambda: self.move_folder(1))
        m.add_command(label="Vrátit abecední pořadí složek", command=self.reset_order)
        mb.add_cascade(label="Složka", menu=m)
        m = tk.Menu(mb, tearoff=0)
        m.add_command(label="Nastavení účtu…", command=self.open_settings)
        m.add_command(label="Odesílatelé (adresy Od:)…", command=lambda: Identities(self))
        m.add_command(label="Podpisy…", command=lambda: Signatures(self))
        m.add_separator()
        m.add_command(label="Další účet v novém okně…", command=self.open_other_account)
        mb.add_cascade(label="Účet", menu=m)
        m = tk.Menu(mb, tearoff=0)
        self.lock_geo = tk.BooleanVar(value=bool(self.cfg.get("lock_geometry")))
        m.add_command(label="Zapamatovat polohu a velikost okna teď", command=self.save_window)
        m.add_checkbutton(label="Zamknout polohu okna (vždy otevírat na zapamatovaném místě)",
                          variable=self.lock_geo, command=self._lock_changed)
        m.add_command(label="Výchozí poloha okna", command=self.reset_window)
        m.add_separator()
        self.opt_notify = tk.BooleanVar(value=self.cfg.get("notify", True) is not False)
        self.opt_tray = tk.BooleanVar(value=bool(self.cfg.get("close_to_tray")))
        self.opt_taskbar = tk.BooleanVar(value=bool(self.cfg.get("close_to_taskbar")))
        self.opt_autostart = tk.BooleanVar(value=os.path.exists(STARTUP_LNK))
        m.add_checkbutton(label="Oznámení o nové poště", variable=self.opt_notify,
                          command=lambda: self._set_opt("notify", self.opt_notify.get()))
        dnd_menu = tk.Menu(m, tearoff=0)
        for dnd_label, dnd_choice in DND_OPTIONS:
            dnd_menu.add_command(label=dnd_label, command=lambda choice=dnd_choice: self.set_dnd(choice))
        dnd_menu.add_separator()
        dnd_menu.add_command(label="Vypnout Nerušit", command=lambda: self.set_dnd(None))
        m.add_cascade(label="🔕 Nerušit", menu=dnd_menu)
        m.add_command(label="Sloupce… (zobrazit / schovat)", command=lambda: self._columns_menu().tk_popup(
            self.winfo_pointerx(), self.winfo_pointery()))
        m.add_checkbutton(label="Při zavření okna jen sbalit na lištu (ikona ukazuje nepřečtené)", variable=self.opt_taskbar,
                          command=lambda: self._set_close_mode("close_to_taskbar"))
        m.add_checkbutton(label="Při zavření okna jen skrýt k hodinám (hlídat poštu dál)", variable=self.opt_tray,
                          command=lambda: self._set_close_mode("close_to_tray"))
        m.add_checkbutton(label="Spouštět po přihlášení do Windows", variable=self.opt_autostart,
                          command=self._toggle_autostart)
        mb.add_cascade(label="Zobrazit", menu=m)
        m = tk.Menu(mb, tearoff=0)
        m.add_command(label="Filtry spravujete v Gmailu (otevřít v prohlížeči)",
                      command=lambda: __import__("webbrowser").open("https://mail.google.com/mail/u/0/#settings/filters"))
        m.add_command(label="⏰ Nová připomínka…", command=lambda: Reminder(self))
        m.add_command(label="⏰ Seznam připomínek…", command=lambda: ReminderList(self))
        m.add_separator()
        m.add_command(label="Zálohovat nastavení…", command=lambda: self.backup_now(False))
        m.add_command(label="Zálohovat vše včetně pošty…", command=lambda: self.backup_now(True))
        m.add_command(label="Obnovit ze zálohy…", command=self.restore_now)
        self.auto_bk = tk.BooleanVar(value=self.cfg.get("auto_backup", True) is not False)
        m.add_checkbutton(label="Automatická denní záloha nastavení na Google Disk", variable=self.auto_bk,
                          command=lambda: (self.cfg.__setitem__("auto_backup", bool(self.auto_bk.get())), save_cfg(self.cfg)))
        m.add_command(label="Otevřít složku se zálohami", command=self._open_backup_dir)
        m.add_separator()
        m.add_command(label="Otevřít složku s daty", command=lambda: os.startfile(DATA_DIR) if hasattr(os, "startfile") else None)
        m.add_command(label="🧾 Otevřít složku s fakturami", command=self.open_invoice_folder)
        mb.add_cascade(label="Nástroje", menu=m)
        m = tk.Menu(mb, tearoff=0)
        m.add_command(label="Klávesové zkratky\t?", command=self.show_shortcuts)
        m.add_command(label="Paleta příkazů\tCtrl+K", command=self.open_palette)
        m.add_separator()
        m.add_command(label="O programu", command=lambda: messagebox.showinfo(
            APP, f"{APP} {VERZE}\n\nProgram vznikl na zadání Michala Opletala.\n"
                 f"Veškerý kód vytvořila AI Claude od společnosti Anthropic.\n"
                 f"Volně šiřitelný pod licencí MIT, bez záruky.\n\nData: {DATA_DIR}"))
        mb.add_cascade(label="Nápověda", menu=m)
        self.config(menu=mb)
        for seq, fn in (("<Control-n>", self.new_mail), ("<Control-r>", lambda: self.reply(False)),
                        ("<Control-R>", lambda: self.reply(True)), ("<Control-f>", self.forward),
                        ("<Control-g>", self.toggle_flag), ("<F2>", self.sync_now),
                        ("<Control-p>", lambda: self.print_messages()), ("<Control-k>", self.open_palette)):
            self.bind(seq, lambda e, f=fn: f())

        # ---- lišta s ikonami
        bar = ttk.Frame(self, padding=(4, 3)); bar.pack(fill="x")
        for key, txt, cmd in (("sync", "Přijmout", self.sync_now), ("new", "Nová", self.new_mail),
                              ("reply", "Odpovědět", lambda: self.reply(False)),
                              ("replyall", "Všem", lambda: self.reply(True)), ("forward", "Přeposlat", self.forward),
                              ("draft", "Koncept", self.edit_draft), (None, None, None),
                              ("trash", "Smazat", self.delete_selected), ("alarm", "Připomenout", self.new_reminder),
                              ("print", "Tisk", lambda: self.print_messages()),
                              (None, None, None),
                              ("labels", "Podpisy", lambda: self.open_labels(self.current)),
                              ("settings", "Nastavení", self.open_settings)):
            if key is None:
                ttk.Separator(bar, orient="vertical").pack(side="left", fill="y", padx=6); continue
            ttk.Button(bar, image=self.img[key], text=txt, compound="top", style="Tool.TButton",
                       command=cmd, width=10).pack(side="left", padx=1)
        sf = ttk.Frame(bar); sf.pack(side="right", padx=6)
        ttk.Label(sf, text="🔍").pack(side="left")
        self.search = tk.StringVar()
        self.search_entry = ttk.Entry(sf, textvariable=self.search, width=30)
        self.search_entry.pack(side="left")
        self.search_entry.bind("<Escape>", lambda event: (self.search.set(""), self.tree_m.focus_set()))
        self._search_job = None
        self.search.trace_add("write", lambda *a: self._search_later())

        main = ttk.PanedWindow(self, orient="horizontal"); main.pack(fill="both", expand=True)
        self._pane_main = main
        # ---- strom složek: Název | Nepřečtené | Celkem
        left = ttk.Frame(main); main.add(left, weight=1)
        self.tree_l = ttk.Treeview(left, columns=("ne", "celk"), selectmode="browse")
        self.tree_l.heading("#0", text="Název", anchor="w"); self.tree_l.heading("ne", text="Ne"); self.tree_l.heading("celk", text="Celkem")
        self.tree_l.column("#0", width=230); self.tree_l.column("ne", width=45, anchor="e", stretch=False)
        self.tree_l.column("celk", width=60, anchor="e", stretch=False)
        sl = ttk.Scrollbar(left, command=self.tree_l.yview); self.tree_l.configure(yscrollcommand=sl.set)
        self.tree_l.pack(side="left", fill="both", expand=True); sl.pack(side="right", fill="y")
        self.tree_l.bind("<<TreeviewSelect>>", self._label_selected)
        self.tree_l.bind("<Configure>", self._fit_folder_columns)
        self.tree_l.tag_configure("unread", font=bold)
        self.tree_l.tag_configure("drop", background="#cfe3ff")
        self.tree_l.tag_configure("subunread", foreground="#0b57d0", font=bold)   # nepřečtené v podsložce
        self.folder_menu = tk.Menu(self, tearoff=0)
        self.folder_menu.add_command(label="Podpis, odesílatel a mazání složky…", command=lambda: self.open_labels(self.current))
        self.folder_menu.add_command(label="🎨 Barva složky…", command=self.choose_folder_color)
        self.folder_menu.add_command(label="Zrušit barvu složky", command=lambda: self.set_folder_color(""))
        self.folder_menu.add_command(label="Nová zpráva z této složky", command=self.new_mail)
        self.folder_menu.add_command(label="Stáhnout všechny zprávy této složky", command=self.fetch_all)
        self.folder_menu.add_separator()
        self.folder_menu.add_command(label="▲ Posunout nahoru\tAlt+↑", command=lambda: self.move_folder(-1))
        self.folder_menu.add_command(label="▼ Posunout dolů\tAlt+↓", command=lambda: self.move_folder(1))
        self.folder_menu.add_command(label="Vrátit abecední pořadí složek", command=self.reset_order)
        self.folder_menu.add_separator()
        self.folder_menu.add_command(label="Synchronizovat", command=self.sync_now)
        self.tree_l.bind("<Button-3>", lambda event: self._heading_menu(event, self.tree_l) or self._folder_menu(event))
        self.tree_l.bind("<Alt-Up>", lambda e: self.move_folder(-1))
        self.tree_l.bind("<Alt-Down>", lambda e: self.move_folder(1))
        self.tree_l.bind("<ButtonPress-1>", self._drag_start, add="+")
        self.tree_l.bind("<ButtonRelease-1>", self._drag_end, add="+")

        right = ttk.PanedWindow(main, orient="vertical"); main.add(right, weight=4)
        self._pane_right = right
        lf = ttk.Frame(right); right.add(lf, weight=2)
        cols = ("att", "flag", "od", "komu", "predmet", "prijata")
        self.tree_m = ttk.Treeview(lf, columns=cols, selectmode="extended")
        self.tree_m.heading("#0", image=self.img["unread"]); self.tree_m.column("#0", width=34, stretch=False)
        self.tree_m.heading("att", image=self.img["clip"]); self.tree_m.column("att", width=26, stretch=False, anchor="center")
        self.tree_m.heading("flag", image=self.img["flag"]); self.tree_m.column("flag", width=26, stretch=False, anchor="center")
        for c, t, w in (("od", "Odesílatel", 200), ("komu", "Příjemce", 170), ("predmet", "Předmět", 380), ("prijata", "Přijata", 120)):
            self.tree_m.heading(c, text=t, anchor="w", command=lambda c=c: self._sort_by(c))
            self.tree_m.column(c, width=w, stretch=(c == "predmet"))
        sb = ttk.Scrollbar(lf, command=self.tree_m.yview); self.tree_m.configure(yscrollcommand=sb.set)
        self.tree_m.pack(side="left", fill="both", expand=True); sb.pack(side="right", fill="y")
        self.tree_m.tag_configure("unread", font=bold)
        self.tree_m.tag_configure("flagged", foreground="#c62828")
        self.tree_m.tag_configure("error", foreground="#b00020")
        self.tree_m.bind("<<TreeviewSelect>>", self._msg_selected)
        self.tree_m.bind("<Configure>", self._fit_columns)
        self.tree_m.bind("<Delete>", self.delete_selected)
        self.tree_m.bind("<Return>", self._open_outbox)
        self.tree_m.bind("<Double-1>", self._open_outbox)
        self.tree_m.bind("<Button-1>", self._list_click, add="+")
        self.tree_m.bind("<ButtonPress-1>", self._mdrag_press, add="+")
        self.tree_m.bind("<B1-Motion>", self._mdrag_motion)
        self.tree_m.bind("<ButtonRelease-1>", self._mdrag_release, add="+")
        self._mdrag = None
        self.tree_m.bind("<Button-3>", self._msg_menu)
        self.msg_menu = tk.Menu(self, tearoff=0)
        for txt, cmd in (("🗗 Otevřít v novém okně", lambda: self.open_message_window()),
                         ("🌐 Zobrazit v prohlížeči", lambda: self.open_in_browser()),
                         ("🖨 Vytisknout…", lambda: self.print_messages()), (None, None),
                         ("📝 Otevřít koncept", self.edit_draft), ("📤 Odeslat koncept hned", self.send_draft_now), (None, None),
                         ("Odpovědět", lambda: self.reply(False)), ("Odpovědět všem", lambda: self.reply(True)),
                         ("Přeposlat", self.forward), (None, None),
                         ("Označit praporkem / zrušit", self.toggle_flag), ("Přečtené / nepřečtené\tU", self.toggle_seen),
                         ("📅 Přidat pozvánku do kalendáře", lambda: self.add_to_calendar()),
                         ("Kopírovat předmět", lambda: self._copy_field("subject")),
                         ("Kopírovat adresu odesílatele", lambda: self._copy_field("sender")),
                         ("Uložit přílohy…", self.save_attachments), ("🧾 Uložit jako fakturu na Google Disk", self.save_as_invoice),
                         ("⏰ Připomenout…", self.new_reminder), (None, None),
                         ("☑ Vybrat všechny zprávy\tCtrl+A", self.select_all_messages),
                         ("📂 Přesunout do štítku…", lambda: self.move_to_folder_dialog(False)),
                         ("📋 Kopírovat do štítku…", lambda: self.move_to_folder_dialog(True)), (None, None),
                         ("Smazat", self.delete_selected)):
            if txt is None:
                self.msg_menu.add_separator()
            else:
                self.msg_menu.add_command(label=txt, command=cmd)
        self.sort = ("prijata", True)
        self.bind("<Key>", self._shortcut, add="+")
        self.tree_m.bind("<Control-a>", lambda event: self.select_all_messages())
        self.tree_m.bind("<Control-A>", lambda event: self.select_all_messages())

        pf = ttk.Frame(right); right.add(pf, weight=3)
        # ---- záložky jako v The Bat!
        self.tabs = ttk.Notebook(pf); self.tabs.pack(fill="x")
        for t in ("Všechny", "Nepřečtené", "S praporkem", "S přílohami"):
            self.tabs.add(ttk.Frame(self.tabs, height=1), text=t)
        self.tabs.bind("<<NotebookTabChanged>>", lambda e: self.refresh_list())
        inner = ttk.Frame(pf, padding=(6, 4)); inner.pack(fill="both", expand=True)
        card = ttk.Frame(inner, style="Card.TFrame", padding=(12, 8)); card.pack(fill="x")
        self.hdr_subject = AddressText(card, self)
        self.hdr_subject.pack(fill="x")
        from_row = ttk.Frame(card, style="Card.TFrame"); from_row.pack(fill="x", pady=(2, 0))
        self.hdr_date = ttk.Label(from_row, text="", style="CardMuted.TLabel", anchor="e")
        self.hdr_date.pack(side="right")
        self.hdr_from = AddressText(from_row, self)
        self.hdr_from.pack(side="left", fill="x", expand=True)
        self.hdr = AddressText(card, self); self.hdr.pack(fill="x", pady=(2, 0))
        af = ttk.Frame(inner); af.pack(fill="x", pady=(4, 0))
        self.att_lbl = ttk.Label(af, text="", foreground="#555"); self.att_lbl.pack(side="left")
        self.att_btn = ttk.Button(af, text="💾 Uložit přílohy…", command=self.save_attachments, style="Accent.TButton")
        self.att_open = ttk.Frame(af)
        self.web_btn = ttk.Button(af, text="🌐 Zobrazit v prohlížeči", command=lambda: self.open_in_browser())
        self.win_btn = ttk.Button(af, text="🗗 Otevřít v novém okně", command=lambda: self.open_message_window())
        self.tr_btn = ttk.Button(af, text="🌐 Přeložit do češtiny", command=lambda: self.translate_current())
        self.code_btn = ttk.Button(af, text="", style="Accent.TButton", command=self._copy_code)
        self.cal_btn = ttk.Button(af, text="📅 Přidat do kalendáře", style="Accent.TButton",
                                  command=lambda: self.add_to_calendar(self.current_msg))
        self._login_code = ""
        self._showing_tr = False
        tf = ttk.Frame(inner); tf.pack(fill="both", expand=True, pady=(4, 0))
        self.view = tk.Text(tf, wrap="word", font=("Segoe UI", 10), relief="flat", padx=8, pady=6)
        vs = ttk.Scrollbar(tf, command=self.view.yview); self.view.configure(yscrollcommand=vs.set)
        self.view.pack(side="left", fill="both", expand=True); vs.pack(side="right", fill="y")
        self.view.configure(state="disabled")
        self.view.tag_configure("link", foreground="#1a5fb4", underline=True)
        self.view.tag_bind("link", "<Enter>", self._link_enter)
        self.view.tag_bind("link", "<Leave>", self._link_leave)
        self.view.tag_bind("link", "<Button-1>", self._link_click)
        self.view.tag_bind("link", "<Button-3>", self._link_menu)
        self._links = {}

        sbar = ttk.Frame(self, style="Status.TFrame"); sbar.pack(fill="x", side="bottom", before=main)
        self.status = tk.StringVar(value="Připraveno")
        self.counts = tk.StringVar(value="")
        self.dnd_lbl = ttk.Label(sbar, text="", foreground="#b3261e", padding=(6, 2), cursor="hand2")
        self.dnd_lbl.bind("<Button-1>", lambda event: messagebox.askyesno(APP, "Vypnout Nerušit?") and self.set_dnd(None))
        self.dnd_anchor = ttk.Label(sbar, textvariable=self.status, anchor="w", padding=(6, 3), style="Status.TLabel")
        self.dnd_anchor.pack(side="left", fill="x", expand=True)
        self.after(500, self._dnd_tick)
        ttk.Separator(sbar, orient="vertical").pack(side="left", fill="y")
        ttk.Label(sbar, textvariable=self.counts, anchor="e", padding=(8, 3), style="Status.TLabel").pack(side="right")
        self.apply_theme()
        self.after(200, self.apply_columns)

    # ---------------------------------------------------- motiv, zkratky, paleta
    def apply_theme(self):
        theme = THEMES.get(self.cfg.get("theme", "light"), THEMES["light"])
        accent = ACCENTS.get(self.cfg.get("accent", "Modrá"), ACCENTS["Modrá"])
        row_height, font_size = DENSITIES.get(self.cfg.get("density", "Normální"), DENSITIES["Normální"])
        self.theme_colors = dict(theme, accent=accent)
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        base_font = ("Segoe UI", font_size)
        for font_name in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont"):
            try:
                tkfont.nametofont(font_name).configure(family="Segoe UI", size=font_size)
            except tk.TclError:
                pass
        self.bold.configure(family="Segoe UI", size=font_size, weight="bold")
        self.configure(background=theme["bg"])
        style.configure(".", background=theme["bg"], foreground=theme["fg"], bordercolor=theme["border"],
                        lightcolor=theme["bg"], darkcolor=theme["bg"], troughcolor=theme["bg"],
                        fieldbackground=theme["panel"], selectbackground=accent, selectforeground="#ffffff",
                        insertcolor=theme["fg"], font=base_font)
        style.configure("TFrame", background=theme["bg"])
        style.configure("TLabel", background=theme["bg"], foreground=theme["fg"])
        style.configure("TLabelframe", background=theme["bg"], bordercolor=theme["border"])
        style.configure("TLabelframe.Label", background=theme["bg"], foreground=theme["muted"])
        style.configure("TCheckbutton", background=theme["bg"], foreground=theme["fg"])
        style.map("TCheckbutton", background=[("active", theme["bg"])])
        style.configure("TButton", background=theme["panel"], foreground=theme["fg"], bordercolor=theme["border"],
                        focuscolor=accent, padding=(10, 4), relief="flat")
        style.map("TButton", background=[("pressed", theme["head"]), ("active", theme["head"])],
                  bordercolor=[("active", accent)])
        style.configure("Tool.TButton", padding=(4, 3), background=theme["bg"], bordercolor=theme["bg"], relief="flat")
        style.map("Tool.TButton", background=[("pressed", theme["head"]), ("active", theme["head"])],
                  bordercolor=[("active", theme["border"])])
        style.configure("Accent.TButton", background=accent, foreground="#ffffff", bordercolor=accent)
        style.map("Accent.TButton", background=[("active", accent), ("pressed", accent)], foreground=[("active", "#ffffff")])
        style.configure("Send.TButton", background=accent, foreground="#ffffff", bordercolor=accent,
                        font=("Segoe UI", font_size, "bold"), padding=(14, 4))
        style.map("Send.TButton", background=[("active", accent), ("pressed", accent)], foreground=[("active", "#ffffff")])
        style.configure("TEntry", fieldbackground=theme["panel"], foreground=theme["fg"], bordercolor=theme["border"],
                        lightcolor=theme["border"], padding=4)
        style.map("TEntry", bordercolor=[("focus", accent)], lightcolor=[("focus", accent)])
        style.configure("TCombobox", fieldbackground=theme["panel"], foreground=theme["fg"], background=theme["panel"],
                        arrowcolor=theme["fg"], bordercolor=theme["border"])
        style.map("TCombobox", fieldbackground=[("readonly", theme["panel"])], foreground=[("readonly", theme["fg"])])
        style.configure("TSpinbox", fieldbackground=theme["panel"], foreground=theme["fg"], arrowcolor=theme["fg"])
        style.configure("Treeview", background=theme["panel"], fieldbackground=theme["panel"], foreground=theme["fg"],
                        rowheight=row_height, borderwidth=0, relief="flat", font=base_font)
        style.map("Treeview", background=[("selected", accent)], foreground=[("selected", "#ffffff")])
        style.configure("Treeview.Heading", background=theme["head"], foreground=theme["muted"], relief="flat",
                        bordercolor=theme["border"], font=("Segoe UI", font_size - 1), padding=(6, 4))
        style.map("Treeview.Heading", background=[("active", theme["border"])])
        style.configure("TNotebook", background=theme["bg"], bordercolor=theme["border"], tabmargins=(2, 4, 2, 0))
        style.configure("TNotebook.Tab", background=theme["bg"], foreground=theme["muted"], padding=(12, 4),
                        bordercolor=theme["border"])
        style.map("TNotebook.Tab", background=[("selected", theme["panel"])], foreground=[("selected", accent)])
        style.configure("TPanedwindow", background=theme["border"])
        style.configure("Sash", sashthickness=5, gripcount=0, background=theme["bg"])
        thumb = "#9aa3af" if self.cfg.get("theme") != "dark" else "#6b7280"
        for scrollbar_style in ("TScrollbar", "Vertical.TScrollbar", "Horizontal.TScrollbar"):
            style.configure(scrollbar_style, background=thumb, troughcolor=theme["head"], bordercolor=theme["border"],
                            lightcolor=thumb, darkcolor=thumb, arrowcolor=theme["fg"], gripcount=0,
                            arrowsize=int(15 * self.winfo_fpixels("1i") / 96), width=int(15 * self.winfo_fpixels("1i") / 96))
            style.map(scrollbar_style, background=[("pressed", accent), ("active", accent)],
                      lightcolor=[("pressed", accent), ("active", accent)], darkcolor=[("pressed", accent), ("active", accent)])
        style.configure("Card.TFrame", background=theme["card"], bordercolor=theme["border"], relief="solid", borderwidth=1)
        style.configure("CardTitle.TLabel", background=theme["card"], foreground=theme["fg"],
                        font=("Segoe UI", font_size + 3, "bold"))
        style.configure("CardFrom.TLabel", background=theme["card"], foreground=accent, font=("Segoe UI", font_size, "bold"))
        style.configure("CardMuted.TLabel", background=theme["card"], foreground=theme["muted"])
        style.configure("Status.TFrame", background=theme["head"])
        style.configure("Status.TLabel", background=theme["head"], foreground=theme["muted"])
        for tree in (self.tree_l, self.tree_m):
            tree.tag_configure("unread", font=self.bold, foreground=theme["unread_fg"])
        self.tree_m.tag_configure("odd", background=theme["stripe"])
        self.tree_m.tag_configure("flagged", foreground="#e11d48")
        tint = blend_colors(accent, theme["panel"], 0.18)
        self.tree_l.tag_configure("subunread", foreground=accent, background=tint,
                                  font=(self.bold.cget("family"), self.bold.cget("size") + 1, "bold"))
        self.tree_l.tag_configure("drop", background=theme["head"])
        self.view.configure(background=theme["panel"], foreground=theme["fg"], insertbackground=theme["fg"],
                            selectbackground=accent, selectforeground="#ffffff", font=("Segoe UI", font_size + 1),
                            padx=14, pady=10, spacing1=1, spacing3=2, highlightthickness=0, borderwidth=0)
        self.view.tag_configure("link", foreground=accent if self.cfg.get("theme") != "dark" else "#7cb3ff")
        self.hdr_from.configure(background=theme["card"], foreground=accent, font=("Segoe UI", font_size, "bold"),
                                selectbackground=accent, selectforeground="#ffffff", insertbackground=theme["card"])
        self.hdr_subject.configure(background=theme["card"], foreground=theme["fg"], font=("Segoe UI", font_size + 3, "bold"),
                                   selectbackground=accent, selectforeground="#ffffff", insertbackground=theme["card"])
        self.hdr.configure(background=theme["card"], foreground=theme["muted"], font=("Segoe UI", font_size),
                           selectbackground=accent, selectforeground="#ffffff", insertbackground=theme["card"])

    def _search_later(self):
        """Hledání až po krátké pauze v psaní – okno nezamrzá při každém písmenu."""
        if self._search_job:
            self.after_cancel(self._search_job)
        self._search_job = self.after(250, self._search_now)

    def _search_now(self):
        self._search_job = None
        self.refresh_list()

    def _copy_field(self, field):
        selected = [iid for iid in self.tree_m.selection() if iid.startswith("m")]
        if not selected:
            return
        row = self.con.execute(f"SELECT {field} FROM messages WHERE id=?", (int(selected[0][1:]),)).fetchone()
        value = (row[field] if row else "") or ""
        if field == "sender":
            value = parseaddr(value)[1] or value
        self.clipboard_clear(); self.clipboard_append(value)
        self.status.set(f"Zkopírováno: {value}")

    def _copy_code(self):
        if self._login_code:
            self.clipboard_clear(); self.clipboard_append(self._login_code)
            self.status.set(f"Kód {self._login_code} je zkopírovaný – vložte ho Ctrl+V.")

    def _is_typing(self, event):
        widget_class = event.widget.winfo_class() if hasattr(event.widget, "winfo_class") else ""
        if widget_class in ("TEntry", "Entry", "TCombobox", "Spinbox", "TSpinbox"):
            return True
        return widget_class == "Text" and str(event.widget.cget("state")) == "normal"

    def _shortcut(self, event):
        if self._is_typing(event) or event.state & 0x4 or event.state & 0x20000:
            return None
        actions = {"j": lambda: self._move_selection(1), "k": lambda: self._move_selection(-1),
                   "o": self._open_outbox, "c": self.new_mail, "r": lambda: self.reply(False),
                   "a": lambda: self.reply(True), "f": self.forward, "numbersign": self.delete_selected,
                   "u": self.toggle_seen, "s": self.toggle_flag, "slash": self._focus_search,
                   "question": self.show_shortcuts, "p": lambda: self.print_messages(),
                   "m": lambda: self.move_to_folder_dialog(False)}
        action = actions.get(event.keysym)
        if action is None:
            return None
        action()
        return "break"

    def _move_selection(self, step):
        rows = self.tree_m.get_children()
        if not rows:
            return
        selected = self.tree_m.selection()
        index = rows.index(selected[0]) + step if selected and selected[0] in rows else 0
        index = max(0, min(len(rows) - 1, index))
        self.tree_m.selection_set(rows[index]); self.tree_m.see(rows[index]); self.tree_m.focus(rows[index])

    def _focus_search(self):
        self.search_entry.focus_set(); self.search_entry.select_range(0, "end")

    def toggle_seen(self):
        selected = [iid for iid in self.tree_m.selection() if iid.startswith("m")]
        if not selected:
            return
        first = self.con.execute("SELECT seen FROM messages WHERE id=?", (int(selected[0][1:]),)).fetchone()
        new_seen = 0 if first and first["seen"] else 1
        for iid in selected:
            row = self.con.execute("SELECT id, label, uid FROM messages WHERE id=?", (int(iid[1:]),)).fetchone()
            if not row:
                continue
            self.con.execute("UPDATE messages SET seen=? WHERE id=?", (new_seen, row["id"]))
            self.con.execute("DELETE FROM pending_seen WHERE label=? AND uid=?", (row["label"], row["uid"]))
            self.con.execute("INSERT INTO actions(kind,label,uid,data) VALUES('seen',?,?,?)",
                             (row["label"], row["uid"], b"+" if new_seen else b"-"))
            tags = tuple(tag for tag in self.tree_m.item(iid, "tags") if tag != "unread") + (() if new_seen else ("unread",))
            self.tree_m.item(iid, image=self.img["read" if new_seen else "unread"], tags=tags)
        self.con.commit()
        self._skip_autoseen = not new_seen
        self._update_label_counts()
        self.status.set("Označeno jako přečtené." if new_seen else "Označeno jako nepřečtené.")

    def _palette_actions(self):
        return [("Nová zpráva", "C", self.new_mail), ("Odpovědět", "R", lambda: self.reply(False)),
                ("Odpovědět všem", "A", lambda: self.reply(True)), ("Přeposlat", "F", self.forward),
                ("Smazat", "#  /  Delete", self.delete_selected), ("Přečtené / nepřečtené", "U", self.toggle_seen),
                ("Praporek", "S", self.toggle_flag), ("Tisk", "P", lambda: self.print_messages()),
                ("Hledat", "/", self._focus_search), ("Synchronizovat", "F2", self.sync_now),
                ("Otevřít v novém okně", "O  /  Enter", lambda: self.open_message_window()),
                ("Zobrazit v prohlížeči", "", lambda: self.open_in_browser()),
                ("Připomenout…", "", self.new_reminder), ("Nastavení účtu", "", self.open_settings),
                ("Podpisy", "", lambda: Signatures(self)),
                ("Složky – podpisy, odesílatelé a mazání", "", lambda: self.open_labels()),
                ("Nerušit 1 hodinu", "", lambda: self.set_dnd(60)), ("Vypnout Nerušit", "", lambda: self.set_dnd(None)),
                ("Světlý motiv", "", lambda: self._set_theme("light")), ("Tmavý motiv", "", lambda: self._set_theme("dark")),
                ("Uložit jako fakturu na Google Disk", "", self.save_as_invoice),
                ("Otevřít složku s fakturami", "", self.open_invoice_folder),
                ("Klávesové zkratky", "?", self.show_shortcuts)] + \
               [(f"Přejít do složky: {row['name'].split('/')[-1]}", "", lambda raw=row["raw"]: self._goto_folder(raw))
                for row in self.con.execute("SELECT raw, name FROM labels WHERE sync=1 ORDER BY name")]

    def _goto_folder(self, raw):
        if self.tree_l.exists(raw):
            self.tree_l.see(raw); self.tree_l.selection_set(raw)

    def _set_theme(self, theme_name):
        self.cfg["theme"] = theme_name; save_cfg(self.cfg); self.apply_theme()

    def open_palette(self):
        CommandPalette(self, self._palette_actions())

    def show_shortcuts(self):
        lines = ["J / K  –  další / předchozí zpráva", "O nebo Enter  –  otevřít zprávu", "C  –  nová zpráva",
                 "R / A / F  –  odpovědět / všem / přeposlat", "# nebo Delete  –  smazat", "U  –  přečtené / nepřečtené",
                 "S  –  praporek", "P  –  tisk", "Ctrl+A  –  vybrat všechny zprávy", "M  –  přesunout do štítku", "/  –  hledat", "Ctrl+K  –  paleta příkazů", "F2  –  synchronizovat",
                 "Ctrl+Enter  –  odeslat (v okně zprávy)", "?  –  tento přehled"]
        messagebox.showinfo("Klávesové zkratky", "\n".join(lines), parent=self)

    # ---------------------------------------------------- strom složek
    @staticmethod
    def _path(r):
        if r["raw"].upper() == "INBOX":
            return ("Doručená pošta",)
        parts = r["name"].split("/")
        if parts[0].upper() == "INBOX":
            parts[0] = "Doručená pošta"
        return tuple(p for p in parts if p)

    def _counts(self):
        return {r["label"]: (r["ne"] or 0, r["n"]) for r in self.con.execute(
            "SELECT label, SUM(seen=0) ne, COUNT(*) n FROM messages GROUP BY label")}

    def refresh_labels(self):
        sel = self.current
        open_nodes = {i for i in self._all_nodes() if self.tree_l.item(i, "open")} if self.tree_l.get_children() else None
        self.tree_l.delete(*self.tree_l.get_children())
        counts = self._counts()
        rows = self.con.execute("SELECT * FROM labels WHERE sync=1").fetchall()
        root = "ACCOUNT"
        self.tree_l.insert("", "end", iid=root, text=self.cfg.get("email") or APP, image=self.img["account"], open=True,
                           values=("", sum(c[1] for c in counts.values()) or ""))
        def order(r):
            sp = r["special"]
            return (0 if r["raw"].upper().startswith("INBOX") else 1 if "\\sent" in sp else 2 if "\\drafts" in sp else 3,
                    [x.lower() for x in self._path(r)])
        nodes = {}
        for r in sorted(rows, key=order):
            path = self._path(r)
            parent = root
            for depth in range(1, len(path)):          # chybějící nadřazené složky
                sub = path[:depth]
                if sub not in nodes:
                    gid = "grp:" + "/".join(sub)
                    self.tree_l.insert(parent, "end", iid=gid, text=sub[-1], image=self.img["folder"], values=("", ""))
                    nodes[sub] = gid
                parent = nodes[sub]
            ne, n = counts.get(r["raw"], (0, 0))
            sig = ""
            icon = "inbox" if r["raw"].upper() == "INBOX" else "folder"
            self.tree_l.insert(parent, "end", iid=r["raw"], text=path[-1] + sig, image=self.img[icon],
                               values=(ne or "", n or ""), tags=("unread",) if ne else ())
            if path in nodes:                          # pomocná skupina -> přesunout její podsložky sem
                old = nodes[path]
                for ch in self.tree_l.get_children(old):
                    self.tree_l.move(ch, r["raw"], "end")
                self.tree_l.delete(old)
            nodes[path] = r["raw"]
        no = self.con.execute("SELECT COUNT(*) FROM outbox").fetchone()[0]
        self.tree_l.insert(root, "end", iid=OUTBOX, text="Odchozí pošta", image=self.img["outbox"],
                           values=(no or "", no or ""), tags=("unread",) if no else ())
        self._apply_order()
        self._mark_parents()
        for i in self._all_nodes():
            if open_nodes is None:
                if i == "INBOX" or i == root:
                    self.tree_l.item(i, open=True)
            elif i in open_nodes:
                self.tree_l.item(i, open=True)
        if not self.tree_l.exists(sel):
            sel = "INBOX" if self.tree_l.exists("INBOX") else OUTBOX
        self.current = sel
        self.tree_l.selection_set(sel); self.tree_l.see(sel)
        self.refresh_list()

    # ---------------------------------------------------- vlastní pořadí složek
    def _apply_order(self):
        pos = {r["iid"]: r["pos"] for r in self.con.execute("SELECT iid, pos FROM folder_order")}
        if not pos:
            return
        for parent in [""] + list(self._all_nodes()):
            kids = list(self.tree_l.get_children(parent))
            if len(kids) < 2:
                continue
            order = sorted(range(len(kids)), key=lambda k: (pos.get(kids[k], 100000 + k)))
            for new_i, k in enumerate(order):
                self.tree_l.move(kids[k], parent, new_i)

    def _save_order(self, parent):
        kids = self.tree_l.get_children(parent)
        try:
            self.con.executemany("INSERT OR REPLACE INTO folder_order(iid,pos) VALUES(?,?)",
                                 [(iid, i) for i, iid in enumerate(kids)])
            self.con.commit()
        except sqlite3.OperationalError:
            self.con.rollback()

    def move_folder(self, delta):
        s = self.tree_l.selection()
        if not s or s[0] == "ACCOUNT":
            return "break"
        iid = s[0]
        parent = self.tree_l.parent(iid)
        kids = list(self.tree_l.get_children(parent))
        i = kids.index(iid); j = max(0, min(len(kids) - 1, i + delta))
        if i != j:
            self.tree_l.move(iid, parent, j)
            self._save_order(parent)
            self.tree_l.see(iid)
        return "break"

    def _drag_start(self, e):
        self._drag = self.tree_l.identify_row(e.y)
        self._drag_y = e.y

    def _drag_end(self, e):
        src, self._drag = getattr(self, "_drag", None), None
        if abs(e.y - getattr(self, "_drag_y", e.y)) < 12:    # obyčejné kliknutí, ne přetažení
            return
        dst = self.tree_l.identify_row(e.y)
        if not src or not dst or src == dst or src == "ACCOUNT":
            return
        parent = self.tree_l.parent(src)
        if self.tree_l.parent(dst) != parent:        # přesouvat jen v rámci stejné úrovně
            self.status.set("Složku lze přesunout jen mezi složky na stejné úrovni.")
            return
        self.tree_l.move(src, parent, self.tree_l.index(dst))
        self._save_order(parent)
        self.tree_l.selection_set(src)

    def reset_order(self):
        if messagebox.askyesno(APP, "Vrátit původní (abecední) pořadí složek?"):
            self.con.execute("DELETE FROM folder_order"); self.con.commit()
            self.refresh_labels()

    def _all_nodes(self, parent=""):
        for i in self.tree_l.get_children(parent):
            yield i
            yield from self._all_nodes(i)

    def _folder_menu(self, e):
        iid = self.tree_l.identify_row(e.y)
        if iid and iid != "ACCOUNT":
            self.tree_l.selection_set(iid); self.current = iid
            real = bool(self._label(iid))
            for i in range(self.folder_menu.index("end") + 1):
                if self.folder_menu.type(i) == "command":
                    lbl = self.folder_menu.entrycget(i, "label")
                    ok = real or lbl.startswith(("▲", "▼", "Vrátit"))
                    self.folder_menu.entryconfigure(i, state="normal" if ok else "disabled")
            self.folder_menu.tk_popup(e.x_root, e.y_root)

    def _label_selected(self, _e=None):
        s = self.tree_l.selection()
        if s and s[0] != self.current:
            self.current = s[0]
            self.refresh_list()
            if self._is_drafts(self.current):
                self.after(100, self.sync_drafts)
            elif self._label(self.current):
                self.after(100, lambda folder=self.current: self.sync_folder(folder))

    def sync_folder(self, folder, force=False):
        """Kliknutí na složku = stáhnout ji hned (nové zprávy a stav přečtení)."""
        lab = self._label(folder)
        if not lab or "\\all" in (lab["special"] or ""):
            return
        if not lab["sync"]:
            try:
                self.con.execute("UPDATE labels SET sync=1 WHERE raw=?", (folder,)); self.con.commit()
            except sqlite3.OperationalError:
                self.con.rollback()
            force = True
        synced_at = self._folder_synced_at.get(folder, 0)
        if not force and time.time() - synced_at < 60:
            return
        self._folder_synced_at[folder] = time.time()
        if self.busy:
            self._pending_folders.add(folder)
            self.status.set(f"Složka {lab['name']} se stáhne hned po dokončení probíhající synchronizace…")
            return
        self.status.set(f"Stahuji složku {lab['name']}…")
        self.start_sync(only=[folder], force=True)

    def _mail_changed(self, folders):
        """folders = složky, kam nová zpráva spadla (podle štítků Gmailu); None = projít všechny."""
        if folders is not None:
            known = set(r["raw"] for r in self.con.execute("SELECT raw FROM labels WHERE sync=1"))
            off = set(r["raw"] for r in self.con.execute("SELECT raw FROM labels WHERE sync=0"))
            if any(f not in known and f not in off for f in folders):
                folders = None                 # štítek, který program ještě nezná -> úplná synchronizace
            else:
                folders = [f for f in folders if f in known]
        if folders is None:
            self._want_full = True
        else:
            self._pending_folders.update(folders)
        if not self.busy:
            self._run_pending_folders()

    def _run_pending_folders(self):
        if self._want_full and not self.busy:
            self._want_full = False
            self._pending_folders.clear()
            force, self._force_next = self._force_next, False
            self.start_sync(force=force)
            return
        if self._pending_folders and not self.busy:
            folders = sorted(self._pending_folders); self._pending_folders.clear()
            self.status.set("Stahuji vybrané složky…")
            self.start_sync(only=folders)

    def _update_label_counts(self):
        self.after_idle(self.update_unread)
        counts = self._counts()
        for r in self.con.execute("SELECT raw FROM labels WHERE sync=1"):
            if self.tree_l.exists(r["raw"]):
                ne, n = counts.get(r["raw"], (0, 0))
                self.tree_l.item(r["raw"], values=(ne or "", n or ""), tags=("unread",) if ne else ())
        self._mark_parents()

    def _mark_parents(self):
        """Nadřazená složka se obarví modře, když je nepřečtená zpráva v některé její podsložce."""
        own_counts = {row["label"]: row["n"] for row in self.con.execute(
            "SELECT label, COUNT(*) AS n FROM messages WHERE seen=0 GROUP BY label")}

        def walk(node):
            unread_total = 0
            for ch in self.tree_l.get_children(node):
                if ch == OUTBOX:
                    continue
                own = own_counts.get(ch, 0)
                below = walk(ch)
                tags = [t for t in self.tree_l.item(ch, "tags") if t != "subunread"]
                values = list(self.tree_l.item(ch, "values") or ("", ""))
                while len(values) < 2:
                    values.append("")
                text = self.tree_l.item(ch, "text")
                text = text[2:] if text.startswith("● ") else text
                if below:
                    tags.append("subunread")
                    values[0] = f"{own} +{below}" if own else f"+{below}"     # např. +1 = 1 nová v podsložce
                    text = "● " + text
                elif not own:
                    values[0] = ""
                self.tree_l.item(ch, tags=tuple(tags), values=values, text=text)
                unread_total += own + below
            return unread_total
        try:
            walk("ACCOUNT")
            self._apply_folder_colors()
        except tk.TclError:
            pass

    def _apply_folder_colors(self):
        folder_colors = {row["raw"]: row["color"] for row in self.con.execute("SELECT raw, color FROM labels WHERE color<>''")}
        for node in self._all_nodes():
            tags = [tag for tag in self.tree_l.item(node, "tags") if not tag.startswith("c_")]
            folder_color = folder_colors.get(node)
            if folder_color and "subunread" not in tags:
                color_tag = "c_" + folder_color.lstrip("#")
                self.tree_l.tag_configure(color_tag, foreground=folder_color)
                tags.append(color_tag)
            self.tree_l.item(node, tags=tuple(tags))

    def choose_folder_color(self):
        from tkinter import colorchooser
        lab = self._label(self.current)
        if not lab:
            return
        picked = colorchooser.askcolor(color=lab["color"] or "#2e7d32", title=f"Barva složky {lab['name']}", parent=self)
        if picked and picked[1]:
            self.set_folder_color(picked[1])

    def set_folder_color(self, folder_color):
        if not self._label(self.current):
            return
        try:
            self.con.execute("UPDATE labels SET color=? WHERE raw=?", (folder_color, self.current)); self.con.commit()
        except sqlite3.OperationalError:
            self.con.rollback()
            messagebox.showinfo(APP, "Právě probíhá synchronizace. Zkuste to za chvíli."); return
        self._mark_parents()

    # ---------------------------------------------------- seznam zpráv
    def _fit_columns(self, e=None):
        """Sloupce se vždy vejdou do okna; schované sloupce se nepočítají."""
        width = e.width if e is not None else self.tree_m.winfo_width()
        hidden = set(self.cfg.get("hidden_cols_m", []))
        fixed = 34 + (0 if "att" in hidden else 26) + (0 if "flag" in hidden else 26) + (0 if "prijata" in hidden else 125) + 4
        free = max(300, width - fixed)
        shares = {"od": 0.28, "komu": 0.24}
        visible_shares = {name: share for name, share in shares.items() if name not in hidden}
        if "predmet" in hidden:
            total = sum(visible_shares.values()) or 1
            visible_shares = {name: share / total for name, share in visible_shares.items()}
        if "prijata" not in hidden:
            self.tree_m.column("prijata", width=125)
        used = 0
        for name, share in visible_shares.items():
            self.tree_m.column(name, width=int(free * share)); used += int(free * share)
        if "predmet" not in hidden:
            self.tree_m.column("predmet", width=free - used)

    MESSAGE_COLUMNS = (("att", "📎 Přílohy"), ("flag", "⚑ Praporek"), ("od", "Odesílatel"), ("komu", "Příjemce"),
                       ("predmet", "Předmět"), ("prijata", "Přijata"))
    FOLDER_COLUMNS = (("ne", "Ne (nepřečtené)"), ("celk", "Celkem"))

    def apply_columns(self):
        hidden_messages = set(self.cfg.get("hidden_cols_m", []))
        visible = [name for name, _label in self.MESSAGE_COLUMNS if name not in hidden_messages]
        self.tree_m.configure(displaycolumns=visible or ["predmet"])
        hidden_folders = set(self.cfg.get("hidden_cols_l", []))
        self.tree_l.configure(displaycolumns=[name for name, _label in self.FOLDER_COLUMNS if name not in hidden_folders] or ())
        self.after_idle(self._fit_columns)
        self.after_idle(self._fit_folder_columns)

    def _fit_folder_columns(self, e=None):
        width = e.width if e is not None else self.tree_l.winfo_width()
        hidden = set(self.cfg.get("hidden_cols_l", []))
        used = (0 if "ne" in hidden else 45) + (0 if "celk" in hidden else 60)
        self.tree_l.column("#0", width=max(120, width - used - 4))

    def toggle_column(self, tree_key, column):
        key = "hidden_cols_m" if tree_key == "m" else "hidden_cols_l"
        hidden = set(self.cfg.get(key, []))
        hidden.symmetric_difference_update({column})
        all_columns = self.MESSAGE_COLUMNS if tree_key == "m" else ()
        if tree_key == "m" and len(hidden) >= len(all_columns):
            messagebox.showinfo(APP, "Aspoň jeden sloupec musí zůstat vidět."); return
        self.cfg[key] = sorted(hidden); save_cfg(self.cfg)
        self.apply_columns()

    def _columns_menu(self, parent_menu=None):
        menu = tk.Menu(parent_menu or self, tearoff=0)
        self._column_vars = []                               # proměnné musí žít, jinak zmizí zaškrtnutí
        menu.add_command(label="Seznam zpráv:", state="disabled")
        hidden_messages = set(self.cfg.get("hidden_cols_m", []))
        for name, label in self.MESSAGE_COLUMNS:
            menu.add_checkbutton(label="   " + label, onvalue=True, offvalue=False,
                                 variable=self._keep_var(name not in hidden_messages),
                                 command=lambda column=name: self.toggle_column("m", column))
        menu.add_separator()
        menu.add_command(label="Složky:", state="disabled")
        hidden_folders = set(self.cfg.get("hidden_cols_l", []))
        for name, label in self.FOLDER_COLUMNS:
            menu.add_checkbutton(label="   " + label, onvalue=True, offvalue=False,
                                 variable=self._keep_var(name not in hidden_folders),
                                 command=lambda column=name: self.toggle_column("l", column))
        menu.add_separator()
        menu.add_command(label="Zobrazit všechny sloupce", command=self._show_all_columns)
        return menu

    def _keep_var(self, value):
        variable = tk.BooleanVar(self, value=value)
        self._column_vars.append(variable)
        return variable

    def _show_all_columns(self):
        self.cfg["hidden_cols_m"] = []; self.cfg["hidden_cols_l"] = []; save_cfg(self.cfg)
        self.apply_columns()

    def _heading_menu(self, event, tree):
        if tree.identify_region(event.x, event.y) != "heading":
            return None
        menu = self._columns_menu()
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()
        return "break"

    # ---------------------------------------------------- poloha okna
    def _on_screen(self, geo):
        m = re.match(r"(\d+)x(\d+)([+-])(-?\d+)([+-])(-?\d+)$", geo or "")
        if not m:
            return False
        x = int(m.group(4)) * (1 if m.group(3) == "+" else -1)     # levý monitor: "+-1900"
        y = int(m.group(6)) * (1 if m.group(5) == "+" else -1)
        try:
            import ctypes
            gm = ctypes.windll.user32.GetSystemMetrics
            vx, vy, vw, vh = gm(76), gm(77), gm(78), gm(79)    # celá plocha všech monitorů
        except Exception:
            vx, vy, vw, vh = 0, 0, self.winfo_screenwidth(), self.winfo_screenheight()
        return vx - 50 <= x <= vx + vw - 100 and vy - 50 <= y <= vy + vh - 100

    def _restore_window(self):
        geo = self.cfg.get("geometry")
        if geo and self._on_screen(geo):
            self.geometry(geo)
            if self.cfg.get("zoomed"):
                self.after(50, lambda: self.state("zoomed"))
        sashes = self.cfg.get("sashes")
        if sashes:
            def put():
                try:
                    self._pane_main.sashpos(0, sashes[0])
                    self._pane_right.sashpos(0, sashes[1])
                except Exception:
                    pass
            self.after(300, put)

    def save_window(self, quiet=False):
        try:
            zoomed = self.state() == "zoomed"
            if not zoomed:
                self.cfg["geometry"] = self.geometry()
            self.cfg["zoomed"] = zoomed
            self.cfg["sashes"] = [self._pane_main.sashpos(0), self._pane_right.sashpos(0)]
            save_cfg(self.cfg)
            if not quiet:
                self.status.set("Poloha a velikost okna uložena.")
        except Exception as e:
            log_error("Uložení polohy okna", e)

    def _lock_changed(self):
        self.cfg["lock_geometry"] = bool(self.lock_geo.get())
        if self.lock_geo.get():
            self.save_window()
        save_cfg(self.cfg)

    def reset_window(self):
        for k in ("geometry", "zoomed", "sashes", "lock_geometry"):
            self.cfg.pop(k, None)
        self.lock_geo.set(False); save_cfg(self.cfg)
        self.state("normal"); self.geometry("1150x720+60+40")

    def on_close(self):
        if not self.cfg.get("lock_geometry"):
            self.save_window(quiet=True)
        if self.cfg.get("close_to_taskbar"):
            self.iconify()                               # v73: okno zmizí, ikona na liště zůstane a ukazuje nepřečtené
            return
        if self.cfg.get("close_to_tray") and self.tray:
            self.withdraw()                              # program běží dál u hodin
            return
        self.quit_app()

    def quit_app(self):
        if not self.cfg.get("lock_geometry") and self.state() != "withdrawn":
            self.save_window(quiet=True)
        try:
            if self.tray: self.tray.stop()
        except Exception:
            pass
        self.destroy()

    # ---------------------------------------------------- upozornění na novou poštu
    def set_dnd(self, choice):
        self.cfg["dnd_until"] = 0 if choice is None else dnd_until_for(choice)
        save_cfg(self.cfg)
        self._update_dnd_label()

    def _update_dnd_label(self):
        until = self.cfg.get("dnd_until") or 0
        if until and not is_dnd_active(self.cfg):
            self.cfg["dnd_until"] = 0; save_cfg(self.cfg); until = 0
        if until == -1:
            text = "🔕 Nerušit"
        elif until:
            text = "🔕 Nerušit do " + datetime.datetime.fromtimestamp(until).strftime("%H:%M" if until - time.time() < 86400 else "%d.%m. %H:%M")
        else:
            text = ""
        try:
            self.dnd_lbl.configure(text=text)
            if text:
                self.dnd_lbl.pack(side="left", before=self.dnd_anchor)
            else:
                self.dnd_lbl.pack_forget()
        except (tk.TclError, AttributeError):
            pass

    def _dnd_tick(self):
        self._update_dnd_label()
        self.after(30000, self._dnd_tick)

    def open_link(self, url, parent=None):
        import webbrowser
        if url.lower().startswith(("http://", "https://")):
            url = strip_tracking_params(url)
        host = url_host(url)
        if not url.lower().startswith(("http://", "https://")) or not self.cfg.get("confirm_links", True) \
                or is_trusted_host(host, self.cfg.get("trusted_hosts", [])):
            webbrowser.open(url)
            self.status.set("Otevírám v prohlížeči: " + url)
            return
        LinkConfirm(parent or self, self, url, host)

    def _auth_failed(self):
        """Neplatné heslo pro aplikace: upozornit jednou (dokud se heslo v Nastavení nezmění)."""
        if getattr(self, "_auth_warned_for", None) == self.cfg.get("password"):
            return
        self._auth_warned_for = self.cfg.get("password")
        if messagebox.askyesno(APP, (
                "Gmail odmítl heslo pro aplikace – program se nemůže připojit a nestahuje poštu.\n\n"
                "Google heslo pro aplikace zruší např. po změně hesla k účtu.\n\n"
                "Postup:\n1. Na stránce myaccount.google.com/apppasswords vytvořte nové heslo „Gmail Offline“.\n"
                "2. Vložte ho do Účet → Nastavení účtu → Heslo pro aplikace a klikněte na Uložit.\n\n"
                "Otevřít teď stránku s hesly a Nastavení?")):
            self.open_settings()
            app_password_help(self)

    def _set_opt(self, key, val):
        self.cfg[key] = bool(val); save_cfg(self.cfg)

    def _set_close_mode(self, changed):
        """Sbalit na lištu a skrýt k hodinám se navzájem vylučují."""
        if changed == "close_to_taskbar" and self.opt_taskbar.get():
            self.opt_tray.set(False)
        elif changed == "close_to_tray" and self.opt_tray.get():
            self.opt_taskbar.set(False)
        self.cfg["close_to_taskbar"] = bool(self.opt_taskbar.get())
        self.cfg["close_to_tray"] = bool(self.opt_tray.get())
        save_cfg(self.cfg)
        if self.opt_taskbar.get():
            self.status.set("Křížek teď okno jen sbalí na lištu. Program úplně ukončíte přes Zpráva → Konec.")

    def _toggle_autostart(self):
        try:
            set_autostart(self.opt_autostart.get())
            self.status.set("Program se bude spouštět s Windows." if self.opt_autostart.get() else "Automatické spouštění vypnuto.")
        except Exception as e:
            log_error("Automatické spouštění", e)
            messagebox.showerror(APP, f"Nepodařilo se nastavit:\n{e}")

    def _hwnd(self):
        try:
            return int(self.wm_frame(), 16)
        except Exception:
            return self.winfo_id()

    def _init_notify(self):
        try:
            self.badge = TaskbarBadge(self._hwnd())
        except Exception as e:
            self.badge = None
        try:
            import pystray
            def on_open(icon=None, item=None): self.q.put(("tray", "open"))
            def on_sync(icon=None, item=None): self.q.put(("tray", "sync"))
            def on_quit(icon=None, item=None): self.q.put(("tray", "quit"))
            menu = pystray.Menu(pystray.MenuItem("Otevřít Gmail Offline", on_open, default=True),
                                pystray.MenuItem("Přijmout poštu", on_sync),
                                pystray.Menu.SEPARATOR, pystray.MenuItem("Ukončit", on_quit))
            self.tray = pystray.Icon("GmailOffline", tray_image(0), APP, menu)
            self.tray.run_detached()
        except Exception:
            self.tray = None
        self.update_unread()
        if "--minimized" in sys.argv and self.cfg.get("close_to_taskbar"):
            self.iconify()
        elif "--minimized" in sys.argv and self.tray:
            self.withdraw()

    def unread_count(self):
        skip = ("\\sent", "\\drafts", "\\trash", "\\junk", "\\all", "\\important", "\\flagged")
        raws = [r["raw"] for r in self.con.execute("SELECT raw, special FROM labels WHERE sync=1")
                if not any(f in (r["special"] or "") for f in skip)]
        if not raws:
            return 0
        q = ",".join("?" * len(raws))
        return self.con.execute(f"""SELECT COUNT(DISTINCT CASE WHEN msgid<>'' THEN msgid ELSE label||uid END)
                                   FROM messages WHERE seen=0 AND label IN ({q})""", raws).fetchone()[0]

    def update_unread(self):
        try:
            n = self.unread_count()
        except Exception:
            return
        if n == self._last_unread:
            return
        self._last_unread = n
        self.title(f"({n}) {APP} {VERZE}{TITLE_SUFFIX}" if n else f"{APP} {VERZE}{TITLE_SUFFIX}")
        try:
            if self.badge: self.badge.set(n)
        except Exception as e:
            log_error("Ikona na hlavním panelu", e); self.badge = None
        try:
            if self.tray:
                self.tray.icon = tray_image(n)
                self.tray.title = f"{APP} – {n} nepřečtených" if n else f"{APP} – žádná nová pošta"
        except Exception:
            pass

    def notify_new(self, items):
        self.update_unread()
        if not self.opt_notify.get():
            return
        if is_dnd_active(self.cfg):
            self.status.set(f"Nová pošta ({len(items)}) – bez upozornění, je zapnuté Nerušit.")
            return
        if not is_within_notify_times(self.cfg):
            self.status.set(f"Nová pošta ({len(items)}) – bez upozornění, mimo nastavené časy.")
            return
        if self.cfg.get("notify_sound"):
            try:
                import winsound
                winsound.PlaySound("SystemNotification", winsound.SND_ALIAS | winsound.SND_ASYNC)
            except Exception:
                pass
        flash_window(self._hwnd())
        if self.tray:
            first = items[0]
            who = re.sub(r"\s*<.*?>", "", first[0]).strip() or first[0]
            msg = f"{who}: {first[1]}"
            if len(items) > 1:
                msg += f"\n…a další ({len(items) - 1})"
            try:
                self.tray.notify(msg[:250], f"Nová pošta ({len(items)})")
            except Exception:
                pass

    # ---------------------------------------------------- připomínky (budík)
    def new_reminder(self):
        r = self.current_msg
        if r:
            who = re.sub(r"\s*<.*?>", "", r["sender"]).strip() or r["sender"]
            Reminder(self, text=f"{r['subject']}  ({who})", msg_id=r["id"])
        else:
            Reminder(self)

    def _on_focus(self, e=None):
        """Návrat do okna -> stáhnout poštu (nejvýš jednou za 30 s)."""
        if e is not None and e.widget is not self:
            return                                   # jiná okna programu (zpráva, nastavení) – ignorovat
        if self.busy or time.time() - getattr(self, "_last_full_sync", 0) < 30:
            return
        if self.cfg.get("email") and self.cfg.get("password"):
            self.after(300, self.start_sync)

    def _check_reminders(self):
        try:
            now = time.time()
            for r in self.con.execute("SELECT * FROM reminders WHERE done=0 AND due<=? ORDER BY due", (now,)).fetchall():
                if r["id"] not in self._alarms_open:
                    self._alarms_open[r["id"]] = AlarmWindow(self, r)
        except Exception as e:
            log_error("Připomínky", e)
        self.after(15000, self._check_reminders)

    def _tray_action(self, what):
        if what == "open":
            self.deiconify(); self.state("normal"); self.lift(); self.focus_force()
        elif what == "sync":
            self.start_sync()
        elif what == "quit":
            self.quit_app()

    def _sort_by(self, col):
        self.sort = (col, not self.sort[1] if self.sort[0] == col else col == "prijata")
        self.refresh_list()

    def refresh_list(self):
        keep = self.tree_m.selection()
        self.tree_m.delete(*self.tree_m.get_children())
        q = f"%{self.search.get().strip()}%"
        tab = self.tabs.index("current") if hasattr(self, "tabs") else 0
        if self.current == OUTBOX:
            for r in self.con.execute("SELECT * FROM outbox WHERE subject LIKE ? OR to_addr LIKE ? ORDER BY id DESC", (q, q)):
                atts = json.loads(r["attachments"] or "[]")
                self.tree_m.insert("", "end", iid=f"o{r['id']}", image=self.img["outbox"],
                                   values=("📎" if atts else "", "", self.cfg.get("email", ""), r["to_addr"],
                                           r["subject"] + (f"   ⚠ {r['error']}" if r["error"] else ""), r["created"]),
                                   tags=("error",) if r["error"] else ())
        elif self._label(self.current):
            extra = ["", " AND seen=0", " AND flagged=1", " AND attachments<>'[]'"][tab]
            order = {"od": "sender", "komu": "recipients", "predmet": "subject", "prijata": "ts"}[self.sort[0]]
            sql = f"""SELECT id, msgid, sender, recipients, subject, date, ts, seen, flagged, attachments FROM messages
                      WHERE label=? AND (subject LIKE ? OR sender LIKE ? OR recipients LIKE ? OR body LIKE ?){extra}
                      ORDER BY {order} COLLATE NOCASE {'DESC' if self.sort[1] else 'ASC'} LIMIT 3000"""
            invoice_ids = {row["msgid"] for row in self.con.execute("SELECT msgid FROM invoices WHERE files<>'[]'")}
            for row_index, r in enumerate(self.con.execute(sql, (self.current, q, q, q, q))):
                tags = (() if r["seen"] else ("unread",)) + (("flagged",) if r["flagged"] else ()) + \
                    (("odd",) if row_index % 2 else ())
                self.tree_m.insert("", "end", iid=f"m{r['id']}", image=self.img["read" if r["seen"] else "unread"],
                                   values=("🧾" if r["msgid"] and r["msgid"] in invoice_ids else
                                           "📎" if r["attachments"] not in ("[]", "", None) else "",
                                           "⚑" if r["flagged"] else "", display_sender(r["sender"]), r["recipients"], r["subject"],
                                           friendly_date(r["ts"], r["date"])),
                                   tags=tags)
        if keep and self.tree_m.exists(keep[0]):
            self.tree_m.selection_set(keep[0])
        else:
            self.current_msg = None
            self._show("", "", [])
        self.update_counts()

    @staticmethod
    def _n(x):
        return f"{x:,}".replace(",", " ")

    def update_counts(self):
        """Lišta dole: kolik zpráv je v počítači a kolik v Gmailu."""
        try:
            parts = []
            lab = self._label(self.current)
            if lab:
                here = self.con.execute("SELECT COUNT(*) FROM messages WHERE label=?", (lab["raw"],)).fetchone()[0]
                srv = lab["server_count"]
                name = "Doručená pošta" if lab["raw"].upper() == "INBOX" else lab["name"].split("/")[-1]
                parts.append(f"{name}: {self._n(here)} v počítači / " + (f"{self._n(srv)} v Gmailu" if srv >= 0 else "? v Gmailu"))
            elif self.current == OUTBOX:
                parts.append(f"Odchozí pošta: {self._n(self.con.execute('SELECT COUNT(*) FROM outbox').fetchone()[0])}")
            local_all = self.con.execute("SELECT COUNT(DISTINCT CASE WHEN msgid<>'' THEN msgid ELSE label||uid END) FROM messages").fetchone()[0]
            allm = self.con.execute("SELECT server_count FROM labels WHERE special LIKE ?", ("%\\all%",)).fetchone()
            srv_all = allm["server_count"] if allm and allm["server_count"] >= 0 else None
            parts.append(f"Celý účet: {self._n(local_all)} v počítači" + (f" / {self._n(srv_all)} v Gmailu" if srv_all is not None else ""))
            self.counts.set("   │   ".join(parts))
        except Exception:
            pass

    def fetch_all(self):
        lab = self._label(self.current)
        if not lab:
            return
        here = self.con.execute("SELECT COUNT(*) FROM messages WHERE label=?", (lab["raw"],)).fetchone()[0]
        srv = lab["server_count"]
        info = f"\n\nV počítači: {here}, v Gmailu: {srv if srv >= 0 else '?'}" if True else ""
        if messagebox.askyesno(APP, f"Stáhnout do počítače všechny zprávy složky „{lab['name']}“?{info}\n\n"
                                    "U velkých složek to může chvíli trvat. Nové zprávy se pak budou stahovat jako dosud."):
            self.con.execute("UPDATE labels SET fetch_all=1, sync=1 WHERE raw=?", (lab["raw"],)); self.con.commit()
            self.sync_folder(lab["raw"], force=True)

    def delete_selected(self, _e=None):
        sel = self.tree_m.selection()
        if not sel:
            return
        if sel[0].startswith("o"):
            self._delete_outbox(); return
        lab = self._label(self.current)
        if not lab:
            return
        in_trash = "\\trash" in lab["special"]
        if in_trash and not messagebox.askyesno(APP, f"Trvale smazat vybrané zprávy ({len(sel)})?\nTo už nepůjde vrátit."):
            return
        ids = [int(i[1:]) for i in sel if i.startswith("m")]
        rows = [self.con.execute("SELECT id, label, uid, msgid FROM messages WHERE id=?", (i,)).fetchone() for i in ids]
        rows = [r for r in rows if r]
        try:
            for r in rows:
                self.con.execute("INSERT INTO actions(kind,label,uid) VALUES(?,?,?)",
                                 ("purge" if in_trash else "trash", r["label"], r["uid"]))
                if r["msgid"] and not in_trash:     # Gmail přesune do koše zprávu ze všech štítků
                    self.con.execute("DELETE FROM messages WHERE msgid=?", (r["msgid"],))
                self.con.execute("DELETE FROM messages WHERE id=?", (r["id"],))
            self.con.commit()
        except sqlite3.OperationalError:
            self.con.rollback()
            messagebox.showinfo(APP, "Právě probíhá synchronizace. Zkuste smazat za chvíli."); return
        nxt = self.tree_m.next(sel[-1]) or self.tree_m.prev(sel[0])
        for i in sel:
            if self.tree_m.exists(i):
                self.tree_m.delete(i)
        if nxt and self.tree_m.exists(nxt):
            self.tree_m.selection_set(nxt); self.tree_m.focus(nxt); self.tree_m.see(nxt)
        else:
            self.current_msg = None; self._show("", "", [])
        self._update_label_counts(); self.update_counts()
        self.status.set(("Trvale smazáno: " if in_trash else "Přesunuto do koše: ") + str(len(rows)))
        self.start_sync(only_send=True)

    def _list_click(self, e):
        if self.tree_m.identify_region(e.x, e.y) == "cell" and self.tree_m.identify_column(e.x) == "#2":
            iid = self.tree_m.identify_row(e.y)
            if iid.startswith("m"):
                self.tree_m.selection_set(iid)
                self.after(10, self.toggle_flag)

    # ---------------------------------------------------- přetahování zpráv do složek
    def _mdrag_press(self, e):
        iid = self.tree_m.identify_row(e.y)
        self._mdrag = None
        if not iid or not iid.startswith("m") or self.tree_m.identify_region(e.x, e.y) != "cell":
            return
        if self.tree_m.identify_column(e.x) == "#2":       # klik na praporek
            return
        sel = self.tree_m.selection()
        self._mdrag = {"x": e.x_root, "y": e.y_root, "iid": iid, "active": False, "target": None, "win": None,
                       "items": list(sel) if (iid in sel and len(sel) > 1 and not (e.state & 0x0005)) else None}
        if self._mdrag["items"]:
            return "break"                                  # nezrušit výběr více zpráv

    def _drop_target(self, e):
        w = self.winfo_containing(e.x_root, e.y_root)
        if w is not self.tree_l:
            return None
        iid = self.tree_l.identify_row(e.y_root - self.tree_l.winfo_rooty())
        if not iid or iid == self.current or not self._label(iid):
            return None
        return iid

    def _mdrag_motion(self, e):
        d = self._mdrag
        if not d:
            return
        if not d["active"]:
            if abs(e.x_root - d["x"]) + abs(e.y_root - d["y"]) < 10:
                return
            d["active"] = True
            if not d["items"]:
                if d["iid"] not in self.tree_m.selection():
                    self.tree_m.selection_set(d["iid"])
                d["items"] = [i for i in self.tree_m.selection() if i.startswith("m")]
            win = tk.Toplevel(self); win.overrideredirect(True); win.attributes("-topmost", True)
            d["lbl"] = tk.Label(win, bg="#fffbe6", relief="solid", bd=1, padx=6, pady=2, font=("Segoe UI", 9))
            d["lbl"].pack(); d["win"] = win
            self.config(cursor="hand2")
        target = self._drop_target(e)
        if target != d["target"]:
            if d["target"] and self.tree_l.exists(d["target"]):
                self.tree_l.item(d["target"], tags=tuple(t for t in self.tree_l.item(d["target"], "tags") if t != "drop"))
            if target:
                self.tree_l.item(target, tags=tuple(self.tree_l.item(target, "tags")) + ("drop",))
            d["target"] = target
        n = len(d["items"])
        copy = bool(e.state & 0x0004)
        txt = f"✉ {n} {'zpráva' if n == 1 else 'zprávy' if n < 5 else 'zpráv'}"
        if target:
            txt += f"  {'+ kopie do' if copy else '→'}  {self.tree_l.item(target, 'text').strip()}"
        d["lbl"].configure(text=txt)
        d["win"].geometry(f"+{e.x_root + 14}+{e.y_root + 10}")
        return "break"

    def _mdrag_release(self, e):
        d, self._mdrag = self._mdrag, None
        if not d:
            return
        if not d["active"]:
            if d["items"]:                                  # obyčejný klik do výběru -> vybrat jen tuto zprávu
                self.tree_m.selection_set(d["iid"])
            return
        if d["win"]:
            d["win"].destroy()
        self.config(cursor="")
        if d["target"] and self.tree_l.exists(d["target"]):
            self.tree_l.item(d["target"], tags=tuple(t for t in self.tree_l.item(d["target"], "tags") if t != "drop"))
        target = self._drop_target(e)
        if target:
            self.move_messages(d["items"], target, copy=bool(e.state & 0x0004))
        return "break"

    def select_all_messages(self):
        rows = self.tree_m.get_children()
        if not rows:
            return "break"
        self.tree_m.selection_set(rows)
        self.tree_m.focus(rows[0])
        lab = self._label(self.current)
        total = lab["server_count"] if lab is not None else None
        shown = len(rows)
        note = f" (zobrazeno {shown}; ve složce je víc – další se načtou po přesunu)" if total and total > shown else ""
        self.status.set(f"Vybráno zpráv: {shown}{note}. Přesun: pravé tlačítko → Přesunout do štítku…, nebo přetáhněte na složku.")
        return "break"

    def move_to_folder_dialog(self, copy=False):
        items = [iid for iid in self.tree_m.selection() if iid.startswith("m")]
        if not items:
            messagebox.showinfo(APP, "Nejdřív vyberte zprávy (Ctrl+A = všechny)."); return
        FolderPicker(self, items, copy)

    def move_messages(self, items, target, copy=False):
        src = self._label(self.current)
        tgt = self._label(target)
        if not src or not tgt or not items:
            return
        if "\\trash" in tgt["special"] and not copy:
            self.tree_m.selection_set(items); self.delete_selected(); return
        if "\\all" in src["special"]:
            copy = True                                     # ze „Všech zpráv“ nelze odebrat, jen přidat štítek
        ids = [int(i[1:]) for i in items if i.startswith("m")]
        rows = [r for r in (self.con.execute("SELECT * FROM messages WHERE id=?", (i,)).fetchone() for i in ids) if r]
        try:
            for r in rows:
                self.con.execute("INSERT INTO actions(kind,label,uid,data) VALUES(?,?,?,?)",
                                 ("copy" if copy else "move", r["label"], r["uid"], target.encode("utf-8")))
                if tgt["sync"]:                             # hned vidět v cílové složce (dočasně, do synchronizace)
                    self.con.execute("""INSERT OR IGNORE INTO messages(label,uid,msgid,sender,recipients,cc,subject,date,ts,
                                        body,attachments,raw,seen,flagged,full,size) SELECT ?,?,msgid,sender,recipients,cc,subject,date,ts,
                                        body,attachments,raw,seen,flagged,full,size FROM messages WHERE id=?""", (target, -r["id"], r["id"]))
                if not copy:
                    self.con.execute("DELETE FROM messages WHERE id=?", (r["id"],))
            self.con.commit()
        except sqlite3.OperationalError:
            self.con.rollback()
            messagebox.showinfo(APP, "Právě probíhá synchronizace. Zkuste to za chvíli."); return
        if not copy:
            for i in items:
                if self.tree_m.exists(i):
                    self.tree_m.delete(i)
            self.current_msg = None; self._show("", "", [])
        self._update_label_counts(); self.update_counts()
        name = self.tree_l.item(target, "text").replace("● ", "", 1).strip()
        self.status.set(f"{'Zkopírováno' if copy else 'Přesunuto'} do „{name}“: {len(rows)}")
        self.start_sync()

    def _msg_menu(self, e):
        if self._heading_menu(e, self.tree_m):
            return "break"
        iid = self.tree_m.identify_row(e.y)
        if not iid:
            return
        if iid not in self.tree_m.selection():        # klik mimo výběr -> vybrat jen tuto zprávu
            self.tree_m.selection_set(iid); self.tree_m.focus(iid)
            self._msg_selected()
        one = len(self.tree_m.selection()) == 1 and iid.startswith("m")
        n = len(self.tree_m.selection())
        for i in range(self.msg_menu.index("end") + 1):
            if self.msg_menu.type(i) == "command":
                lbl = self.msg_menu.entrycget(i, "label")
                if lbl.startswith("Smazat"):
                    self.msg_menu.entryconfigure(i, label="Smazat" + (f" ({n})" if n > 1 else ""), state="normal")
                elif "koncept" in lbl:
                    self.msg_menu.entryconfigure(i, state="normal" if one and self._is_drafts(self.current) else "disabled")
                else:
                    self.msg_menu.entryconfigure(i, state="normal" if one else "disabled")
        try:
            self.msg_menu.tk_popup(e.x_root, e.y_root)
        finally:
            self.msg_menu.grab_release()

    def toggle_flag(self):
        s = self.tree_m.selection()
        if not s or not s[0].startswith("m"):
            return
        r = self.con.execute("SELECT id, label, uid, flagged FROM messages WHERE id=?", (int(s[0][1:]),)).fetchone()
        new = 0 if r["flagged"] else 1
        self.con.execute("UPDATE messages SET flagged=? WHERE id=?", (new, r["id"]))
        self.con.execute("INSERT INTO actions(kind,label,uid,data) VALUES('flag',?,?,?)", (r["label"], r["uid"], b"+" if new else b"-"))
        self.con.commit()
        vals = list(self.tree_m.item(s[0], "values")); vals[1] = "⚑" if new else ""
        tags = tuple(t for t in self.tree_m.item(s[0], "tags") if t != "flagged") + (("flagged",) if new else ())
        self.tree_m.item(s[0], values=vals, tags=tags)

    def _callback_error(self, exc, val, tb):
        """Chyba v okně se zapíše do chyba.log a ukáže se (pythonw jinak nic nezobrazí)."""
        log_error("Chyba v okně", val)
        try:
            messagebox.showerror(APP, f"Nastala chyba: {exc.__name__}: {val}\n\nPodrobnosti jsou v souboru chyba.log.")
        except Exception:
            pass

    def _label(self, raw):
        return self.con.execute("SELECT * FROM labels WHERE raw=?", (raw,)).fetchone()

    def _show(self, header, body, atts):
        fields = {}
        other_lines = []
        for line in (header or "").splitlines():
            key, _sep, value = line.partition(": ")
            if key in ("Od", "Komu", "Kopie", "Předmět", "Datum") and _sep:
                fields[key] = value
            else:
                other_lines.append(line)
        if "Předmět" in fields or "Od" in fields:
            self.hdr_subject.set(fields.get("Předmět") or "(bez předmětu)")
            self.hdr_from.set(fields.get("Od", ""))
            self.hdr_date.configure(text=fields.get("Datum", ""))
            meta = [f"Komu: {fields['Komu']}"] if fields.get("Komu") else []
            if fields.get("Kopie"):
                meta.append(f"Kopie: {fields['Kopie']}")
            self.hdr.set("\n".join(meta + other_lines))
        else:
            self.hdr_subject.set(""); self.hdr_from.set(""); self.hdr_date.configure(text="")
            self.hdr.set(header)
        self._login_code = find_login_code(body) if body and fields else ""
        if self._login_code:
            self.code_btn.configure(text=f"📋 Kopírovat kód {self._login_code}")
            self.code_btn.pack(side="right", padx=4)
        else:
            self.code_btn.pack_forget()
        current_row = getattr(self, "current_msg", None)
        if fields and current_row is not None and "full" in current_row.keys() and current_row["full"] and \
                parse_invitation(bytes(current_row["raw"] or b"")):
            self.cal_btn.pack(side="right", padx=4)
        else:
            self.cal_btn.pack_forget()
        self.view.configure(state="normal"); self.view.delete("1.0", "end")
        self.view.insert("1.0", body)
        self._linkify()
        self.view.configure(state="disabled")
        for old_button in self.att_open.winfo_children():
            old_button.destroy()
        if atts:
            self.att_btn.pack(side="left", padx=(0, 8), before=self.att_lbl)
            self.att_open.pack(side="left", before=self.att_lbl)
            fill_open_buttons(self.att_open, atts, lambda index: self.open_attachment(index))
            self.att_lbl.configure(text=f"+ další {len(atts) - 3}" if len(atts) > 3 else "")
        else:
            self.att_lbl.configure(text=""); self.att_btn.pack_forget(); self.att_open.pack_forget()
        r = getattr(self, "current_msg", None)
        if r is not None and header and body and ("full" not in r.keys() or r["full"]):
            foreign = is_foreign(r["body"]) or bool(r["translation"] if "translation" in r.keys() else "")
            self.tr_btn.configure(text="Zobrazit originál" if self._showing_tr else "🌐 Přeložit do češtiny",
                                  style="Accent.TButton" if foreign else "TButton")
            self.tr_btn.pack(side="right", padx=4)
        else:
            self.tr_btn.pack_forget()
        if r is not None and header:
            self.win_btn.pack(side="right", padx=4)
            if r["raw"] and (("full" not in r.keys()) or r["full"]) and has_html(r["raw"]):
                self.web_btn.pack(side="right", padx=4)
            else:
                self.web_btn.pack_forget()
        else:
            self.win_btn.pack_forget(); self.web_btn.pack_forget()

    # ---------------------------------------------------- klikací odkazy
    def _linkify(self):
        self._links = {}
        text = self.view.get("1.0", "end-1c")
        for n, m in enumerate(URL_RE.finditer(text)):
            url = m.group(0).rstrip(".,;:!?")
            start = f"1.0+{m.start()}c"; end = f"1.0+{m.start() + len(url)}c"
            tag = f"url{n}"
            self.view.tag_add("link", start, end); self.view.tag_add(tag, start, end)
            self._links[tag] = url if not url.lower().startswith("www.") else "http://" + url

    def _url_at(self, e):
        for t in self.view.tag_names(f"@{e.x},{e.y}"):
            if t in self._links:
                return self._links[t]
        return None

    def _link_enter(self, e):
        self.view.config(cursor="hand2")
        url = self._url_at(e)
        if url:
            self._status_before = self.status.get()
            self.status.set("Odkaz: " + url)

    def _link_leave(self, e):
        self.view.config(cursor="")
        if getattr(self, "_status_before", None) is not None:
            self.status.set(self._status_before); self._status_before = None

    def _link_click(self, e):
        url = self._url_at(e)
        if url:
            self.open_link(url)
        return "break"

    def _link_menu(self, e):
        url = self._url_at(e)
        if not url:
            return
        m = tk.Menu(self, tearoff=0)
        m.add_command(label="Otevřít odkaz v prohlížeči", command=lambda: __import__("webbrowser").open(url))
        m.add_command(label="Kopírovat odkaz", command=lambda: (self.clipboard_clear(), self.clipboard_append(url),
                                                                  self.status.set("Odkaz zkopírován")))
        try:
            m.tk_popup(e.x_root, e.y_root)
        finally:
            m.grab_release()
        return "break"

    def _msg_selected(self, _e=None):
        s = self.tree_m.selection()
        if not s:
            return
        if len(s) > 1:
            self.current_msg = None
            self._show(f"Vybráno zpráv: {len(s)}   (Delete = smazat)", "", [])
            return
        iid = s[0]
        if iid.startswith("o"):
            r = self.con.execute("SELECT * FROM outbox WHERE id=?", (int(iid[1:]),)).fetchone()
            self.current_msg = None
            if r:
                h = f"Komu: {r['to_addr']}\nPředmět: {r['subject']}"
                if r["error"]:
                    h += f"\nChyba při odeslání: {r['error']}"
                h += "\n(Dvojklik = upravit, Delete = smazat)"
                self._show(h, r["body"], [os.path.basename(p).split("__", 1)[-1] for p in json.loads(r["attachments"] or "[]")])
            return
        r = self.con.execute("SELECT * FROM messages WHERE id=?", (int(iid[1:]),)).fetchone()
        self.current_msg = r
        if not r:
            return
        h = f"Od: {r['sender']}\nKomu: {r['recipients']}"
        if r["cc"]:
            h += f"\nKopie: {r['cc']}"
        h += f"\nPředmět: {r['subject']}\nDatum: {r['date']}"
        if "full" in r.keys() and not r["full"]:
            self._showing_tr = False
            self._show(h, "Stahuji zprávu…", [])
            self._load_full_async(r)
        else:
            if getattr(self, "_tr_for", None) != r["id"]:
                self._showing_tr = False; self._tr_for = r["id"]
            body = r["body"]
            if self._showing_tr and r["translation"]:
                body = "🌐 PŘEKLAD DO ČEŠTINY\n\n" + r["translation"]
            elif (not self._showing_tr and self.cfg.get("auto_translate") and self.cfg.get("mistral_key")
                  and is_foreign(r["body"])):
                if r["translation"]:
                    self._showing_tr = True
                    body = "🌐 PŘEKLAD DO ČEŠTINY\n\n" + r["translation"]
                else:
                    self.after(50, self.translate_current)
            self._show(h, body, json.loads(r["attachments"] or "[]"))
        if not r["seen"] and getattr(self, "_skip_autoseen", False):
            self._skip_autoseen = False
        elif not r["seen"]:
            self.con.execute("UPDATE messages SET seen=1 WHERE id=?", (r["id"],))
            self.con.execute("INSERT OR IGNORE INTO pending_seen(label,uid) VALUES(?,?)", (r["label"], r["uid"]))
            self.con.commit()
            self.tree_m.item(iid, image=self.img["read"],
                             tags=tuple(t for t in self.tree_m.item(iid, "tags") if t != "unread"))
            self._update_label_counts()

    # ---------------------------------------------------- celá zpráva až po kliknutí
    def _load_full_async(self, r):
        cfg, mid, label, uid = dict(self.cfg), r["id"], r["label"], r["uid"]
        def work():
            try:
                raw = FULL_FETCHER.fetch(cfg, label, uid)
                if raw:
                    c = db(); store_full(c, mid, raw); c.close()
                    self.q.put(("fullmsg", mid))
                else:
                    self.q.put(("fullmsg_err", (mid, "Zpráva už v Gmailu není (byla přesunuta nebo smazána).")))
            except Exception as e:
                self.q.put(("fullmsg_err", (mid, f"Zprávu se nepodařilo stáhnout – jste připojen k internetu?\n({e.__class__.__name__})")))
        threading.Thread(target=work, daemon=True).start()

    def _full_loaded(self, mid, err=None):
        cur = self.tree_m.selection()
        if len(cur) == 1 and cur[0] == f"m{mid}":
            if err:
                self.view.configure(state="normal"); self.view.delete("1.0", "end")
                self.view.insert("1.0", err); self.view.configure(state="disabled")
            else:
                self._msg_selected()
        r = self.con.execute("SELECT attachments FROM messages WHERE id=?", (mid,)).fetchone()
        if r and self.tree_m.exists(f"m{mid}"):
            vals = list(self.tree_m.item(f"m{mid}", "values"))
            vals[0] = "📎" if r["attachments"] not in ("[]", "", None) else ""
            self.tree_m.item(f"m{mid}", values=vals)

    def _ensure_full(self, r):
        """Pro odpověď, přeposlání, přílohy: zprávu dotáhnout hned (krátce počká)."""
        if not r or ("full" in r.keys() and r["full"]):
            return r
        self.config(cursor="watch"); self.update()
        try:
            raw = FULL_FETCHER.fetch(self.cfg, r["label"], r["uid"])
            if not raw:
                messagebox.showwarning(APP, "Zpráva už v Gmailu není."); return None
            store_full(self.con, r["id"], raw)
            r = self.con.execute("SELECT * FROM messages WHERE id=?", (r["id"],)).fetchone()
            self.current_msg = r
            return r
        except Exception as e:
            messagebox.showwarning(APP, f"Zprávu se nepodařilo stáhnout (bez připojení?):\n{e}"); return None
        finally:
            self.config(cursor="")

    def save_as_invoice(self, r=None):
        r = self._ensure_full(r or self.current_msg)
        if not r:
            messagebox.showinfo(APP, "Nejdřív vyberte zprávu s fakturou."); return
        attachments = [name for name, _part in iter_attachments(email.message_from_bytes(r["raw"]))]
        files = [name for name in attachments if name.lower().endswith(INVOICE_EXT)]
        if not files:
            messagebox.showinfo(APP, "Zpráva nemá přílohu PDF, ISDOC, XML ani ZIP."); return
        try:
            moment = datetime.datetime.fromtimestamp(float(r["ts"] or time.time()))
        except (TypeError, ValueError, OSError):
            moment = datetime.datetime.now()
        folder = os.path.join(invoice_root(self.cfg), moment.strftime("%Y-%m"))
        try:
            os.makedirs(folder, exist_ok=True)
            saved = []
            for name, part in iter_attachments(email.message_from_bytes(r["raw"])):
                if name.lower().endswith(INVOICE_EXT):
                    path = unique_path(folder, invoice_file_name(moment, r["sender"], name))
                    with open(path, "wb") as handle:
                        handle.write(part.get_payload(decode=True) or b"")
                    saved.append(os.path.basename(path))
            self.con.execute("INSERT OR REPLACE INTO invoices(msgid,label,uid,folder,files,saved) VALUES(?,?,?,?,?,?)",
                             (r["msgid"] or f"{r['label']}/{r['uid']}", r["label"], r["uid"], folder,
                              json.dumps(saved, ensure_ascii=False), datetime.datetime.now().isoformat(timespec="seconds")))
            self.con.commit()
        except (OSError, sqlite3.Error) as error:
            messagebox.showerror(APP, f"Fakturu se nepodařilo uložit:\n{error}"); return
        self.status.set(f"Faktura uložena ({len(saved)} souborů) → {folder}")
        self.refresh_list()

    def open_invoice_folder(self):
        folder = invoice_root(self.cfg)
        os.makedirs(folder, exist_ok=True)
        if hasattr(os, "startfile"):
            os.startfile(folder)

    def add_to_calendar(self, r=None):
        import webbrowser
        r = self._ensure_full(r or self.current_msg)
        invitation = parse_invitation(bytes(r["raw"] or b"")) if r else None
        if not invitation:
            messagebox.showinfo(APP, "Ve zprávě není pozvánka do kalendáře."); return
        webbrowser.open(google_calendar_url(invitation))
        self.status.set(f"Google Kalendář: zkontrolujte „{invitation['summary']}“ a klikněte na Uložit.")

    def open_attachment(self, index, r=None):
        """Otevře přílohu v programu, který k ní Windows přiřadí (PDF prohlížeč, Word…)."""
        r = self._ensure_full(r or self.current_msg)
        if not r:
            return
        attachments = list(iter_attachments(email.message_from_bytes(r["raw"])))
        if not 0 <= index < len(attachments):
            return
        attachment_name, part = attachments[index]
        folder = os.path.join(DATA_DIR, "nahled"); os.makedirs(folder, exist_ok=True)
        path = unique_path(folder, safe_filename(attachment_name))
        try:
            with open(path, "wb") as handle:
                handle.write(part.get_payload(decode=True) or b"")
            if hasattr(os, "startfile"):
                os.startfile(path)
            self.status.set(f"Otevírám přílohu: {attachment_name}")
        except OSError as error:
            messagebox.showerror(APP, f"Přílohu se nepodařilo otevřít:\n{error}")

    def save_attachments(self, r=None):
        r = self._ensure_full(r or self.current_msg)
        if not r:
            messagebox.showinfo(APP, "Nejdřív vyberte zprávu s přílohami."); return
        attachments = list(iter_attachments(email.message_from_bytes(r["raw"])))
        if not attachments:
            messagebox.showinfo(APP, "Tato zpráva nemá žádné přílohy."); return
        AttachmentSaver(self, r, attachments)

    # ---------------------------------------------------- odchozí pošta
    def _delete_outbox(self, _e=None):
        s = self.tree_m.selection()
        if s and s[0].startswith("o") and messagebox.askyesno(APP, "Smazat tuto neodeslanou zprávu?"):
            r = self.con.execute("SELECT attachments FROM outbox WHERE id=?", (int(s[0][1:]),)).fetchone()
            for p in json.loads((r and r["attachments"]) or "[]"):
                try: os.remove(p)
                except OSError: pass
            self.con.execute("DELETE FROM outbox WHERE id=?", (int(s[0][1:]),)); self.con.commit()
            self.refresh_labels()

    def _is_drafts(self, raw):
        lab = self._label(raw)
        return bool(lab and "\\drafts" in lab["special"])

    def edit_draft(self):
        r = self._ensure_full(self.current_msg)
        if not r or not self._is_drafts(r["label"]):
            messagebox.showinfo(APP, "Otevřete štítek Koncepty a vyberte koncept, který chcete upravit."); return
        msg = email.message_from_bytes(r["raw"])
        Compose(self, label="INBOX", to=hget(msg, "To"), cc=hget(msg, "Cc"), bcc=hget(msg, "Bcc"),
                subject=hget(msg, "Subject"), body=r["body"], in_reply_to=hget(msg, "In-Reply-To"),
                refs=hget(msg, "References"), attachments=extract_attachments(r["raw"]),
                add_sig=False, draft_ref=(r["label"], r["uid"]),
                from_id=next((i["id"] for i in identities(self.con)
                              if i["email"].lower() == parseaddr(hget(msg, "From"))[1].lower()), 0))

    def send_draft_now(self):
        """Odešle vybraný koncept beze změn (bez otevírání okna)."""
        r = self._ensure_full(self.current_msg)
        if not r or not self._is_drafts(r["label"]):
            messagebox.showinfo(APP, "Vyberte koncept ve složce Koncepty."); return
        msg = email.message_from_bytes(r["raw"])
        to = hget(msg, "To")
        if not to:
            messagebox.showwarning(APP, "Koncept nemá vyplněného příjemce. Otevřete ho a doplňte pole Komu."); return
        subj = hget(msg, "Subject") or "(bez předmětu)"
        if not messagebox.askyesno(APP, f"Odeslat koncept?\n\nKomu: {to}\nPředmět: {subj}"):
            return
        from_id = next((i["id"] for i in identities(self.con)
                        if i["email"].lower() == parseaddr(hget(msg, "From"))[1].lower()), 0)
        try:
            self.con.execute("""INSERT INTO outbox(label,to_addr,cc,bcc,subject,body,in_reply_to,refs,attachments,created,
                                draft_label,draft_uid,from_id) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                             ("INBOX", to, hget(msg, "Cc"), hget(msg, "Bcc"), subj, r["body"], hget(msg, "In-Reply-To"),
                              hget(msg, "References"), json.dumps(extract_attachments(r["raw"]), ensure_ascii=False),
                              f"{datetime.datetime.now():%d.%m.%Y %H:%M}", r["label"], r["uid"], from_id))
            self.con.execute("DELETE FROM messages WHERE id=?", (r["id"],))
            self.con.commit()
        except sqlite3.OperationalError:
            self.con.rollback()
            messagebox.showinfo(APP, "Právě probíhá synchronizace. Zkuste to za chvíli."); return
        self.refresh_labels()
        self.status.set(f"Odesílám koncept: {subj}")
        self.send_now()

    def translate_current(self, r=None):
        r = r or self.current_msg
        if not r:
            return
        r = self.con.execute("SELECT * FROM messages WHERE id=?", (r["id"],)).fetchone()
        if self._showing_tr and r["id"] == getattr(self, "_tr_for", None):
            self._showing_tr = False; self._msg_selected(); return
        if r["translation"]:
            self._showing_tr = True; self._tr_for = r["id"]; self.current_msg = r; self._msg_selected(); return
        key = self.cfg.get("mistral_key", "").strip()
        if not key:
            import webbrowser
            webbrowser.open(google_translate_url(r["body"]))
            self.status.set("Překlad otevřen v Google Překladači (pro překlad přímo v programu zadejte v Nastavení klíč Mistral).")
            return
        self.status.set("Překládám zprávu do češtiny…")
        mid = r["id"]; text = r["body"]
        def work():
            try:
                tr = translate_mistral(text, key)
                c = db(); c.execute("UPDATE messages SET translation=? WHERE id=?", (tr, mid)); c.commit(); c.close()
                self.q.put(("translated", mid))
            except Exception as e:
                self.q.put(("translated_err", f"Překlad se nepodařil: {e}"))
        threading.Thread(target=work, daemon=True).start()

    def _translated(self, mid):
        self.status.set("Přeloženo.")
        cur = self.tree_m.selection()
        if len(cur) == 1 and cur[0] == f"m{mid}":
            self._showing_tr = True; self._tr_for = mid
            self.current_msg = self.con.execute("SELECT * FROM messages WHERE id=?", (mid,)).fetchone()
            self._msg_selected()

    def open_in_browser(self, r=None):
        r = self._ensure_full(r or self.current_msg)
        if not r:
            return
        folder = os.path.join(DATA_DIR, "nahled"); os.makedirs(folder, exist_ok=True)
        for f in glob.glob(os.path.join(folder, "*.html")):        # staré náhledy uklidit
            try:
                if time.time() - os.path.getmtime(f) > 3600: os.remove(f)
            except OSError: pass
        header = f"Od: {r['sender']}\nKomu: {r['recipients']}\nPředmět: {r['subject']}\nDatum: {r['date']}"
        path = os.path.join(folder, f"zprava_{r['id']}.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html_for_browser(r["raw"], header, block_remote=self.cfg.get("block_images", True)))
        import webbrowser
        webbrowser.open("file:///" + path.replace("\\", "/"))

    def print_messages(self, rows=None):
        """Vytiskne vybrané zprávy – otevře je v prohlížeči a rovnou nabídne tisk (výběr tiskárny, PDF)."""
        if rows is None:
            ids = [int(i[1:]) for i in self.tree_m.selection() if i.startswith("m")]
            if not ids:
                messagebox.showinfo(APP, "Vyberte zprávu, kterou chcete vytisknout."); return
            rows = [self.con.execute("SELECT * FROM messages WHERE id=?", (i,)).fetchone() for i in ids]
        items = []
        for r in rows:
            r = self._ensure_full(r)
            if not r:
                continue
            tr = r["translation"] if (getattr(self, "_showing_tr", False) and getattr(self, "_tr_for", None) == r["id"]) else None
            try:
                atts = ", ".join(json.loads(r["attachments"] or "[]"))
            except Exception:
                atts = ""
            items.append((r["subject"], [("Od:", r["sender"]), ("Komu:", r["recipients"]), ("Kopie:", r["cc"]),
                                         ("Datum:", r["date"]), ("Přílohy:", atts)],
                          print_body(r["raw"] or b"", tr) if r["raw"] else "<pre>" + html.escape(r["body"] or "") + "</pre>"))
        if not items:
            return
        folder = os.path.join(DATA_DIR, "nahled"); os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f"tisk_{int(time.time())}.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html_for_print(items))
        import webbrowser
        webbrowser.open("file:///" + path.replace("\\", "/"))
        self.status.set(f"Tisk: {len(items)} zpráv otevřeno v prohlížeči – vyberte tiskárnu a klikněte na Tisk.")

    def open_message_window(self, r=None):
        r = self._ensure_full(r or self.current_msg)
        if r:
            MessageWindow(self, r)

    def _open_outbox(self, _e=None):
        s = self.tree_m.selection()
        if s and s[0].startswith("m") and self.current_msg and self._is_drafts(self.current_msg["label"]):
            self.edit_draft(); return
        if s and len(s) == 1 and s[0].startswith("m") and self.current_msg:
            self.open_message_window(); return
        if s and s[0].startswith("o"):
            r = self.con.execute("SELECT * FROM outbox WHERE id=?", (int(s[0][1:]),)).fetchone()
            if r:
                Compose(self, label=r["label"], to=r["to_addr"], cc=r["cc"], bcc=r["bcc"], subject=r["subject"],
                        body=r["body"], in_reply_to=r["in_reply_to"], refs=r["refs"],
                        attachments=json.loads(r["attachments"] or "[]"), outbox_id=r["id"], add_sig=False,
                        draft_ref=(r["draft_label"], r["draft_uid"]) if r["draft_label"] else None,
                        from_id=r["from_id"])

    # ---------------------------------------------------- psaní
    def _compose_label(self):
        return self.current if self.current != OUTBOX else "INBOX"

    def new_mail(self):
        Compose(self, label=self._compose_label())

    def reply(self, all_=False):
        r = self._ensure_full(self.current_msg)
        if not r:
            messagebox.showinfo(APP, "Nejdřív vyberte zprávu."); return
        msg = email.message_from_bytes(r["raw"])
        to = hget(msg, "Reply-To") or r["sender"]
        cc = ""
        if all_:
            mine = {r["email"].lower() for r in identities(self.con)} | {self.cfg.get("email", "").lower()}
            others = [display_addr(n, a) for n, a in addrs(*[hget(msg, "To"), hget(msg, "Cc")])
                      if a and a.lower() not in mine and a.lower() != parseaddr(to)[1].lower()]
            cc = ", ".join(others)
        subj = r["subject"] if re.match(r"(?i)^(re|odp)\s*:", r["subject"]) else "Re: " + r["subject"]
        quote = f"Dne {r['date']} {r['sender']} napsal(a):\n" + quote_lines(r["body"])
        refs = (hget(msg, "References") + " " + (r["msgid"] or "")).strip()
        Compose(self, label=r["label"], to=to, cc=cc, subject=subj, quote=quote, in_reply_to=r["msgid"], refs=refs,
                from_id=identity_for_message(self.con, msg))

    def forward(self):
        r = self._ensure_full(self.current_msg)
        if not r:
            messagebox.showinfo(APP, "Nejdřív vyberte zprávu."); return
        atts = extract_attachments(r["raw"])
        subj = r["subject"] if re.match(r"(?i)^(fwd?|pd)\s*:", r["subject"]) else "Fwd: " + r["subject"]
        quote = (f"---------- Přeposlaná zpráva ----------\nOd: {r['sender']}\nDatum: {r['date']}\n"
                 f"Předmět: {r['subject']}\nKomu: {r['recipients']}\n\n{r['body']}")
        Compose(self, label=r["label"], subject=subj, quote=quote, attachments=atts,
                from_id=identity_for_message(self.con, email.message_from_bytes(r["raw"])))

    # ---------------------------------------------------- synchronizace na pozadí
    def send_now(self):
        """Odeslat hned – vlastní vlákno, nečeká na probíhající stahování pošty."""
        if not self.cfg.get("email") or not self.cfg.get("password"):
            self.open_settings(); return
        self.status.set("Odesílám…")
        cfg = dict(self.cfg)

        def work():
            log = lambda t: self.q.put(("status", t))
            try:
                sent_count = send_outbox(cfg, log)
                text = f"Odesláno: {sent_count}" if sent_count else "Odchozí pošta je prázdná."
            except Exception as error:
                log_error("Odesílání", error)
                text = f"Odeslání se nezdařilo ({error}) – zpráva čeká v Odchozí poště, odejde při příští synchronizaci."
            self.q.put(("sent", text))
        threading.Thread(target=work, daemon=True).start()

    def _after_sent(self, tries=0):
        """Po odeslání: smazat odeslaný koncept na serveru apod. – až skončí probíhající synchronizace."""
        if not self.busy:
            self.start_sync(only_send=True)
        elif tries < 60:
            self.after(5000, lambda: self._after_sent(tries + 1))

    def open_other_account(self):
        """v69: další účet Gmail = další okno programu s vlastními daty."""
        win = tk.Toplevel(self); win.title("Další účet v novém okně"); win.transient(self); win.resizable(False, False)
        frm = ttk.Frame(win, padding=14); frm.pack(fill="both", expand=True)
        ttk.Label(frm, wraplength=420, justify="left", text=(
            "Každý další účet běží ve vlastním okně s vlastním nastavením a vlastní poštou. "
            "Na ploše mu vznikne zástupce „Gmail Offline – název“.")).grid(row=0, column=0, columnspan=2, sticky="w")
        existing = list_profiles()
        v_name = tk.StringVar()
        row = 1
        if existing:
            ttk.Label(frm, text="Už založené účty:").grid(row=row, column=0, sticky="nw", pady=(10, 0))
            box = ttk.Frame(frm); box.grid(row=row, column=1, sticky="w", pady=(10, 0))
            for name in existing:
                ttk.Button(box, text=f"Otevřít „{name}“",
                           command=lambda n=name: (open_profile(n, make_shortcut=False), win.destroy())).pack(anchor="w", pady=1)
            row += 1
        ttk.Label(frm, text="Nový účet – krátký název:").grid(row=row, column=0, sticky="w", pady=(12, 0))
        entry = ttk.Entry(frm, textvariable=v_name, width=24); entry.grid(row=row, column=1, sticky="w", pady=(12, 0))
        ttk.Label(frm, foreground="#666", text="např. alie nebo podpora (bez mezer)").grid(row=row + 1, column=1, sticky="w")
        ttk.Label(frm, text="Barva ikony:").grid(row=row + 2, column=0, sticky="w", pady=(10, 0))
        v_color = tk.StringVar(value="red")
        colors = ttk.Frame(frm); colors.grid(row=row + 2, column=1, sticky="w", pady=(10, 0))
        for key, label in PROFILE_COLORS.items():
            ttk.Radiobutton(colors, text=label, value=key, variable=v_color).pack(side="left", padx=(0, 8))
        ttk.Label(frm, foreground="#666", wraplength=420, justify="left", text=(
            "Barvu už založeného účtu změníte tak, že sem napíšete jeho název, vyberete barvu a potvrdíte. "
            "Okno toho účtu předtím zavřete.")).grid(row=row + 3, column=0, columnspan=2, sticky="w", pady=(6, 0))

        def create(_e=None):
            name = clean_profile(v_name.get())
            if not name:
                messagebox.showwarning(APP, "Napište krátký název účtu, například alie.", parent=win); return
            if name == PROFILE:
                messagebox.showinfo(APP, "Tento účet je právě otevřený v tomto okně.", parent=win); return
            open_profile(name, color=v_color.get())
            win.destroy()
            messagebox.showinfo(APP, f"Otevírá se nové okno „{APP} – {name}“.\n\n"
                                     "V něm vyplňte v Nastavení e-mail a heslo pro aplikace toho účtu.\n"
                                     f"Příště ho spustíte zástupcem „Gmail Offline – {name}“ na ploše.")
        btn = ttk.Frame(frm); btn.grid(row=row + 4, column=0, columnspan=2, sticky="e", pady=(14, 0))
        ttk.Button(btn, text="Vytvořit a otevřít", style="Accent.TButton", command=create).pack(side="right")
        ttk.Button(btn, text="Zavřít", command=win.destroy).pack(side="right", padx=6)
        win.bind("<Return>", create); win.bind("<Escape>", lambda e: win.destroy())
        win.update_idletasks()
        win.geometry(f"+{self.winfo_rootx() + 80}+{self.winfo_rooty() + 80}")
        entry.focus_set()

    def sync_now(self):
        """Ruční synchronizace: projde proti Gmailu všechny složky, žádnou nepřeskočí."""
        if self.busy:
            self._want_full = True; self._force_next = True
            self.status.set("Úplná synchronizace proběhne hned po dokončení právě běžící práce…")
            return
        self.start_sync(force=True)

    def start_sync(self, only_send=False, apply_all=False, only=None, force=False):
        if self.busy:
            return
        if not self.cfg.get("email") or not self.cfg.get("password"):
            if not only:
                self.open_settings()
            return
        self.busy = True
        self._last_only = list(only or [])
        if not only:
            self._last_full_sync = time.time()
            self.status.set("Připojuji se…")
        cfg = dict(self.cfg)
        drafts_only = bool(only) and all(self._is_drafts(folder) for folder in only)

        def work():
            log = lambda t: self.q.put(("status", t))
            msgs = []
            try:
                n = send_outbox(cfg, log, wait=False)
                if n:
                    msgs.append(f"odesláno {n}")
            except Exception as e:
                log_error("Odesílání", e)
                msgs.append(f"odesílání se nezdařilo ({e}) – zprávy čekají v Odchozí poště")
            if only_send:
                try:
                    run_actions(cfg, log)
                except Exception as e:
                    log_error("Úkoly", e)
            else:
                try:
                    sync_mail.new_unseen = []
                    n = sync_mail(cfg, log, apply_all, only, force)
                    if getattr(sync_mail, "new_unseen", None):
                        self.q.put(("newmail", list(sync_mail.new_unseen)))
                    if only and not drafts_only:
                        msgs.append(f"složka stažena (nových {n})")
                    else:
                        msgs.append(f"Koncepty aktualizovány (nových {n})" if only else f"nových zpráv {n}")
                    if getattr(sync_mail, "errors", None):
                        msgs.append("CHYBA ve složkách: " + ", ".join(sync_mail.errors[:5]) + " (podrobnosti v chyba.log)")
                    if getattr(sync_mail, "removed", 0):
                        msgs.append(f"odstraněno složek smazaných v Gmailu: {sync_mail.removed}")
                    if getattr(sync_mail, "invoices", None):
                        saved_files = sum(len(files) for _folder, files in sync_mail.invoices)
                        msgs.append(f"uloženo faktur: {len(sync_mail.invoices)} ({saved_files} souborů) → "
                                    f"{sync_mail.invoices[-1][0]}")
                    if getattr(sync_mail, "cleaned", 0):
                        msgs.append(f"automaticky smazáno starých zpráv: {sync_mail.cleaned} (jsou v Koši Gmailu)")
                except imaplib.IMAP4.error as e:
                    log_error("IMAP", e)
                    msgs.append(f"přihlášení/IMAP chyba: {e}")
                    if "AUTHENTICATIONFAILED" in str(e).upper() or "INVALID CREDENTIALS" in str(e).upper():
                        self.q.put(("auth_failed", str(e)))
                except (OSError, TimeoutError) as e:
                    msgs.append(f"bez připojení – pracujete offline ({e.__class__.__name__})")
                except Exception as e:
                    log_error("Synchronizace", e)
                    msgs.append(f"chyba synchronizace: {e.__class__.__name__}: {e} (podrobnosti v chyba.log)")
            self.q.put(("done_quick" if only else "done", "; ".join(msgs) or "hotovo"))

        threading.Thread(target=work, daemon=True).start()

    def _poll(self):
        try:
            while True:
                kind, val = self.q.get_nowait()
                if kind == "status":
                    self.status.set(val)
                elif kind == "done":
                    self.busy = False
                    self.status.set(f"{datetime.datetime.now():%H:%M} – {val}")
                    self.refresh_labels()
                    self.update_unread()
                    self.after(300, self._run_pending_folders)
                    self.after(1000, self._auto_backup)
                elif kind == "auth_failed":
                    self._auth_failed()
                elif kind == "mail_changed":           # v60: přišla nová zpráva -> hned stáhnout její složky
                    self._mail_changed(val)
                elif kind == "sent":
                    self.status.set(f"{datetime.datetime.now():%H:%M} – {val}")
                    self.refresh_labels()
                    if val.startswith("Odesláno"):
                        self.after(1500, self._after_sent)
                elif kind == "attach":
                    try:
                        self.open_attach(json.loads(val))
                    except (ValueError, TypeError):
                        pass
                elif kind == "mailto":
                    self.open_mailto(val)
                elif kind == "translated":
                    self._translated(val)
                elif kind == "translated_err":
                    self.status.set(val)
                elif kind == "fullmsg":
                    self._full_loaded(val)
                elif kind == "fullmsg_err":
                    self._full_loaded(val[0], val[1])
                elif kind == "newmail":
                    self.notify_new(val)
                elif kind == "tray":
                    self._tray_action(val)
                elif kind == "done_quick":             # rychlá kontrola Konceptů: nerušit práci v okně
                    self.busy = False
                    self.status.set(f"{datetime.datetime.now():%H:%M} – {val}")
                    self._update_label_counts()
                    if self._is_drafts(self.current) and not self.tree_m.selection():
                        self.refresh_list()
                    elif self.current in self._last_only and not self._is_drafts(self.current):
                        self.refresh_list()
                    else:
                        self.update_counts()
                    self.after(300, self._run_pending_folders)
        except queue.Empty:
            pass
        self.after(200, self._poll)

    # ---------------------------------------------------- mailto: z prohlížeče
    def _start_listener(self):
        def serve():
            try:
                srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                srv.bind(("127.0.0.1", MAILTO_PORT)); srv.listen(5)
            except OSError:
                return
            while True:
                try:
                    c, _a = srv.accept()
                    chunks = []
                    with c:
                        c.settimeout(3)
                        while True:
                            chunk = c.recv(65536)
                            if not chunk:
                                break
                            chunks.append(chunk)
                    data = b"".join(chunks).decode("utf-8", "replace")
                    if data.lower().startswith("mailto:"):
                        self.q.put(("mailto", data))
                    elif data.startswith("attach:"):
                        self.q.put(("attach", data[7:]))
                except OSError:
                    break
        threading.Thread(target=serve, daemon=True).start()
        self.after(1500, self._release_start_lock)

    def _release_start_lock(self):
        try:
            os.remove(START_LOCK)
        except OSError:
            pass

    def open_attach(self, paths):
        """Soubory z Průzkumníka: Windows je může poslat po jednom – krátce počkáme a spojíme do jedné zprávy."""
        self._attach_queue = getattr(self, "_attach_queue", []) + [path for path in paths if path]
        if getattr(self, "_attach_job", None):
            self.after_cancel(self._attach_job)
        self._attach_job = self.after(1200, self._flush_attach)

    def _flush_attach(self):
        self._attach_job = None
        paths, self._attach_queue = list(dict.fromkeys(self._attach_queue)), []
        if not paths:
            return
        prepared, skipped = prepare_attachments(paths)
        try:
            self.deiconify(); self.lift(); self.focus_force()
        except tk.TclError:
            pass
        if skipped:
            messagebox.showwarning(APP, "Tyto soubory se nepodařilo přiložit:\n" + "\n".join(skipped))
        if not prepared:
            return
        names = [os.path.basename(path).split("__", 1)[-1] for path in prepared]
        subject = names[0] if len(names) == 1 else f"Posílám soubory ({len(names)})"
        Compose(self, label=self._compose_label(), subject=subject, attachments=prepared, add_sig=True)

    def open_mailto(self, url):
        try:
            d = parse_mailto(url)
        except Exception:
            return
        try:
            self.deiconify(); self.lift(); self.focus_force()
        except tk.TclError:
            pass
        Compose(self, label="INBOX", to=d["to"], cc=d["cc"], bcc=d["bcc"], subject=d["subject"], quote="",
                body=d["body"], add_sig=True)

    # ---------------------------------------------------- záloha / obnova
    def _open_backup_dir(self):
        folder = self.cfg.get("backup_dir") or default_backup_dir()
        os.makedirs(folder, exist_ok=True)
        if hasattr(os, "startfile"):
            os.startfile(folder)

    def _auto_backup(self):
        try:
            p = auto_backup(self.cfg)
            if p:
                self.cfg["last_backup"] = datetime.date.today().isoformat(); save_cfg(self.cfg)
                self.status.set(self.status.get() + f"  •  záloha uložena")
        except Exception as e:
            log_error("Automatická záloha", e)

    def backup_now(self, with_mail):
        folder = self.cfg.get("backup_dir") or default_backup_dir()
        os.makedirs(folder, exist_ok=True)
        name = f"GmailOffline_{'vse' if with_mail else 'nastaveni'}_{datetime.datetime.now():%Y-%m-%d_%H%M}.zip"
        path = filedialog.asksaveasfilename(title="Kam uložit zálohu?", initialdir=folder, initialfile=name,
                                            defaultextension=".zip", filetypes=[("Záloha Gmail Offline", "*.zip")])
        if not path:
            return
        self.config(cursor="watch"); self.update()
        try:
            make_backup(path, with_mail)
            size = os.path.getsize(path) / 1048576
            messagebox.showinfo(APP, f"Záloha uložena ({size:.1f} MB):\n{path}\n\n"
                                     "Obsahuje i přihlašovací údaje (heslo pro aplikace) – nesdílejte ji s nikým.")
        except Exception as e:
            log_error("Záloha", e)
            messagebox.showerror(APP, f"Zálohu se nepodařilo uložit:\n{e}")
        finally:
            self.config(cursor="")

    def restore_now(self, path=None):
        if not path:
            folder = self.cfg.get("backup_dir") or default_backup_dir()
            path = filedialog.askopenfilename(title="Vyberte zálohu Gmail Offline", initialdir=folder if os.path.isdir(folder) else None,
                                              filetypes=[("Záloha Gmail Offline", "*.zip")])
        if not path:
            return False
        if not messagebox.askyesno(APP, "Obnovit ze zálohy?\n\nSoučasné nastavení se nahradí zálohou (původní soubory "
                                        "se pro jistotu uschovají). Program se poté sám znovu spustí."):
            return False
        try:
            if self._auto_job: self.after_cancel(self._auto_job)
            self.con.close()
            restore_backup(path)
        except Exception as e:
            log_error("Obnova zálohy", e)
            messagebox.showerror(APP, f"Obnova se nezdařila:\n{e}")
            self.con = db(timeout=5)
            return False
        subprocess.Popen([sys.executable] + sys.argv, cwd=os.path.dirname(os.path.abspath(sys.argv[0])) or None)
        self.destroy()
        return True

    def _first_start(self):
        """Na novém počítači nabídne obnovu ze zálohy dřív, než se začne cokoli nastavovat."""
        newest = sorted(glob.glob(os.path.join(default_backup_dir(), "GmailOffline_*.zip")))
        txt = "Vítejte v programu Gmail Offline.\n\nMáte zálohu z jiného počítače a chcete obnovit nastavení?"
        if newest:
            txt += f"\n\nNašel jsem zálohu: {os.path.basename(newest[-1])}"
        if messagebox.askyesno(APP, txt):
            if self.restore_now(newest[-1] if newest and messagebox.askyesno(
                    APP, f"Použít nejnovější zálohu {os.path.basename(newest[-1])}?") else None):
                return
        self.open_settings()

    def address_book(self):
        if getattr(self, "_book", None) is None or time.time() - getattr(self, "_book_ts", 0) > 600:
            try:
                self._book = build_address_book(self.con); self._book_ts = time.time()
            except Exception as e:
                log_error("Adresář", e); self._book = []
        return self._book

    def _drafts_raw(self):
        r = self.con.execute("SELECT raw FROM labels WHERE special LIKE ? AND sync=1", ("%\\drafts%",)).fetchone()
        return r["raw"] if r else None

    def sync_drafts(self):
        raw = self._drafts_raw()
        if raw:
            self.start_sync(only=[raw])

    def _schedule_drafts(self):
        if getattr(self, "_drafts_job", None):
            self.after_cancel(self._drafts_job); self._drafts_job = None
        try:
            m = float(self.cfg.get("drafts_interval", 1) or 0)
        except ValueError:
            m = 0
        if m > 0:
            def tick():
                self.sync_drafts(); self._schedule_drafts()
            self._drafts_job = self.after(int(m * 60000), tick)

    def _schedule_auto(self):
        if self._auto_job:
            self.after_cancel(self._auto_job); self._auto_job = None
        try:
            m = int(self.cfg.get("interval") or 0)
        except ValueError:
            m = 0
        if m > 0:
            def tick():
                self.start_sync(); self._schedule_auto()
            self._auto_job = self.after(m * 60000, tick)

    # ---------------------------------------------------- dialogy
    def open_settings(self):
        Settings(self)

    def open_labels(self, select=None):
        if not self.con.execute("SELECT COUNT(*) FROM labels").fetchone()[0]:
            messagebox.showinfo(APP, "Štítky se načtou po první synchronizaci. Nejdřív vyplňte Nastavení a klikněte na Synchronizovat.")
            return
        Labels(self, select if select and select not in (OUTBOX, "ACCOUNT") and self._label(select) else None)


class MassMail(tk.Toplevel):
    """v65: hromadná zpráva – adresy a oslovení z Excelu, jeden text, každý příjemce dostane vlastní e-mail."""
    NONE = "(žádný)"

    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title("Hromadná zpráva")
        self.rows, self.headers, self.has_header = [], [], False
        self.records, self.attachments = [], []
        self.id_map = {ident_label(r): r["id"] for r in identities(app.con)}
        self.v_email, self.v_salut = tk.StringVar(), tk.StringVar(value=self.NONE)
        self.v_from = tk.StringVar(value=next(iter(self.id_map), ""))
        self.v_subject = tk.StringVar()
        self.v_fallback = tk.StringVar(value="Dobrý den")
        self.v_info = tk.StringVar(value="Zatím nejsou načtené žádné adresy.")
        self.v_att = tk.StringVar(value="bez přílohy")

        bottom = ttk.Frame(self, padding=(10, 6, 10, 10)); bottom.pack(side="bottom", fill="x")
        self.btn_send = ttk.Button(bottom, text="Odeslat všem", style="Accent.TButton", command=self._send_all)
        self.btn_send.pack(side="right")
        ttk.Button(bottom, text="Zavřít", command=self.destroy).pack(side="right", padx=6)
        ttk.Button(bottom, text="Zkouška: poslat jen mně", command=self._send_test).pack(side="left")
        ttk.Button(bottom, text="Náhled pro vybraného", command=self._preview).pack(side="left", padx=6)

        top = ttk.Frame(self, padding=(10, 10, 10, 4)); top.pack(side="top", fill="x")
        ttk.Label(top, text="1. Příjemci", font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w", columnspan=4)
        ttk.Button(top, text="Načíst z Excelu / CSV…", command=self._load_file).grid(row=1, column=0, sticky="w", pady=4)
        ttk.Button(top, text="Vložit ze schránky", command=self._load_clipboard).grid(row=1, column=1, sticky="w", padx=6)
        ttk.Label(top, textvariable=self.v_info).grid(row=1, column=2, columnspan=2, sticky="w", padx=6)
        ttk.Label(top, text="Sloupec s e-mailem:").grid(row=2, column=0, sticky="w")
        self.om_email = ttk.OptionMenu(top, self.v_email, ""); self.om_email.grid(row=2, column=1, sticky="w", padx=6)
        ttk.Label(top, text="Sloupec s oslovením:").grid(row=2, column=2, sticky="e")
        self.om_salut = ttk.OptionMenu(top, self.v_salut, self.NONE); self.om_salut.grid(row=2, column=3, sticky="w", padx=6)

        lst = ttk.Frame(self, padding=(10, 0)); lst.pack(side="top", fill="x")
        self.tree = ttk.Treeview(lst, columns=("email", "osloveni"), show="headings", height=6, selectmode="browse")
        self.tree.heading("email", text="E-mail"); self.tree.heading("osloveni", text="Oslovení")
        self.tree.column("email", width=300); self.tree.column("osloveni", width=380)
        sb = ttk.Scrollbar(lst, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y"); self.tree.pack(side="left", fill="x", expand=True)

        edit = ttk.Frame(self, padding=(10, 4, 10, 0)); edit.pack(side="top", fill="x")
        ttk.Button(edit, text="Přidat příjemce…", command=self._add_person).pack(side="left")
        ttk.Button(edit, text="Upravit…", command=self._edit_person).pack(side="left", padx=6)
        ttk.Button(edit, text="Odebrat", command=self._remove_person).pack(side="left")
        ttk.Label(edit, text="Pár adres můžete napsat ručně. Dvojklik na řádek = upravit oslovení.",
                  foreground="#666").pack(side="left", padx=10)
        self.tree.bind("<Double-1>", lambda e: self._edit_person())
        self.tree.bind("<Delete>", lambda e: self._remove_person())

        form = ttk.Frame(self, padding=(10, 8, 10, 0)); form.pack(side="top", fill="x")
        ttk.Label(form, text="2. Zpráva", font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w", columnspan=4)
        ttk.Label(form, text="Od:").grid(row=1, column=0, sticky="w", pady=2)
        ttk.OptionMenu(form, self.v_from, self.v_from.get(), *self.id_map).grid(row=1, column=1, sticky="w", columnspan=3)
        ttk.Label(form, text="Předmět:").grid(row=2, column=0, sticky="w", pady=2)
        ttk.Entry(form, textvariable=self.v_subject).grid(row=2, column=1, columnspan=3, sticky="ew")
        ttk.Button(form, text="Vložit {osloveni}", command=lambda: self._insert("{osloveni}")).grid(row=3, column=1, sticky="w", pady=4)
        ttk.Label(form, text="Když oslovení chybí, napsat:").grid(row=3, column=2, sticky="e")
        ttk.Entry(form, textvariable=self.v_fallback, width=22).grid(row=3, column=3, sticky="w", padx=6)
        ttk.Button(form, text="Přidat přílohu…", command=self._add_att).grid(row=4, column=1, sticky="w")
        ttk.Button(form, text="Odebrat přílohy", command=self._clear_att).grid(row=4, column=2, sticky="w", padx=6)
        ttk.Label(form, textvariable=self.v_att).grid(row=4, column=3, sticky="w")
        form.columnconfigure(3, weight=1)

        body = ttk.Frame(self, padding=(10, 6, 10, 0)); body.pack(side="top", fill="both", expand=True)
        self.text = tk.Text(body, wrap="word", height=10, undo=True, font=("Segoe UI", 10))
        sb2 = ttk.Scrollbar(body, orient="vertical", command=self.text.yview)
        self.text.configure(yscrollcommand=sb2.set)
        sb2.pack(side="right", fill="y"); self.text.pack(side="left", fill="both", expand=True)
        signature = signature_for(app.con, "INBOX")
        self.text.insert("1.0", "{osloveni},\n\n\n" + (("\n" + signature) if signature else ""))
        self.text.mark_set("insert", "3.0")
        menu = tk.Menu(self, tearoff=0)
        menu.add_command(label="Vyjmout", command=lambda: self.text.event_generate("<<Cut>>"))
        menu.add_command(label="Kopírovat", command=lambda: self.text.event_generate("<<Copy>>"))
        menu.add_command(label="Vložit", command=self._paste)
        self.text.bind("<Button-3>", lambda e: menu.tk_popup(e.x_root, e.y_root))

        self.v_email.trace_add("write", lambda *a: self._rebuild())
        self.v_salut.trace_add("write", lambda *a: self._rebuild())
        self.update_idletasks()
        w = min(max(self.winfo_reqwidth(), 780), self.winfo_screenwidth() - 80)
        h = min(max(self.winfo_reqheight(), 640), self.winfo_screenheight() - 120)
        self.geometry(f"{w}x{h}")
        self.minsize(640, 480)

    # ---------------------------------------------------------------- příjemci
    def _load_file(self):
        path = filedialog.askopenfilename(parent=self, title="Soubor s adresami",
                                          filetypes=[("Excel a CSV", "*.xlsx *.xlsm *.csv *.txt"), ("Všechny soubory", "*.*")])
        if not path:
            return
        try:
            rows = read_table(path)
        except Exception as e:
            messagebox.showerror(APP, f"Soubor se nepodařilo načíst.\n\n{e}", parent=self); return
        self._set_rows(rows)

    def _load_clipboard(self):
        try:
            text = self.clipboard_get()
        except tk.TclError:
            text = ""
        if not text.strip():
            messagebox.showinfo(APP, "Schránka je prázdná. V Excelu označte buňky s adresami a oslovením "
                                     "a stiskněte Ctrl+C.", parent=self); return
        self._set_rows(parse_table_text(text))

    def _set_rows(self, rows):
        has_header, headers, e_idx, s_idx = detect_columns(rows)
        if e_idx < 0:
            messagebox.showwarning(APP, "V načtených datech jsem nenašel žádnou e-mailovou adresu.", parent=self); return
        if self.records and not messagebox.askyesno(
                APP, f"V seznamu už je {len(self.records)} příjemců. Nahradit je nově načtenými?", parent=self):
            return
        self.rows, self.has_header, self.headers = rows, has_header, headers
        self._set_columns(headers[e_idx], headers[s_idx] if s_idx >= 0 else self.NONE)

    def _set_columns(self, email_name, salut_name):
        for om, var, extra in ((self.om_email, self.v_email, []), (self.om_salut, self.v_salut, [self.NONE])):
            menu = om["menu"]; menu.delete(0, "end")
            for name in extra + self.headers:
                menu.add_command(label=name, command=lambda n=name, v=var: v.set(n))
        self._loading = True
        self.v_email.set(email_name)
        self.v_salut.set(salut_name)
        self._loading = False
        self._rebuild()

    # ---------------------------------------------------------------- ruční úpravy příjemců
    def _columns_for_edit(self):
        """Zajistí tabulku se sloupcem pro e-mail i oslovení; vrátí jejich pořadí."""
        if not self.rows:
            self.headers, self.has_header = ["E-mail", "Oslovení"], True
            self.rows = [list(self.headers)]
            self._set_columns("E-mail", "Oslovení")
        e_idx = self.headers.index(self.v_email.get())
        if self.v_salut.get() not in self.headers:
            name = "Oslovení" if "Oslovení" not in self.headers else "Oslovení 2"
            self.headers.append(name)
            if self.has_header:
                self.rows[0] = self.rows[0] + [""] * (len(self.headers) - 1 - len(self.rows[0])) + [name]
            self._set_columns(self.v_email.get(), name)
        return e_idx, self.headers.index(self.v_salut.get())

    def _ask_person(self, title, email="", salutation=""):
        win = tk.Toplevel(self); win.title(title); win.transient(self); win.resizable(False, False)
        v_e, v_s, result = tk.StringVar(value=email), tk.StringVar(value=salutation), []
        frm = ttk.Frame(win, padding=12); frm.pack(fill="both", expand=True)
        ttk.Label(frm, text="E-mail:").grid(row=0, column=0, sticky="w", pady=3)
        e1 = ttk.Entry(frm, textvariable=v_e, width=46); e1.grid(row=0, column=1, sticky="ew")
        ttk.Label(frm, text="Oslovení:").grid(row=1, column=0, sticky="w", pady=3)
        e2 = ttk.Entry(frm, textvariable=v_s, width=46); e2.grid(row=1, column=1, sticky="ew")
        ttk.Label(frm, text="např. Vážený pane Nováku", foreground="#666").grid(row=2, column=1, sticky="w")

        def ok(_e=None):
            m = MASS_EMAIL_RE.search(v_e.get())
            if not m:
                messagebox.showwarning(APP, "Napište platnou e-mailovou adresu.", parent=win); return
            result.append((m.group(0), v_s.get().strip())); win.destroy()
        btn = ttk.Frame(frm); btn.grid(row=3, column=0, columnspan=2, sticky="e", pady=(10, 0))
        ttk.Button(btn, text="Uložit", style="Accent.TButton", command=ok).pack(side="right")
        ttk.Button(btn, text="Zrušit", command=win.destroy).pack(side="right", padx=6)
        win.bind("<Return>", ok); win.bind("<Escape>", lambda e: win.destroy())
        win.update_idletasks()
        win.geometry(f"+{self.winfo_rootx() + 60}+{self.winfo_rooty() + 80}")
        (e2 if email else e1).focus_set()
        win.grab_set(); self.wait_window(win)
        return result[0] if result else None

    def _add_person(self):
        got = self._ask_person("Přidat příjemce")
        if not got:
            return
        if any(r["email"].lower() == got[0].lower() for r in self.records):
            messagebox.showinfo(APP, f"Adresa {got[0]} už v seznamu je.", parent=self); return
        e_idx, s_idx = self._columns_for_edit()
        row = [""] * len(self.headers)
        row[e_idx], row[s_idx] = got
        self.rows.append(row)
        self._rebuild()
        last = str(len(self.records) - 1)
        if self.tree.exists(last):
            self.tree.selection_set(last); self.tree.see(last)

    def _edit_person(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo(APP, "Nejdřív v seznamu klikněte na příjemce.", parent=self); return
        rec = self.records[int(sel[0])]
        got = self._ask_person("Upravit příjemce", rec["email"], rec["osloveni"])
        if not got:
            return
        e_idx, s_idx = self._columns_for_edit()
        row = self.rows[rec["row"]]
        row += [""] * (len(self.headers) - len(row))
        row[e_idx], row[s_idx] = got
        self._rebuild()
        if self.tree.exists(sel[0]):
            self.tree.selection_set(sel[0]); self.tree.see(sel[0])

    def _remove_person(self):
        sel = self.tree.selection()
        if not sel:
            return
        del self.rows[self.records[int(sel[0])]["row"]]
        self._rebuild()

    def _rebuild(self):
        if getattr(self, "_loading", False):
            return
        e_idx = self.headers.index(self.v_email.get()) if self.v_email.get() in self.headers else -1
        s_idx = self.headers.index(self.v_salut.get()) if self.v_salut.get() in self.headers else -1
        self.records, skipped = mass_records(self.rows, self.has_header, self.headers, e_idx, s_idx)
        self.tree.delete(*self.tree.get_children())
        for i, rec in enumerate(self.records):
            self.tree.insert("", "end", iid=str(i), values=(rec["email"], rec["osloveni"]))
        info = f"Příjemců: {len(self.records)}"
        if skipped:
            info += f"   (vynecháno řádků: {len(skipped)} – např. řádek {skipped[0][0]}: {skipped[0][1]})"
        self.v_info.set(info)
        self.btn_send.configure(text=f"Odeslat všem ({len(self.records)})")

    # ---------------------------------------------------------------- zpráva
    def _insert(self, what):
        self.text.insert("insert", what); self.text.focus_set()

    def _paste(self):
        try:
            self.text.insert("insert", self.clipboard_get())
        except tk.TclError:
            pass

    def _add_att(self):
        paths = filedialog.askopenfilenames(parent=self, title="Příloha pro všechny příjemce")
        if not paths:
            return
        prepared, skipped = prepare_attachments(list(paths))
        self.attachments += prepared
        self._show_att()

    def _clear_att(self):
        for p in self.attachments:
            try: os.remove(p)
            except OSError: pass
        self.attachments = []
        self._show_att()

    def _show_att(self):
        names = [os.path.basename(p).split("__", 1)[-1] for p in self.attachments]
        self.v_att.set(", ".join(names) if names else "bez přílohy")

    def _content(self):
        subject, body = self.v_subject.get().strip(), self.text.get("1.0", "end-1c").rstrip() + "\n"
        if not subject:
            messagebox.showwarning(APP, "Vyplňte předmět zprávy.", parent=self); return None
        if not body.strip():
            messagebox.showwarning(APP, "Napište text zprávy.", parent=self); return None
        return subject, body

    def _preview(self):
        if not self.records:
            messagebox.showinfo(APP, "Nejdřív načtěte příjemce.", parent=self); return
        sel = self.tree.selection()
        rec = self.records[int(sel[0])] if sel else self.records[0]
        fallback = self.v_fallback.get().strip()
        win = tk.Toplevel(self); win.title("Náhled – " + rec["email"]); win.geometry("640x480")
        t = tk.Text(win, wrap="word", font=("Segoe UI", 10)); t.pack(fill="both", expand=True)
        t.insert("1.0", f"Od: {self.v_from.get()}\nKomu: {rec['email']}\n"
                        f"Předmět: {merge_text(self.v_subject.get(), rec, fallback)}\n" + "—" * 40 + "\n"
                        + merge_text(self.text.get("1.0", "end-1c"), rec, fallback))
        t.configure(state="disabled")

    def _queue(self, records):
        content = self._content()
        if not content:
            return 0
        try:
            n = queue_mass_mail(self.app.con, records, content[0], content[1], self.id_map.get(self.v_from.get(), 0),
                                self.attachments, self.v_fallback.get().strip() or "Dobrý den")
        except sqlite3.OperationalError:
            self.app.con.rollback()
            messagebox.showinfo(APP, "Právě probíhá synchronizace. Zkuste to za chvíli.", parent=self); return 0
        self.app.refresh_labels()
        self.app.send_now()
        return n

    def _send_test(self):
        me = self.app.cfg.get("email")
        if not me:
            return
        sel = self.tree.selection()
        base = self.records[int(sel[0])] if sel else (self.records[0] if self.records else {"osloveni": "", "fields": {}})
        if self._queue([dict(base, email=me)]):
            messagebox.showinfo(APP, f"Zkušební zpráva odchází na {me}.\nPodívejte se, jak vypadá, a potom teprve "
                                     "odešlete všem.", parent=self)

    def _send_all(self):
        if not self.records:
            messagebox.showinfo(APP, "Nejdřív načtěte příjemce.", parent=self); return
        n = len(self.records)
        if n > MASS_LIMIT:
            messagebox.showwarning(APP, f"V jedné dávce lze odeslat nejvýše {MASS_LIMIT} zpráv (limit Gmailu "
                                        f"na den). Seznam má {n} příjemců – rozdělte ho.", parent=self); return
        if not self._content():
            return
        minutes = max(1, round(n * (MASS_PAUSE + 1) / 60))
        if not messagebox.askyesno(APP, f"Odeslat zprávu „{self.v_subject.get().strip()}“ {n} příjemcům?\n\n"
                                        f"Od: {self.v_from.get()}\nKaždý dostane vlastní e-mail, ostatní adresy "
                                        f"neuvidí.\nOdesílání potrvá asi {minutes} min a nejde vzít zpět.", parent=self):
            return
        sent = self._queue(self.records)
        if sent:
            self._clear_att()
            messagebox.showinfo(APP, f"{sent} zpráv je v Odchozí poště a postupně odchází.\n"
                                     "Program nechte spuštěný, dokud se Odchozí pošta nevyprázdní.", parent=self.app)
            self.destroy()


class Compose(tk.Toplevel):
    def __init__(self, app, label="INBOX", to="", cc="", bcc="", subject="", body="", quote="",
                 in_reply_to="", refs="", attachments=None, outbox_id=None, add_sig=True, draft_ref=None, from_id=0):
        super().__init__(app)
        self.app, self.in_reply_to, self.refs, self.outbox_id = app, in_reply_to, refs, outbox_id
        self.draft_ref = draft_ref
        self.attachments = list(attachments or [])
        self.title(("Koncept – " if draft_ref else "") + (subject or "Nová zpráva"))
        self.geometry("820x640")
        self.label = label or "INBOX"
        lab = app._label(self.label)
        # odesílatel: zadaný -> výchozí odesílatel složky -> výchozí odesílatel
        if not from_id and lab:
            from_id = lab["identity_id"]
        self.id_map = {ident_label(r): r["id"] for r in identities(app.con)}
        cur_from = ident_label(get_identity(app.con, from_id))
        # podpis: výchozí podpis odesílatele -> podpis složky -> bez podpisu
        self.sig_map = {}
        self._fill_sig_map()
        ident = get_identity(app.con, from_id)
        sid = (ident["sig_id"] if ident else 0) or (lab["sig_id"] if lab and lab["use_sig"] else 0)
        if not add_sig:
            sid = 0
        cur_sig = next((n for n, i in self.sig_map.items() if i == sid), "(bez podpisu)")

        ab = ttk.Frame(self, padding=(6, 6, 6, 0)); ab.pack(fill="x")
        style = ttk.Style(self)
        ttk.Button(ab, text="📤 Odeslat", style="Send.TButton", command=self._send).pack(side="left")
        ttk.Button(ab, text="Uložit jako koncept", command=self._save_draft).pack(side="left", padx=6)
        ttk.Button(ab, text="Odeslat později", command=lambda: self._send(False)).pack(side="left")
        ttk.Button(ab, text="⏰ Připomenout…", command=lambda: Reminder(
            app, text="Odeslat: " + (self.vars["subject"].get().strip() or "rozepsaná zpráva"))).pack(side="left", padx=6)
        ttk.Label(ab, text="   Ctrl+Enter = odeslat", foreground="#777").pack(side="left")
        ttk.Button(ab, text="Zahodit", command=self.destroy).pack(side="right")
        self.bind("<Control-Return>", lambda e: (self._send(), "break")[1])
        top = ttk.Frame(self, padding=6); top.pack(fill="x")
        top.columnconfigure(1, weight=1)
        ttk.Label(top, text="Od:").grid(row=0, column=0, sticky="w", pady=2)
        self.frm = tk.StringVar(value=cur_from)
        # nabídka místo rozbalovacího seznamu – ten se na druhém (levém) monitoru otvíral mimo okno
        self.from_button = ttk.Menubutton(top, textvariable=self.frm, direction="below")
        self.from_button.grid(row=0, column=1, sticky="ew", pady=2)
        self.from_menu = tk.Menu(self.from_button, tearoff=0)
        self.from_button.configure(menu=self.from_menu)
        self._fill_from_menu()
        ttk.Button(top, text="Odesílatelé…", command=lambda: Identities(app, on_close=self._reload_ids)).grid(row=0, column=2, padx=(6, 0))
        self.from_warning = ttk.Label(top, text="", foreground="#c2410c", font=app.bold)
        self.from_warning.grid(row=0, column=3, padx=(8, 0), sticky="w")
        self.after(50, self._update_from_warning)
        self.vars = {}
        for i, (key, txt, val) in enumerate((("to", "Komu:", to), ("cc", "Kopie:", cc),
                                             ("bcc", "Skrytá kopie:", bcc), ("subject", "Předmět:", subject)), start=1):
            ttk.Label(top, text=txt).grid(row=i, column=0, sticky="w", pady=2)
            v = tk.StringVar(value=val); self.vars[key] = v
            ent = ttk.Entry(top, textvariable=v); ent.grid(row=i, column=1, columnspan=2, sticky="ew", pady=2)
            if key in ("to", "cc", "bcc"):
                AddressComplete(self, ent, v, app)
        ttk.Label(top, text="Podpis:").grid(row=5, column=0, sticky="w", pady=2)
        self.sig = tk.StringVar(value=cur_sig)
        cb = ttk.Combobox(top, textvariable=self.sig, values=list(self.sig_map), state="readonly")
        cb.grid(row=5, column=1, sticky="ew"); cb.bind("<<ComboboxSelected>>", lambda e: self._apply_sig())
        self.sig_cb = cb
        ttk.Button(top, text="Upravit podpisy…", command=lambda: Signatures(app, on_close=self._reload_sigs)).grid(row=5, column=2, padx=(6, 0))

        af = ttk.Frame(self, padding=(6, 0)); af.pack(fill="x")
        ttk.Button(af, text="📎 Přidat přílohu…", command=self._add_att).pack(side="left")
        ttk.Button(af, text="Odebrat přílohy", command=self._clear_att).pack(side="left", padx=4)
        ttk.Button(af, text="🖼 Vložit obrázek…", command=self._insert_image_file).pack(side="left", padx=4)
        ttk.Label(af, text="(soubory sem můžete přetáhnout myší, výstřižek vložíte přes Ctrl+V)", foreground="#777").pack(side="left")
        self.after(300, lambda: enable_file_drop(self, self._files_dropped))
        self.att_lbl = ttk.Label(af, text="", foreground="#555")          # (ponecháno kvůli kompatibilitě)
        self.att_list = ttk.Frame(self, padding=(8, 2))                  # přílohy pod sebou, vlevo
        self.att_list.pack(fill="x")
        self._refresh_att()

        bf = ttk.Frame(self, padding=6); bf.pack(fill="x", side="bottom")   # vždy viditelná spodní lišta
        ttk.Button(bf, text="📤 Odeslat", command=self._send).pack(side="right")
        ttk.Button(bf, text="Odeslat při příští synchronizaci", command=lambda: self._send(False)).pack(side="right", padx=6)
        ttk.Button(bf, text="Uložit jako koncept do Gmailu", command=self._save_draft).pack(side="right", padx=6)
        ttk.Button(bf, text="Zahodit", command=self.destroy).pack(side="left")
        tf = ttk.Frame(self, padding=6); tf.pack(fill="both", expand=True)
        self.text = tk.Text(tf, wrap="word", font=("Segoe UI", 10), undo=True, padx=6, pady=6)
        sb = ttk.Scrollbar(tf, command=self.text.yview); self.text.configure(yscrollcommand=sb.set)
        self.text.pack(side="left", fill="both", expand=True); sb.pack(side="right", fill="y")
        self.text.tag_configure("sig", foreground="#555")
        self.images = {}                   # název obrázku v textu -> (cesta k PNG, PhotoImage)
        for seq in ("<Control-v>", "<Control-V>", "<Shift-Insert>", "<<Paste>>"):
            self.text.bind(seq, self._paste)
        self.text.bind("<Button-3>", self._text_menu)
        self.text.bind("<Control-a>", lambda event: (self.text.tag_add("sel", "1.0", "end-1c"), "break")[1])

        if body:
            # koncept: podpis nad citaci (pokud v textu je), jinak na konec
            self.text.insert("1.0", body.rstrip("\n") + "\n")
            m = re.search(r"(?m)^(Dne .+napsal|On .+wrote|-{5,}|(- ){5,}|>|Od: .+$\n(?:.*\n)?(Odesláno|Datum|Sent))", body)
            if m:
                self.text.mark_set("sigmark", f"1.0+{m.start()}c")
            else:
                self.text.mark_set("sigmark", "end-1c")
        else:
            # místo pro odpověď, pod ním podpis, pak přerušovaná čára a citace
            self.text.insert("1.0", "\n\n")
            self.text.mark_set("sigmark", "end-1c")
            self.text.mark_gravity("sigmark", "left")
            if quote:
                self.text.insert("end-1c", SEPARATOR + "\n" + quote.lstrip("\n"), ("quote",))
        self.text.mark_gravity("sigmark", "left")
        self.text.tag_configure("quote", foreground="#444")
        self._apply_sig()
        self.text.mark_set("insert", "1.0")

        self.text.focus_set()

    def _apply_sig(self):
        rng = self.text.tag_ranges("sig")
        if rng:
            start = self.text.index(rng[0])
            self.text.delete(rng[0], rng[-1])
            self.text.mark_set("sigmark", start)
        sig = signature_text(self.app.con, self.sig_map.get(self.sig.get(), 0))
        if sig:
            before = self.text.get("sigmark -1c", "sigmark") if self.text.index("sigmark") != "1.0" else "\n"
            self.text.insert("sigmark", ("" if before == "\n" else "\n") + sig + "\n", ("sig",))

    # ---------------------------------------------------- obrázky v textu
    def _paste(self, _e=None):
        try:
            from PIL import ImageGrab
            data = ImageGrab.grabclipboard()
        except Exception:
            data = None
        if data is None:
            return self._paste_text()          # ve schránce je text
        if isinstance(data, list):         # zkopírované soubory
            imgs = [p for p in data if str(p).lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".bmp"))]
            if not imgs:
                return self._paste_text()
            for p_ in imgs:
                self._insert_image(path=p_)
            return "break"
        self._insert_image(pil=data)
        return "break"

    def _paste_text(self):
        """Vloží text ze schránky (z Poznámkového bloku, Wordu, prohlížeče…)."""
        try:
            pasted = self.clipboard_get()
        except tk.TclError:
            try:
                pasted = self.clipboard_get(type="UTF8_STRING")
            except tk.TclError:
                return "break"
        pasted = pasted.replace("\r\n", "\n").replace("\r", "\n")
        try:
            self.text.delete("sel.first", "sel.last")
        except tk.TclError:
            pass
        self.text.insert("insert", pasted)
        self.text.see("insert")
        return "break"

    def _text_menu(self, event):
        menu = tk.Menu(self, tearoff=0)
        menu.add_command(label="Vyjmout\tCtrl+X", command=lambda: self.text.event_generate("<<Cut>>"))
        menu.add_command(label="Kopírovat\tCtrl+C", command=lambda: self.text.event_generate("<<Copy>>"))
        menu.add_command(label="Vložit\tCtrl+V", command=self._paste)
        menu.add_separator()
        menu.add_command(label="Vybrat vše\tCtrl+A", command=lambda: self.text.tag_add("sel", "1.0", "end-1c"))
        self.text.mark_set("insert", f"@{event.x},{event.y}") if not self.text.tag_ranges("sel") else None
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()
        return "break"

    def _insert_image_file(self):
        for p_ in filedialog.askopenfilenames(parent=self, title="Vyberte obrázek",
                                              filetypes=[("Obrázky", "*.png *.jpg *.jpeg *.gif *.bmp")]):
            self._insert_image(path=p_)

    def _insert_image(self, pil=None, path=None):
        name = f"obrazek_{datetime.datetime.now():%Y%m%d%H%M%S%f}.png"
        dst = os.path.join(OUT_DIR, name)
        try:
            from PIL import Image
            img = pil if pil is not None else Image.open(path)
            if img.mode not in ("RGB", "RGBA"):
                img = img.convert("RGBA")
            img.save(dst, "PNG")
            prev = img.copy()
            if prev.width > 640:
                prev = prev.resize((640, int(prev.height * 640 / prev.width)))
            import io as _io
            buf = _io.BytesIO(); prev.save(buf, "PNG")
            photo = tk.PhotoImage(data=base64.b64encode(buf.getvalue()).decode())
        except ImportError:
            if not path or not path.lower().endswith((".png", ".gif")):
                messagebox.showwarning(APP, "Pro vkládání výstřižků chybí knihovna Pillow.\n"
                                            "Spusťte znovu Instalovat.bat (doinstaluje ji).", parent=self)
                return
            shutil.copy2(path, dst)
            photo = tk.PhotoImage(file=dst)
            k = max(1, photo.width() // 640 + (1 if photo.width() % 640 else 0))
            if k > 1:
                photo = photo.subsample(k, k)
        except Exception as e:
            messagebox.showerror(APP, f"Obrázek se nepodařilo vložit:\n{e}", parent=self); return
        key = self.text.image_create("insert", image=photo, padx=2, pady=2)
        self.images[key] = (dst, photo)
        self.text.insert("insert", "\n")

    def _compose_parts(self):
        """Text + obrázky -> (prostý text, HTML, seznam vložených obrázků)."""
        import html as _h
        plain, html_parts, inline = [], [], []
        for kind, val, _idx in self.text.dump("1.0", "end-1c", text=True, image=True):
            if kind == "text":
                plain.append(val)
                html_parts.append(_h.escape(val).replace("\n", "<br>\n"))
            elif kind == "image" and val in self.images:
                path = self.images[val][0]
                cid = make_msgid(domain="gmailoffline.local")[1:-1]
                inline.append({"cid": cid, "path": path})
                plain.append("[obrázek]")
                html_parts.append(f'<img src="cid:{cid}" style="max-width:100%;height:auto">')
        if not inline:
            return "".join(plain), "", []
        html_doc = ('<div style="font-family:Segoe UI,Arial,sans-serif;font-size:10pt">' + "".join(html_parts) + "</div>")
        return "".join(plain), html_doc, inline

    def _fill_sig_map(self):
        self.sig_map = {"(bez podpisu)": 0}
        for r in signatures_list(self.app.con):
            self.sig_map[r["name"]] = r["id"]

    def _update_from_warning(self):
        chosen = self.id_map.get(self.frm.get())
        standard = default_identity(self.app.con)
        if standard is not None and chosen and chosen != standard["id"]:
            self.from_warning.configure(text="⚠ Jiný než výchozí odesílatel!")
        else:
            self.from_warning.configure(text="")

    def _from_changed(self):
        self._update_from_warning()
        ident = get_identity(self.app.con, self.id_map.get(self.frm.get()))
        if ident and ident["sig_id"]:
            name = next((n for n, i in self.sig_map.items() if i == ident["sig_id"]), None)
            if name and name != self.sig.get():
                self.sig.set(name); self._apply_sig()

    def _fill_from_menu(self):
        self.from_menu.delete(0, "end")
        for index, label in enumerate(self.id_map):
            self.from_menu.add_radiobutton(label=label + ("    (výchozí)" if index == 0 else ""), value=label,
                                           variable=self.frm, command=self._from_changed)

    def _reload_ids(self):
        self.id_map = {ident_label(r): r["id"] for r in identities(self.app.con)}
        self._fill_from_menu()
        if self.frm.get() not in self.id_map:
            self.frm.set(next(iter(self.id_map), ""))
        self._update_from_warning()

    def _reload_sigs(self):
        try:
            self._fill_sig_map()
            self.sig_cb.configure(values=list(self.sig_map))
            if self.sig.get() not in self.sig_map:
                self.sig.set("(bez podpisu)")
            self._apply_sig()
        except tk.TclError:
            pass

    def _add_att(self):
        for p in filedialog.askopenfilenames(parent=self, title="Vyberte přílohy"):
            dst = os.path.join(OUT_DIR, f"{datetime.datetime.now():%Y%m%d%H%M%S%f}__{os.path.basename(p)}")
            shutil.copy2(p, dst)            # kopie, aby šlo odeslat i později offline
            self.attachments.append(dst)
        self._refresh_att()

    def _files_dropped(self, paths):
        prepared, skipped = prepare_attachments(paths)
        self.attachments.extend(prepared)
        self._refresh_att()
        if skipped:
            messagebox.showwarning(APP, "Tyto soubory se nepodařilo přiložit:\n" + "\n".join(skipped), parent=self)
        self.lift(); self.focus_force()

    def _clear_att(self):
        for p in self.attachments:
            try: os.remove(p)
            except OSError: pass
        self.attachments = []; self._refresh_att()

    def _refresh_att(self):
        for old_row in self.att_list.winfo_children():
            old_row.destroy()
        for path in self.attachments:
            name = os.path.basename(path).split("__", 1)[-1]
            try:
                size = human_size(os.path.getsize(path))
            except OSError:
                size = "?"
            row = ttk.Frame(self.att_list); row.pack(fill="x", anchor="w", pady=1)
            ttk.Button(row, text="✕", width=3, command=lambda target=path: self._remove_att(target)).pack(side="left")
            ttk.Label(row, text=f"📎 {name}   ({size})").pack(side="left", padx=(6, 8))
            ttk.Button(row, text="Otevřít", command=lambda target=path: os.startfile(target) if hasattr(os, "startfile") else None
                       ).pack(side="left")

    def _remove_att(self, path):
        if path in self.attachments:
            self.attachments.remove(path)
            try:
                os.remove(path)
            except OSError:
                pass
        self._refresh_att()

    def _save_draft(self):
        row = {"to_addr": self.vars["to"].get().strip(), "cc": self.vars["cc"].get().strip(),
               "bcc": self.vars["bcc"].get().strip(), "subject": self.vars["subject"].get().strip(),
               "in_reply_to": self.in_reply_to or "", "refs": self.refs or "", "attachments": json.dumps(self.attachments)}
        row["body"], row["html"], inl = self._compose_parts()
        row["inline"] = json.dumps(inl)
        try:
            raw = build_email(self.app.cfg, row, get_identity(self.app.con, self.id_map.get(self.frm.get()))).as_bytes()
        except Exception as e:
            messagebox.showerror(APP, f"Koncept nejde uložit: {e}", parent=self); return
        con = self.app.con
        con.execute("INSERT INTO actions(kind,data) VALUES('append_draft',?)", (sqlite3.Binary(raw),))
        if self.draft_ref:             # starou verzi konceptu nahradí nová
            con.execute("INSERT INTO actions(kind,label,uid) VALUES('delete',?,?)", self.draft_ref)
            con.execute("DELETE FROM messages WHERE label=? AND uid=?", self.draft_ref)
        con.commit()
        for p in self.attachments:
            try: os.remove(p)
            except OSError: pass
        self.attachments = []
        self.destroy()
        self.app.refresh_labels()
        self.app.status.set("Koncept se uloží do Gmailu při synchronizaci…")
        self.app.start_sync()

    def _send(self, now=True):
        to = self.vars["to"].get().strip()
        if not to:
            messagebox.showwarning(APP, "Vyplňte příjemce (Komu).", parent=self); return
        bad = [a for _, a in addrs(to, self.vars["cc"].get(), self.vars["bcc"].get()) if a and "@" not in a]
        if bad:
            messagebox.showwarning(APP, "Neplatná adresa: " + ", ".join(bad), parent=self); return
        plain, html_doc, inline = self._compose_parts()
        vals = (self.label, to, self.vars["cc"].get().strip(),
                self.vars["bcc"].get().strip(), self.vars["subject"].get().strip() or "(bez předmětu)",
                plain, self.in_reply_to or "", self.refs or "",
                json.dumps(self.attachments, ensure_ascii=False), f"{datetime.datetime.now():%d.%m.%Y %H:%M}",
                self.draft_ref[0] if self.draft_ref else "", self.draft_ref[1] if self.draft_ref else 0,
                self.id_map.get(self.frm.get(), 0), html_doc, json.dumps(inline))
        con = self.app.con
        if self.outbox_id:
            con.execute("""UPDATE outbox SET label=?,to_addr=?,cc=?,bcc=?,subject=?,body=?,in_reply_to=?,refs=?,
                           attachments=?,created=?,draft_label=?,draft_uid=?,from_id=?,html=?,inline=?,error='' WHERE id=?""", vals + (self.outbox_id,))
        else:
            con.execute("""INSERT INTO outbox(label,to_addr,cc,bcc,subject,body,in_reply_to,refs,attachments,created,
                           draft_label,draft_uid,from_id,html,inline) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", vals)
        if self.draft_ref:             # koncept zmizí ze seznamu hned; na serveru po odeslání
            con.execute("DELETE FROM messages WHERE label=? AND uid=?", self.draft_ref)
        con.commit()
        self.attachments = []           # soubory teď patří Odchozí poště
        self.destroy()
        self.app.refresh_labels()
        if now:
            self.app.send_now()


APP_PASSWORD_STEPS = (
    ("Přihlaste se", "Otevřete myaccount.google.com a přihlaste se účtem, který bude program používat "
                     "(např. jmeno@gmail.com)."),
    ("Zapněte dvoufázové ověření", "Vlevo klikněte na Zabezpečení. U „Dvoufázové ověření“ musí být Zapnuto – "
                                   "pokud není, klikněte na něj a zapněte ho podle průvodce (obvykle přes telefon). "
                                   "Bez něj heslo pro aplikace vytvořit nejde."),
    ("Otevřete hesla aplikací", "Klikněte na tlačítko „Otevřít stránku s hesly“ níže "
                                "(adresa myaccount.google.com/apppasswords). Google se může znovu zeptat na heslo."),
    ("Vytvořte heslo", "Do pole Název aplikace napište „Gmail Offline“ a klikněte na Vytvořit."),
    ("Zkopírujte kód", "Zobrazí se 16 písmen ve žlutém rámečku (např. abcd efgh ijkl mnop). Zkopírujte je hned – "
                       "Google je ukáže jen jednou."),
    ("Vložte do programu", "Vložte kód do pole „Heslo pro aplikace“ (mezery nevadí), klikněte na Otestovat připojení "
                           "a pak na Uložit."),
)


def app_password_help(parent):
    """Okno s návodem na vytvoření hesla pro aplikace v Google účtu."""
    import webbrowser
    window = tk.Toplevel(parent)
    window.title("Jak vytvořit heslo pro aplikace")
    window.transient(parent)
    frame = ttk.Frame(window, padding=16); frame.pack(fill="both", expand=True)
    ttk.Label(frame, text="Heslo pro aplikace – postup v Google účtu", font=("Segoe UI", 12, "bold")).pack(anchor="w")
    ttk.Label(frame, foreground="#555", wraplength=520, justify="left",
              text="Program se do Gmailu nepřihlašuje běžným heslem, ale zvláštním 16místným heslem pro aplikace."
              ).pack(anchor="w", pady=(2, 10))
    for number, (title, text) in enumerate(APP_PASSWORD_STEPS, 1):
        step = ttk.Frame(frame); step.pack(fill="x", pady=3)
        ttk.Label(step, text=f"{number}.", font=("Segoe UI", 10, "bold"), width=3).pack(side="left", anchor="n")
        body = ttk.Frame(step); body.pack(side="left", fill="x", expand=True)
        ttk.Label(body, text=title, font=("Segoe UI", 10, "bold")).pack(anchor="w")
        ttk.Label(body, text=text, wraplength=480, justify="left").pack(anchor="w")
    ttk.Label(frame, foreground="#8a5a00", wraplength=520, justify="left", text=(
        "Firemní účet (Google Workspace): když stránka s hesly hlásí, že nastavení není dostupné, musí správce povolit "
        "dvoufázové ověření v admin.google.com → Zabezpečení → Ověření → Dvoufázové ověření.\n"
        "Po změně hesla k Google účtu Google hesla pro aplikace zruší – pak je potřeba vytvořit nové.")
              ).pack(anchor="w", pady=(10, 0))
    buttons = ttk.Frame(frame); buttons.pack(fill="x", pady=(14, 0))
    ttk.Button(buttons, text="🔑 Otevřít stránku s hesly", style="Accent.TButton",
               command=lambda: webbrowser.open("https://myaccount.google.com/apppasswords")).pack(side="left")
    ttk.Button(buttons, text="🛡 Dvoufázové ověření",
               command=lambda: webbrowser.open("https://myaccount.google.com/signinoptions/twosv")).pack(side="left", padx=6)
    ttk.Button(buttons, text="Zavřít", command=window.destroy).pack(side="right")
    window.bind("<Escape>", lambda event: window.destroy())
    window.focus_set()


class Settings(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title("Nastavení účtu")
        # obsah v posuvném rámu – okno se vejde i na menší obrazovku se zvětšeným písmem
        self._scroll_host = ttk.Frame(self); self._scroll_host.pack(side="top", fill="both", expand=True)
        self._canvas = tk.Canvas(self._scroll_host, highlightthickness=0,
                                 background=getattr(app, "theme_colors", THEMES["light"])["bg"])
        self._vbar = ttk.Scrollbar(self._scroll_host, command=self._canvas.yview)
        self._canvas.configure(yscrollcommand=self._vbar.set)
        self._canvas.pack(side="left", fill="both", expand=True)
        f = ttk.Frame(self._canvas, padding=12)
        self._canvas.create_window((0, 0), window=f, anchor="nw")
        f.bind("<Configure>", lambda event: self._canvas.configure(scrollregion=self._canvas.bbox("all")))
        self.bind("<MouseWheel>", lambda event: self._canvas.yview_scroll(int(-event.delta / 120), "units"))
        self._inner = f
        self.v = {}
        rows = (("name", "Vaše jméno (odesílatel):", False), ("email", "Gmail adresa:", False),
                ("password", "Heslo pro aplikace (16 znaků):", True), ("interval", "Automatická synchronizace (min, 0 = vypnuto):", False),
                ("drafts_interval", "Kontrola Konceptů (min, 0 = vypnuto):", False))
        for i, (k, t, secret) in enumerate(rows):
            ttk.Label(f, text=t).grid(row=i, column=0, sticky="w", pady=3)
            v = tk.StringVar(value=str(app.cfg.get(k, ""))); self.v[k] = v
            ttk.Entry(f, textvariable=v, width=38, show="•" if secret else "").grid(row=i, column=1, pady=3)
            if k == "password":
                ttk.Button(f, text="❓ Jak vytvořit heslo", command=lambda: app_password_help(self)).grid(
                    row=i, column=2, padx=(6, 0), pady=3, sticky="w")
        ttk.Label(f, foreground="#555", justify="left", text=(
            "Heslo pro aplikace vytvoříte v Google účtu – postup ukáže tlačítko „❓ Jak vytvořit heslo“.\n"
            f"Údaje se ukládají jen do tohoto počítače: {CFG_PATH}")).grid(row=5, column=0, columnspan=3, sticky="w", pady=8)
        sender_box = ttk.LabelFrame(f, text="Výchozí odesílatel – v nové zprávě je vždy první v poli Od", padding=8)
        sender_box.grid(row=7, column=0, columnspan=3, sticky="ew", pady=(0, 8))
        self.sender_rows = identities(app.con)
        self.sender_labels = [ident_label(row) for row in self.sender_rows]
        current_default = default_identity(app.con)
        self.default_sender = tk.StringVar(value=ident_label(current_default) if current_default else "")
        self.sender_cb = ttk.Combobox(sender_box, textvariable=self.default_sender, values=self.sender_labels,
                                      state="readonly", width=48)
        self.sender_cb.grid(row=0, column=0, sticky="w")
        ttk.Button(sender_box, text="Odesílatelé…", command=lambda: Identities(app, on_close=self._reload_senders)).grid(
            row=0, column=1, padx=(6, 0))
        ttk.Label(sender_box, foreground="#666", wraplength=520, justify="left", text=(
            "Pokud v nové zprávě vyberete jiného odesílatele, program to zvýrazní oranžově, "
            "aby e-mail omylem neodešel z jiné adresy.")).grid(row=1, column=0, columnspan=2, sticky="w", pady=(4, 0))
        tr = ttk.Frame(f); tr.grid(row=8, column=0, columnspan=2, sticky="ew", pady=(0, 6))
        ttk.Label(tr, text="Klíč Mistral API (překlad přímo v programu):").pack(side="left")
        self.mkey = tk.StringVar(value=app.cfg.get("mistral_key", ""))
        ttk.Entry(tr, textvariable=self.mkey, width=30, show="•").pack(side="left", padx=6)
        self.auto_tr = tk.BooleanVar(value=bool(app.cfg.get("auto_translate")))
        ttk.Checkbutton(f, text="Cizojazyčné zprávy překládat automaticky (jen s klíčem Mistral)",
                        variable=self.auto_tr).grid(row=9, column=0, columnspan=2, sticky="w", pady=(0, 6))
        self.hdr_only = tk.BooleanVar(value=app.cfg.get("headers_only", True))
        ttk.Checkbutton(f, text="Stahovat jen hlavičky – celou zprávu až po kliknutí (rychlejší)",
                        variable=self.hdr_only).grid(row=6, column=0, columnspan=2, sticky="w", pady=(0, 8))
        nf = ttk.LabelFrame(f, text="Upozornění a odkazy", padding=8)
        nf.grid(row=10, column=0, columnspan=2, sticky="ew", pady=(4, 8))
        self.notify_sound = tk.BooleanVar(value=bool(app.cfg.get("notify_sound")))
        ttk.Checkbutton(nf, text="Při nové poště přehrát zvuk", variable=self.notify_sound).grid(row=0, column=0, columnspan=3, sticky="w")
        self.notify_times_on = tk.BooleanVar(value=bool(app.cfg.get("notify_times_on")))
        ttk.Checkbutton(nf, text="Upozorňovat jen v těchto dnech a hodinách:", variable=self.notify_times_on).grid(
            row=1, column=0, columnspan=3, sticky="w", pady=(6, 2))
        days_frame = ttk.Frame(nf); days_frame.grid(row=2, column=0, columnspan=3, sticky="w", padx=(20, 0))
        saved_days = app.cfg.get("notify_days", [0, 1, 2, 3, 4])
        self.notify_days = [tk.BooleanVar(value=index in saved_days) for index in range(7)]
        for index, day_name in enumerate(DAY_NAMES):
            ttk.Checkbutton(days_frame, text=day_name, variable=self.notify_days[index]).pack(side="left")
        hours_frame = ttk.Frame(nf); hours_frame.grid(row=3, column=0, columnspan=3, sticky="w", padx=(20, 0), pady=2)
        self.notify_from = tk.StringVar(value=app.cfg.get("notify_from", "7:00"))
        self.notify_to = tk.StringVar(value=app.cfg.get("notify_to", "19:00"))
        ttk.Label(hours_frame, text="od").pack(side="left")
        ttk.Entry(hours_frame, textvariable=self.notify_from, width=6).pack(side="left", padx=4)
        ttk.Label(hours_frame, text="do").pack(side="left")
        ttk.Entry(hours_frame, textvariable=self.notify_to, width=6).pack(side="left", padx=4)
        ttk.Label(hours_frame, foreground="#555", text="  (mimo tuto dobu se pošta stáhne potichu)").pack(side="left")
        self.confirm_links = tk.BooleanVar(value=app.cfg.get("confirm_links", True))
        ttk.Checkbutton(nf, text="Před otevřením odkazu ze zprávy ukázat celou adresu a zeptat se (ochrana před podvody)",
                        variable=self.confirm_links).grid(row=4, column=0, columnspan=3, sticky="w", pady=(8, 2))
        ttk.Label(nf, text="Důvěryhodné domény (bez dotazu):").grid(row=5, column=0, sticky="w", padx=(20, 0))
        self.trusted_hosts = tk.StringVar(value=", ".join(app.cfg.get("trusted_hosts", [])))
        ttk.Entry(nf, textvariable=self.trusted_hosts, width=44).grid(row=5, column=1, columnspan=2, sticky="w", padx=4)
        appearance = ttk.LabelFrame(f, text="Vzhled a soukromí", padding=8)
        appearance.grid(row=11, column=0, columnspan=2, sticky="ew", pady=(0, 8))
        ttk.Label(appearance, text="Motiv:").grid(row=0, column=0, sticky="w")
        self.theme_choice = tk.StringVar(value="Tmavý" if app.cfg.get("theme") == "dark" else "Světlý")
        ttk.Combobox(appearance, textvariable=self.theme_choice, values=("Světlý", "Tmavý"), state="readonly", width=10
                     ).grid(row=0, column=1, sticky="w", padx=4)
        ttk.Label(appearance, text="Barva:").grid(row=0, column=2, sticky="w", padx=(12, 0))
        self.accent_choice = tk.StringVar(value=app.cfg.get("accent", "Modrá"))
        ttk.Combobox(appearance, textvariable=self.accent_choice, values=tuple(ACCENTS), state="readonly", width=10
                     ).grid(row=0, column=3, sticky="w", padx=4)
        ttk.Label(appearance, text="Hustota:").grid(row=0, column=4, sticky="w", padx=(12, 0))
        self.density_choice = tk.StringVar(value=app.cfg.get("density", "Normální"))
        ttk.Combobox(appearance, textvariable=self.density_choice, values=tuple(DENSITIES), state="readonly", width=10
                     ).grid(row=0, column=5, sticky="w", padx=4)
        self.block_images = tk.BooleanVar(value=app.cfg.get("block_images", True))
        ttk.Checkbutton(appearance, text="Skrýt obrázky z internetu a sledovací pixely ve zprávách (lze zobrazit tlačítkem)",
                        variable=self.block_images).grid(row=1, column=0, columnspan=6, sticky="w", pady=(6, 0))
        invoices = ttk.LabelFrame(f, text="Faktury", padding=8)
        invoices.grid(row=12, column=0, columnspan=2, sticky="ew", pady=(0, 8))
        self.invoice_auto = tk.BooleanVar(value=app.cfg.get("invoice_auto", True))
        ttk.Checkbutton(invoices, text="Faktury z nové pošty automaticky ukládat (PDF, ISDOC, XML, ZIP) do složky:",
                        variable=self.invoice_auto).grid(row=0, column=0, columnspan=2, sticky="w")
        self.invoice_dir = tk.StringVar(value=invoice_root(app.cfg))
        ttk.Entry(invoices, textvariable=self.invoice_dir, width=52).grid(row=1, column=0, sticky="ew", pady=(4, 0))
        ttk.Button(invoices, text="Vybrat…", command=lambda: self.invoice_dir.set(
            os.path.normpath(filedialog.askdirectory(parent=self, initialdir=self.invoice_dir.get()) or self.invoice_dir.get()))
            ).grid(row=1, column=1, padx=(6, 0), pady=(4, 0))
        ttk.Label(invoices, foreground="#666", text="Uvnitř se tvoří podsložky podle měsíců (např. 2026-11). "
                  "Faktura se pozná podle slov faktura, invoice, daňový doklad, účtenka, dobropis…").grid(
            row=2, column=0, columnspan=2, sticky="w", pady=(4, 0))
        b = ttk.Frame(self, padding=(12, 8)); b.pack(side="bottom", anchor="e", before=self._scroll_host)
        self.after_idle(self._fit_to_screen)
        ttk.Button(b, text="Otestovat připojení", command=self._test).pack(side="left", padx=4)
        ttk.Button(b, text="Uložit", command=self._save).pack(side="left")
        self.grab_set()

    def _collect(self):
        c = {k: v.get().strip() for k, v in self.v.items()}
        c["password"] = c["password"].replace(" ", "")
        try: c["interval"] = int(c["interval"] or 0)
        except ValueError: c["interval"] = 0
        try: c["drafts_interval"] = float(str(c["drafts_interval"]).replace(",", ".") or 0)
        except ValueError: c["drafts_interval"] = 1
        c["headers_only"] = bool(self.hdr_only.get())
        c["mistral_key"] = self.mkey.get().strip()
        c["auto_translate"] = bool(self.auto_tr.get())
        c["notify_sound"] = bool(self.notify_sound.get())
        c["notify_times_on"] = bool(self.notify_times_on.get())
        c["notify_days"] = [index for index, day_var in enumerate(self.notify_days) if day_var.get()]
        c["notify_from"] = self.notify_from.get().strip() or "7:00"
        c["notify_to"] = self.notify_to.get().strip() or "19:00"
        c["confirm_links"] = bool(self.confirm_links.get())
        c["theme"] = "dark" if self.theme_choice.get() == "Tmavý" else "light"
        c["accent"] = self.accent_choice.get() if self.accent_choice.get() in ACCENTS else "Modrá"
        c["density"] = self.density_choice.get() if self.density_choice.get() in DENSITIES else "Normální"
        c["block_images"] = bool(self.block_images.get())
        c["invoice_auto"] = bool(self.invoice_auto.get())
        c["invoice_dir"] = (self.invoice_dir.get() or "").strip()
        c["trusted_hosts"] = sorted({host.strip().lower().lstrip(".") for host in re.split(r"[,;\s]+", self.trusted_hosts.get())
                                     if host.strip()})
        return c

    def _test(self):
        c = self._collect()
        self.config(cursor="watch"); self.update()
        try:
            test_login(c)
            messagebox.showinfo(APP, "Připojení k Gmailu funguje (příjem i odesílání).", parent=self)
        except Exception as e:
            messagebox.showerror(APP, f"Připojení se nezdařilo:\n{e}", parent=self)
        finally:
            self.config(cursor="")

    def _fit_to_screen(self):
        self.update_idletasks()
        width = self._inner.winfo_reqwidth()
        wanted = self._inner.winfo_reqheight()
        available = self.winfo_screenheight() - 160
        self._canvas.configure(width=width, height=min(wanted, available))
        if wanted > available:
            self._vbar.pack(side="right", fill="y")

    def _reload_senders(self):
        self.sender_rows = identities(self.app.con)
        self.sender_labels = [ident_label(row) for row in self.sender_rows]
        self.sender_cb.configure(values=self.sender_labels)
        if self.default_sender.get() not in self.sender_labels:
            self.default_sender.set(self.sender_labels[0] if self.sender_labels else "")

    def _save(self):
        c = self._collect()
        if "@" not in c["email"] or not c["password"]:
            messagebox.showwarning(APP, "Vyplňte Gmail adresu a heslo pro aplikace.", parent=self); return
        chosen = next((row for row, label in zip(self.sender_rows, self.sender_labels) if label == self.default_sender.get()), None)
        previous = default_identity(self.app.con)
        if chosen is not None and (previous is None or chosen["id"] != previous["id"]):
            c["default_sender_set"] = True
        self.app.cfg.update(c); save_cfg(self.app.cfg)
        try:
            if chosen is not None and c.get("default_sender_set"):
                set_default_identity(self.app.con, chosen["id"])
            sync_main_identity(self.app.con, self.app.cfg)
        except sqlite3.Error as error:
            log_error("Výchozí odesílatel", error)
        self.app.apply_theme()
        self.app._schedule_auto()
        self.app._schedule_drafts()
        self.destroy()
        self.app.start_sync()


EMAIL_RE = re.compile(r"[\w.+'-]+@[\w-]+(?:\.[\w-]+)+")


class AddressText(tk.Text):
    """Řádky hlavičky (Od, Komu, Kopie) jako text, který jde označit myší a zkopírovat.
    Dvojklik na adresu ji zkopíruje, pravé tlačítko nabídne kopírování a novou zprávu."""
    def __init__(self, parent, app, **options):
        settings = dict(height=1, width=1, wrap="word", borderwidth=0, highlightthickness=0, relief="flat",
                        padx=0, pady=0, cursor="xterm")
        settings.update(options)
        super().__init__(parent, **settings)
        self.app = app
        self.configure(state="disabled")
        self.bind("<Double-1>", self._copy_clicked_address)
        self.bind("<Button-3>", self._menu)
        self.bind("<Control-c>", lambda event: self.event_generate("<<Copy>>"))
        self.bind("<Control-a>", lambda event: (self.tag_add("sel", "1.0", "end-1c"), "break")[1])
        self.bind("<Configure>", lambda event: self._fit_height())

    def set(self, text):
        self.configure(state="normal")
        self.delete("1.0", "end")
        self.insert("1.0", text or "")
        self.configure(state="disabled", height=max(1, (text or "").count("\n") + 1))
        self.after_idle(self._fit_height)

    def _fit_height(self):
        """Výška podle zalomených řádků (dlouhý seznam příjemců se nesmí schovat)."""
        try:
            lines = self.count("1.0", "end-1c", "displaylines")
            lines = lines[0] if isinstance(lines, tuple) else lines
            if lines:
                self.configure(height=min(8, max(1, int(lines))))
        except (tk.TclError, TypeError, ValueError):
            pass

    def _address_at(self, index):
        line_start = self.index(f"{index} linestart")
        line = self.get(line_start, f"{index} lineend")
        column = int(index.split(".")[1])
        for match in EMAIL_RE.finditer(line):
            if match.start() <= column <= match.end():
                return match.group(0), f"{line_start}+{match.start()}c", f"{line_start}+{match.end()}c"
        return None, None, None

    def _copy(self, text):
        self.app.clipboard_clear(); self.app.clipboard_append(text)
        self.app.status.set(f"Zkopírováno: {text}")

    def _copy_clicked_address(self, event):
        address, start, end = self._address_at(self.index(f"@{event.x},{event.y}"))
        if address:
            self.tag_remove("sel", "1.0", "end"); self.tag_add("sel", start, end)
            self._copy(address)
            return "break"
        return None

    def _menu(self, event):
        menu = tk.Menu(self, tearoff=0)
        try:
            selected = self.get("sel.first", "sel.last")
        except tk.TclError:
            selected = ""
        if selected:
            menu.add_command(label="Kopírovat označené", command=lambda: self._copy(selected))
        addresses = []
        for address in EMAIL_RE.findall(self.get("1.0", "end")):
            if address.lower() not in [known.lower() for known in addresses]:
                addresses.append(address)
        for address in addresses[:15]:
            menu.add_command(label=f"Kopírovat  {address}", command=lambda value=address: self._copy(value))
        if addresses:
            menu.add_separator()
            for address in addresses[:15]:
                menu.add_command(label=f"Nová zpráva pro  {address}",
                                 command=lambda value=address: Compose(self.app, label=self.app._compose_label(), to=value))
            if len(addresses) > 1:
                menu.add_separator()
                menu.add_command(label="Kopírovat všechny adresy", command=lambda: self._copy(", ".join(addresses)))
        menu.add_command(label="Kopírovat celý text", command=lambda: self._copy(self.get("1.0", "end-1c")))
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()
        return "break"


class AttachmentSaver(tk.Toplevel):
    """Uložení příloh: všechny (nebo vybrané) najednou do jedné složky, případně do nové podsložky."""
    def __init__(self, app, message_row, attachments):
        super().__init__(app)
        self.app, self.attachments = app, attachments
        self.title(f"Přílohy ({len(attachments)}) – {message_row['subject'] or '(bez předmětu)'}")
        frame = ttk.Frame(self, padding=12); frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Zaškrtnuté přílohy se uloží najednou do jedné složky:", font=app.bold).pack(side="top", anchor="w")
        # dolní část (tlačítka, Kam uložit) se balí jako první, takže zůstane vidět vždy
        buttons = ttk.Frame(frame); buttons.pack(side="bottom", fill="x", pady=(10, 0))
        ttk.Button(buttons, text="Zrušit", command=self.destroy).pack(side="right")
        ttk.Button(buttons, text="💾 Uložit vybrané", style="Accent.TButton", command=self._save).pack(side="right", padx=6)
        target = ttk.LabelFrame(frame, text="Kam uložit", padding=8); target.pack(side="bottom", fill="x", pady=(10, 0))
        self.folder = tk.StringVar(value=app.cfg.get("attachments_dir") if os.path.isdir(app.cfg.get("attachments_dir", "") or "")
                                   else default_download_dir())
        ttk.Entry(target, textvariable=self.folder).grid(row=0, column=0, sticky="ew")
        ttk.Button(target, text="Vybrat složku…", command=self._choose).grid(row=0, column=1, padx=(6, 0))
        target.columnconfigure(0, weight=1)
        stamp = ""
        try:
            stamp = datetime.datetime.fromtimestamp(float(message_row["ts"])).strftime("%Y-%m-%d") + " "
        except (TypeError, ValueError, OSError, KeyError, IndexError):
            pass
        self.make_subfolder = tk.BooleanVar(value=len(attachments) > 1)
        self.subfolder = tk.StringVar(value=safe_filename(stamp + (message_row["subject"] or "Přílohy"))[:80])
        ttk.Checkbutton(target, text="Vytvořit novou podsložku:", variable=self.make_subfolder).grid(row=1, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(target, textvariable=self.subfolder).grid(row=2, column=0, columnspan=2, sticky="ew")
        self.open_after = tk.BooleanVar(value=True)
        ttk.Checkbutton(target, text="Po uložení otevřít složku", variable=self.open_after).grid(row=3, column=0, sticky="w", pady=(6, 0))
        select_row = ttk.Frame(frame); select_row.pack(side="bottom", fill="x")
        self.checks = []
        ttk.Button(select_row, text="Vybrat vše", command=lambda: [check.set(True) for check in self.checks]).pack(side="left")
        ttk.Button(select_row, text="Zrušit výběr", command=lambda: [check.set(False) for check in self.checks]).pack(side="left", padx=4)
        list_frame = ttk.Frame(frame); list_frame.pack(side="top", fill="both", expand=True, pady=(6, 6))
        row_px = int(32 * self.winfo_fpixels("1i") / 96)
        canvas = tk.Canvas(list_frame, highlightthickness=0, height=row_px * min(max(len(attachments), 2), 8),
                           background=getattr(app, "theme_colors", THEMES["light"])["bg"])
        scroll = ttk.Scrollbar(list_frame, command=canvas.yview); canvas.configure(yscrollcommand=scroll.set)
        rows = ttk.Frame(canvas); canvas.create_window((0, 0), window=rows, anchor="nw")
        rows.bind("<Configure>", lambda event: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.pack(side="left", fill="both", expand=True)
        if len(attachments) > 8:
            scroll.pack(side="right", fill="y")
        for index, (attachment_name, part) in enumerate(attachments):
            payload = part.get_payload(decode=True) or b""
            checked = tk.BooleanVar(value=True); self.checks.append(checked)
            row = ttk.Frame(rows); row.pack(fill="x", pady=1)
            ttk.Checkbutton(row, variable=checked, text=f"{attachment_name}   ({human_size(len(payload))})").pack(side="left")
            ttk.Button(row, text="Otevřít", command=lambda position=index: self._open_one(position)).pack(side="right", padx=4)
        self.bind("<Return>", lambda event: self._save()); self.bind("<Escape>", lambda event: self.destroy())
        self.transient(app)
        self.update_idletasks()      # velikost podle obsahu, ale nikdy větší než obrazovka
        width = min(max(self.winfo_reqwidth(), int(640 * self.winfo_fpixels("1i") / 96)), self.winfo_screenwidth() - 40)
        height = min(self.winfo_reqheight(), self.winfo_screenheight() - 80)
        x = app.winfo_rootx() + (app.winfo_width() - width) // 2        # i na levém monitoru (záporné x)
        y = app.winfo_rooty() + 30
        self.geometry(f"{width}x{height}+{x}+{y}")
        self.focus_set()

    def _choose(self):
        chosen = filedialog.askdirectory(title="Kam uložit přílohy?", initialdir=self.folder.get(), parent=self, mustexist=False)
        if chosen:
            self.folder.set(os.path.normpath(chosen))

    def _open_one(self, position):
        attachment_name, part = self.attachments[position]
        folder = os.path.join(DATA_DIR, "nahled"); os.makedirs(folder, exist_ok=True)
        path = unique_path(folder, safe_filename(attachment_name))
        with open(path, "wb") as handle:
            handle.write(part.get_payload(decode=True) or b"")
        if hasattr(os, "startfile"):
            os.startfile(path)

    def _save(self):
        chosen = [item for item, checked in zip(self.attachments, self.checks) if checked.get()]
        if not chosen:
            messagebox.showinfo(APP, "Zaškrtněte aspoň jednu přílohu.", parent=self); return
        folder = (self.folder.get() or "").strip() or default_download_dir()
        if self.make_subfolder.get() and self.subfolder.get().strip():
            folder = os.path.join(folder, safe_filename(self.subfolder.get()))
        try:
            os.makedirs(folder, exist_ok=True)
            for attachment_name, part in chosen:
                with open(unique_path(folder, safe_filename(attachment_name)), "wb") as handle:
                    handle.write(part.get_payload(decode=True) or b"")
        except OSError as error:
            messagebox.showerror(APP, f"Přílohy se nepodařilo uložit:\n{error}", parent=self); return
        self.app.cfg["attachments_dir"] = (self.folder.get() or "").strip(); save_cfg(self.app.cfg)
        self.app.status.set(f"Uloženo příloh: {len(chosen)} → {folder}")
        if self.open_after.get() and hasattr(os, "startfile"):
            os.startfile(folder)
        self.destroy()


def fill_open_buttons(frame, names, open_callback, limit=3):
    """Tlačítka „📄 název“ – kliknutím se příloha rovnou otevře. Víc příloh je v okně Uložit přílohy."""
    for index, name in enumerate(names[:limit]):
        short = name if len(name) <= 32 else name[:29] + "…"
        ttk.Button(frame, text=f"📄 {short}", command=lambda position=index: open_callback(position)).pack(side="left", padx=2)


def enable_file_drop(window, callback):
    """Přetažení souborů myší z plochy / Průzkumníka (Windows WM_DROPFILES, bez dalších knihoven).
    callback dostane seznam cest. Vrací True, když se podařilo zapnout."""
    if sys.platform != "win32":
        return False
    try:
        import ctypes
        from ctypes import wintypes
        user32, shell32 = ctypes.windll.user32, ctypes.windll.shell32
        WM_DROPFILES, GWLP_WNDPROC = 0x0233, -4
        LRESULT = ctypes.c_ssize_t
        WNDPROC = ctypes.WINFUNCTYPE(LRESULT, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM)
        set_window_long = getattr(user32, "SetWindowLongPtrW", None) or user32.SetWindowLongW
        set_window_long.restype = ctypes.c_void_p
        set_window_long.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_void_p]
        user32.CallWindowProcW.restype = LRESULT
        user32.CallWindowProcW.argtypes = [ctypes.c_void_p, wintypes.HWND, wintypes.UINT, wintypes.WPARAM, wintypes.LPARAM]
        shell32.DragQueryFileW.restype = wintypes.UINT
        shell32.DragQueryFileW.argtypes = [ctypes.c_void_p, wintypes.UINT, ctypes.c_wchar_p, wintypes.UINT]
        shell32.DragFinish.argtypes = [ctypes.c_void_p]
        shell32.DragAcceptFiles.argtypes = [wintypes.HWND, wintypes.BOOL]
        window.update_idletasks()
        hwnd = int(window.wm_frame(), 16)
        state = {}

        def window_procedure(handle, message, wparam, lparam):
            if message == WM_DROPFILES:
                count = shell32.DragQueryFileW(wparam, 0xFFFFFFFF, None, 0)
                dropped = []
                for index in range(count):
                    length = shell32.DragQueryFileW(wparam, index, None, 0) + 1
                    buffer = ctypes.create_unicode_buffer(length)
                    shell32.DragQueryFileW(wparam, index, buffer, length)
                    dropped.append(buffer.value)
                shell32.DragFinish(wparam)
                window.after(10, lambda: callback(dropped))
                return 0
            return user32.CallWindowProcW(state["previous"], handle, message, wparam, lparam)

        state["procedure"] = WNDPROC(window_procedure)          # odkaz musí zůstat živý
        state["previous"] = set_window_long(hwnd, GWLP_WNDPROC, ctypes.cast(state["procedure"], ctypes.c_void_p))
        shell32.DragAcceptFiles(hwnd, True)
        window._file_drop_state = state
        return True
    except Exception as error:
        log_error("Přetahování souborů", error)
        return False


class FolderPicker(tk.Toplevel):
    """Výběr cílového štítku pro přesun / kopii vybraných zpráv (s hledáním podle názvu)."""
    def __init__(self, app, items, copy):
        super().__init__(app)
        self.app, self.items, self.copy = app, items, copy
        self.title(("Kopírovat" if copy else "Přesunout") + f" {len(items)} zpráv do štítku")
        frame = ttk.Frame(self, padding=12); frame.pack(fill="both", expand=True)
        ttk.Label(frame, text=f"Vybraných zpráv: {len(items)}. Kam je {'zkopírovat' if copy else 'přesunout'}?",
                  font=app.bold).pack(anchor="w")
        self.query = tk.StringVar()
        entry = ttk.Entry(frame, textvariable=self.query); entry.pack(fill="x", pady=(8, 4))
        ttk.Label(frame, text="napište část názvu složky, Enter = potvrdit", foreground="#777").pack(anchor="w")
        colors = getattr(app, "theme_colors", THEMES["light"])
        self.listbox = tk.Listbox(frame, height=16, activestyle="none", font=("Segoe UI", 10), borderwidth=0,
                                  highlightthickness=1, highlightbackground=colors.get("border", "#ccc"),
                                  background=colors.get("panel", "#fff"), foreground=colors.get("fg", "#000"),
                                  selectbackground=colors.get("accent", "#2563eb"), selectforeground="#ffffff")
        self.listbox.pack(fill="both", expand=True, pady=(4, 0))
        skip = ("\\drafts", "\\all", "\\important", "\\flagged")
        self.folders = [(row["raw"], row["name"]) for row in app.con.execute("SELECT raw, name, special FROM labels ORDER BY name")
                        if row["raw"] != app.current and not any(flag in (row["special"] or "") for flag in skip)]
        self.shown = []
        self.query.trace_add("write", lambda *args: self._filter())
        self._filter()
        buttons = ttk.Frame(frame); buttons.pack(fill="x", pady=(10, 0))
        ttk.Button(buttons, text="Zrušit", command=self.destroy).pack(side="right")
        ttk.Button(buttons, text="📂 Kopírovat sem" if copy else "📂 Přesunout sem", style="Accent.TButton",
                   command=self._confirm).pack(side="right", padx=6)
        entry.bind("<Down>", lambda event: self._move(1)); entry.bind("<Up>", lambda event: self._move(-1))
        self.bind("<Return>", lambda event: self._confirm()); self.bind("<Escape>", lambda event: self.destroy())
        self.listbox.bind("<Double-1>", lambda event: self._confirm())
        self.transient(app); self.geometry("440x520"); entry.focus_set()

    def _filter(self):
        words = self.query.get().lower().split()
        self.shown = [(raw, name) for raw, name in self.folders if all(word in name.lower() for word in words)]
        self.listbox.delete(0, "end")
        for _raw, name in self.shown:
            depth = name.count("/")
            self.listbox.insert("end", "    " * depth + name.split("/")[-1] + (f"     ({name})" if depth else ""))
        if self.shown:
            self.listbox.selection_set(0)

    def _move(self, step):
        if not self.shown:
            return "break"
        index = (self.listbox.curselection() or (0,))[0]
        index = max(0, min(len(self.shown) - 1, index + step))
        self.listbox.selection_clear(0, "end"); self.listbox.selection_set(index); self.listbox.see(index)
        return "break"

    def _confirm(self):
        selection = self.listbox.curselection()
        if not selection or not self.shown:
            return
        target, name = self.shown[selection[0]]
        if len(self.items) > 20 and not messagebox.askyesno(
                APP, f"{'Zkopírovat' if self.copy else 'Přesunout'} {len(self.items)} zpráv do „{name}“?", parent=self):
            return
        self.destroy()
        self.app.move_messages(self.items, target, copy=self.copy)


class CommandPalette(tk.Toplevel):
    """Ctrl+K – napište, co chcete udělat (příkaz nebo název složky), Enter spustí."""
    def __init__(self, app, actions):
        super().__init__(app)
        self.app, self.actions, self.shown = app, actions, []
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        colors = getattr(app, "theme_colors", THEMES["light"])
        frame = tk.Frame(self, background=colors.get("accent", "#2563eb"), padx=2, pady=2); frame.pack(fill="both", expand=True)
        inner = ttk.Frame(frame, padding=8); inner.pack(fill="both", expand=True)
        self.query = tk.StringVar()
        entry = ttk.Entry(inner, textvariable=self.query, font=("Segoe UI", 12)); entry.pack(fill="x")
        self.listbox = tk.Listbox(inner, height=12, activestyle="none", font=("Segoe UI", 10), borderwidth=0,
                                  highlightthickness=0, background=colors.get("panel", "#ffffff"),
                                  foreground=colors.get("fg", "#000000"), selectbackground=colors.get("accent", "#2563eb"),
                                  selectforeground="#ffffff")
        self.listbox.pack(fill="both", expand=True, pady=(6, 0))
        ttk.Label(inner, text="↑ ↓ vybrat   Enter spustit   Esc zavřít", style="TLabel", foreground=colors.get("muted", "#666")
                  ).pack(anchor="w", pady=(4, 0))
        self.query.trace_add("write", lambda *args: self._filter())
        entry.bind("<Down>", lambda event: self._move(1)); entry.bind("<Up>", lambda event: self._move(-1))
        entry.bind("<Return>", lambda event: self._run()); self.listbox.bind("<Double-1>", lambda event: self._run())
        self.bind("<Escape>", lambda event: self.destroy())
        entry.bind("<FocusOut>", lambda event: self.after(200, self._close_if_unfocused))
        width = 560
        x = app.winfo_rootx() + max(0, (app.winfo_width() - width) // 2); y = app.winfo_rooty() + 90
        self.geometry(f"{width}x330+{x}+{y}")
        self._filter()
        entry.focus_force()

    def _close_if_unfocused(self):
        try:
            if self.focus_get() is None:
                self.destroy()
        except (KeyError, tk.TclError):
            pass

    def _filter(self):
        words = self.query.get().lower().split()
        self.shown = [action for action in self.actions if all(word in action[0].lower() for word in words)][:60]
        self.listbox.delete(0, "end")
        for label, shortcut, _command in self.shown:
            self.listbox.insert("end", f"{label}" + (f"      [{shortcut}]" if shortcut else ""))
        if self.shown:
            self.listbox.selection_set(0)

    def _move(self, step):
        if not self.shown:
            return "break"
        index = (self.listbox.curselection() or (0,))[0]
        index = max(0, min(len(self.shown) - 1, index + step))
        self.listbox.selection_clear(0, "end"); self.listbox.selection_set(index); self.listbox.see(index)
        return "break"

    def _run(self):
        if not self.shown:
            return
        index = (self.listbox.curselection() or (0,))[0]
        command = self.shown[index][2]
        self.destroy()
        self.app.after(10, command)


class LinkConfirm(tk.Toplevel):
    """Před otevřením odkazu ukáže skutečnou adresu (ochrana před podvodnými odkazy)."""
    def __init__(self, parent, app, url, host):
        super().__init__(parent)
        self.app, self.url, self.host = app, url, host
        self.title("Otevřít odkaz?")
        self.resizable(False, False)
        frame = ttk.Frame(self, padding=14); frame.pack(fill="both")
        ttk.Label(frame, text="Odkaz vede na doménu:").pack(anchor="w")
        ttk.Label(frame, text=host or "(neznámá)", font=app.bold, foreground="#0b57d0").pack(anchor="w", pady=(0, 6))
        ttk.Label(frame, text="Celá adresa:").pack(anchor="w")
        address_box = tk.Text(frame, height=3, width=70, wrap="char", font=("Segoe UI", 9), background="#f7f7f7", relief="flat")
        address_box.insert("1.0", url); address_box.configure(state="disabled"); address_box.pack(fill="x", pady=(0, 8))
        ttk.Label(frame, foreground="#555", wraplength=520, justify="left", text=(
            "Pokud doménu neznáte nebo se liší od odesílatele (např. banka, Google, dopravce), odkaz neotevírejte.")).pack(anchor="w")
        buttons = ttk.Frame(frame); buttons.pack(fill="x", pady=(10, 0))
        ttk.Button(buttons, text="Zrušit", command=self.destroy).pack(side="right")
        ttk.Button(buttons, text=f"Otevřít a {host} důvěřovat", command=lambda: self._open(True)).pack(side="right", padx=6)
        ttk.Button(buttons, text="Otevřít", command=lambda: self._open(False)).pack(side="right")
        self.bind("<Escape>", lambda event: self.destroy())
        self.transient(parent); self.grab_set(); self.focus_set()

    def _open(self, trust):
        import webbrowser
        if trust and self.host:
            trusted_hosts = set(self.app.cfg.get("trusted_hosts", [])); trusted_hosts.add(self.host)
            self.app.cfg["trusted_hosts"] = sorted(trusted_hosts); save_cfg(self.app.cfg)
        webbrowser.open(self.url)
        self.app.status.set("Otevírám v prohlížeči: " + self.url)
        self.destroy()


class Labels(tk.Toplevel):
    """Pro každou složku: stahovat ano/ne, výchozí podpis (ze seznamu) a výchozí odesílatel. Lze i hromadně."""
    def __init__(self, app, select=None, on_close=None):
        super().__init__(app)
        self.app, self.on_close = app, on_close
        self.title("Složky – podpisy, odesílatelé a mazání")
        self.geometry("1150x640")
        self.protocol("WM_DELETE_WINDOW", self._close)
        pw = ttk.PanedWindow(self, orient="horizontal"); pw.pack(fill="both", expand=True, padx=6, pady=6)
        lf = ttk.Frame(pw); pw.add(lf, weight=3)
        self.tv = ttk.Treeview(lf, columns=("sync", "sig", "od", "maz"), selectmode="extended")
        for c, t, w in (("#0", "Složka", 220), ("sync", "Stahovat", 70), ("sig", "Podpis", 150), ("od", "Odesílatel", 200),
                        ("maz", "Mazat starší", 90)):
            self.tv.heading(c, text=t); self.tv.column(c, width=w, anchor="w" if c not in ("sync", "maz") else "center")
        lb = ttk.Frame(lf); lb.pack(side="bottom", fill="x", pady=(4, 0))
        ttk.Button(lb, text="Vybrat všechny složky", command=lambda: self.tv.selection_set(self.tv.get_children())).pack(side="left")
        ttk.Label(lb, foreground="#555", text="  Ctrl / Shift + klik = více složek").pack(side="left")
        sb = ttk.Scrollbar(lf, command=self.tv.yview); self.tv.configure(yscrollcommand=sb.set)
        self.tv.pack(side="left", fill="both", expand=True); sb.pack(side="right", fill="y")
        self.tv.bind("<<TreeviewSelect>>", self._sel)

        rf = ttk.Frame(pw, padding=(10, 0)); pw.add(rf, weight=2)
        rf.columnconfigure(1, weight=1)
        self.name = ttk.Label(rf, text="Vyberte složku vlevo (nebo více složek najednou)", font=app.bold, wraplength=360)
        self.name.grid(row=0, column=0, columnspan=3, sticky="w")
        self.sync = tk.BooleanVar()
        ttk.Checkbutton(rf, text="Stahovat tuto složku do počítače", variable=self.sync).grid(row=1, column=0, columnspan=3, sticky="w", pady=(10, 4))
        ttk.Label(rf, text="Výchozí podpis:").grid(row=2, column=0, sticky="w", pady=4)
        self.sig = tk.StringVar()
        self.sig_cb = ttk.Combobox(rf, textvariable=self.sig, state="readonly"); self.sig_cb.grid(row=2, column=1, sticky="ew")
        ttk.Button(rf, text="Podpisy…", command=lambda: Signatures(app, on_close=self._reload)).grid(row=2, column=2, padx=(6, 0))
        ttk.Label(rf, text="Výchozí odesílatel:").grid(row=3, column=0, sticky="w", pady=4)
        self.frm = tk.StringVar()
        self.frm_cb = ttk.Combobox(rf, textvariable=self.frm, state="readonly"); self.frm_cb.grid(row=3, column=1, sticky="ew")
        ttk.Button(rf, text="Odesílatelé…", command=lambda: Identities(app, on_close=self._reload)).grid(row=3, column=2, padx=(6, 0))
        mf = ttk.Frame(rf); mf.grid(row=7, column=0, columnspan=3, sticky="w", pady=(12, 0))
        ttk.Label(mf, text="Automaticky mazat zprávy starší než").pack(side="left")
        self.months = tk.StringVar(value="0")
        ttk.Spinbox(mf, from_=0, to=240, width=5, textvariable=self.months).pack(side="left", padx=4)
        ttk.Label(mf, text="měsíců  (0 = nemazat)").pack(side="left")
        ttk.Button(mf, text="Uložit mazání", command=self._save_months).pack(side="left", padx=(10, 0))
        ttk.Label(rf, foreground="#555", wraplength=380, justify="left", text=(
            "Mazání probíhá v Gmailu při synchronizaci, nejvýš jednou denně. Zpráva se přesune do Koše "
            "(Gmail ji tam po 30 dnech smaže natrvalo) a zmizí ze všech štítků. Zprávy s hvězdičkou (⚑) se nemažou.")
            ).grid(row=8, column=0, columnspan=3, sticky="w", pady=(2, 0))
        self.preview = tk.Text(rf, height=8, wrap="word", font=("Segoe UI", 9), state="disabled", background="#f7f7f7", relief="flat")
        self.preview.grid(row=4, column=0, columnspan=3, sticky="nsew", pady=(10, 0)); rf.rowconfigure(4, weight=1)
        self.sig_cb.bind("<<ComboboxSelected>>", lambda e: self._show_preview())
        ttk.Label(rf, foreground="#555", wraplength=360, justify="left", text=(
            "Podpis, který vyberete u odesílatele, má přednost. V každé zprávě ho můžete jedním kliknutím změnit.")).grid(
            row=5, column=0, columnspan=3, sticky="w", pady=6)
        b = ttk.Frame(rf); b.grid(row=9, column=0, columnspan=3, sticky="ew", pady=4)
        ttk.Button(b, text="Uložit", command=self._save).pack(side="right")
        ttk.Button(b, text="Zkopírovat do podsložek", command=self._copy_sub).pack(side="left")
        self.raw, self.multi = None, []
        self._reload()
        if select and self.tv.exists(select):
            self.tv.selection_set(select); self.tv.see(select)

    def _close(self):
        self.destroy()
        if self.on_close:
            try: self.on_close()
            except tk.TclError: pass

    def _reload(self):
        try:
            self.ids = {"(výchozí odesílatel)": 0}
            self.ids.update({ident_label(r): r["id"] for r in identities(self.app.con)})
            self.ids_rev = {v: k for k, v in self.ids.items()}
            self.sigs = {"(bez podpisu)": 0}
            self.sigs.update({r["name"]: r["id"] for r in signatures_list(self.app.con)})
            self.sigs_rev = {v: k for k, v in self.sigs.items()}
            self.frm_cb.configure(values=list(self.ids)); self.sig_cb.configure(values=list(self.sigs))
            keep = self.tv.selection()
            self._fill()
            if keep:
                self.tv.selection_set([k for k in keep if self.tv.exists(k)])
        except tk.TclError:
            pass

    def _fill(self):
        self.tv.delete(*self.tv.get_children())
        for r in self.app.con.execute("SELECT * FROM labels ORDER BY raw<>'INBOX', name"):
            self.tv.insert("", "end", iid=r["raw"], text=sig_title(r["raw"], r["name"]),
                           values=("Ano" if r["sync"] else "Ne",
                                   self.sigs_rev.get(r["sig_id"], "–") if r["use_sig"] and r["sig_id"] else "–",
                                   self.ids_rev.get(r["identity_id"], "") if r["identity_id"] else "",
                                   f"{r['auto_months']} měs." if r["auto_months"] else "–"))

    def _show_preview(self):
        txt = signature_text(self.app.con, self.sigs.get(self.sig.get(), 0))
        self.preview.configure(state="normal"); self.preview.delete("1.0", "end")
        self.preview.insert("1.0", txt or "(bez podpisu)"); self.preview.configure(state="disabled")

    def _sel(self, _e=None):
        s = self.tv.selection()
        if not s:
            return
        r = self.app._label(s[0])
        self.multi = list(s) if len(s) > 1 else []
        self.raw = r["raw"]
        self.name.configure(foreground="")
        self.name.configure(text=(f"Vybráno složek: {len(s)} – „Uložit mazání“ nastaví jen mazání, dolní „Uložit“ jen podpis a odesílatele"
                                  if self.multi else self.tv.item(r["raw"], "text")))
        self.sync.set(bool(r["sync"]))
        self.sig.set(self.sigs_rev.get(r["sig_id"], "(bez podpisu)") if r["use_sig"] else "(bez podpisu)")
        self.frm.set(self.ids_rev.get(r["identity_id"], "(výchozí odesílatel)"))
        self.months.set(str(r["auto_months"] or 0))
        self._show_preview()

    def _write(self, sql, args, many=False):
        """Uloží i během synchronizace – počká, až synchronizace databázi uvolní (max. 60 s)."""
        con = self.app.con
        self.configure(cursor="watch"); self.update_idletasks()
        try:
            con.execute("PRAGMA busy_timeout=60000")
            (con.executemany if many else con.execute)(sql, args); con.commit(); return True
        except sqlite3.OperationalError as e:
            con.rollback()
            log_error("Uložení nastavení složky", e)
            messagebox.showwarning(APP, f"Nastavení se nepodařilo uložit:\n{e}\n\nZkuste to prosím znovu.", parent=self)
            return False
        finally:
            try: con.execute("PRAGMA busy_timeout=5000")
            except sqlite3.Error: pass
            try: self.configure(cursor="")
            except tk.TclError: pass

    def _save(self):
        if not self.raw:
            return
        sid, iid = self.sigs.get(self.sig.get(), 0), self.ids.get(self.frm.get(), 0)
        if self.multi:                     # více složek: jen podpis a odesílatel (mazání má vlastní tlačítko)
            if not messagebox.askyesno(APP, f"Nastavit tento podpis a odesílatele {len(self.multi)} složkám?", parent=self):
                return
            if self._write("UPDATE labels SET sig_id=?, use_sig=?, identity_id=? WHERE raw=?",
                           [(sid, 1 if sid else 0, iid, raw) for raw in self.multi], many=True):
                self._reload(); self.app.refresh_labels()
                self._done(f"Uloženo ✔ – podpis a odesílatel pro {len(self.multi)} složek")
            return
        mon = self._months()
        if mon is None:
            return
        if not self._confirm_months(mon, [self.raw]):
            return
        ok = self._write("UPDATE labels SET sync=?, sig_id=?, use_sig=?, identity_id=?, auto_months=?, auto_last='' WHERE raw=?",
                         (int(self.sync.get()), sid, 1 if sid else 0, iid, mon, self.raw))
        if ok:
            self._reload(); self.app.refresh_labels()
            self._done(("Uloženo ✔ – " + (f"mazání po {mon} měsících" if mon else "bez automatického mazání")))

    def _done(self, text):
        """Potvrzení uložení (až po obnovení výběru, jinak by ho text výběru přepsal)."""
        def show():
            try: self.name.configure(text=text, foreground="#1b7f2a")
            except tk.TclError: pass
        self.after(200, show)

    def _save_months(self):
        """Uloží JEN automatické mazání (podpisy a odesílatelé zůstanou beze změny)."""
        targets = list(self.tv.selection())
        if not targets:
            messagebox.showinfo(APP, "Nejdřív vlevo vyberte složku (nebo více složek).", parent=self)
            return
        mon = self._months()
        if mon is None or not self._confirm_months(mon, targets):
            return
        if self._write("UPDATE labels SET auto_months=?, auto_last='' WHERE raw=?",
                       [(mon, raw) for raw in targets], many=True):
            self._reload(); self.app.refresh_labels()
            kde = f"{len(targets)} složek" if len(targets) > 1 else "složku"
            self._done(f"Uloženo ✔ – mazání po {mon} měsících pro {kde}" if mon
                       else f"Uloženo ✔ – automatické mazání vypnuto pro {kde}")

    def _months(self):
        try:
            n = int((self.months.get() or "0").strip())
            if n < 0:
                raise ValueError
            return n
        except ValueError:
            messagebox.showwarning(APP, "Počet měsíců zadejte jako celé číslo (0 = nemazat).", parent=self)
            return None

    def _confirm_months(self, mon, targets):
        """Potvrzení jen když se mazání nově zapíná nebo zkracuje."""
        if not mon:
            return True
        old = {r["raw"]: r["auto_months"] for r in self.app.con.execute("SELECT raw, auto_months FROM labels")}
        if all(old.get(t) and old.get(t) <= mon for t in targets):
            return True
        d = months_ago(mon)
        return messagebox.askyesno(APP, (
            f"Při příští synchronizaci se v Gmailu přesunou do Koše všechny zprávy z "
            f"{'vybraných složek' if len(targets) > 1 else 'této složky'} starší než {mon} měsíců "
            f"(přijaté před {d.day}. {d.month}. {d.year}).\n\nZprávy s hvězdičkou zůstanou. "
            f"Z Koše je lze 30 dní obnovit.\n\nPokračovat?"), parent=self)

    def _copy_sub(self):
        if not self.raw:
            return
        sid, iid = self.sigs.get(self.sig.get(), 0), self.ids.get(self.frm.get(), 0)
        mon = self._months()
        if mon is None:
            return
        prefix = self.raw + "/"
        subs = [r["raw"] for r in self.app.con.execute("SELECT raw FROM labels") if r["raw"].startswith(prefix)]
        if subs and messagebox.askyesno(APP, f"Nastavit tento podpis, odesílatele a mazání ({mon} měs.) i {len(subs)} podsložkám?", parent=self) \
                and self._confirm_months(mon, subs + [self.raw]):
            if self._write("UPDATE labels SET sig_id=?, use_sig=?, identity_id=?, auto_months=?, auto_last='' WHERE raw LIKE ? OR raw=?",
                           (sid, 1 if sid else 0, iid, mon, prefix + "%", self.raw)):
                self._reload(); self.app.refresh_labels()


class Signatures(tk.Toplevel):
    """Seznam pojmenovaných podpisů."""
    def __init__(self, app, on_close=None):
        super().__init__(app)
        self.app, self.on_close, self.sid = app, on_close, None
        self.title("Podpisy")
        self.geometry("820x440")
        self.protocol("WM_DELETE_WINDOW", self._close)
        pw = ttk.PanedWindow(self, orient="horizontal"); pw.pack(fill="both", expand=True, padx=6, pady=6)
        lf = ttk.Frame(pw); pw.add(lf, weight=1)
        self.lb = tk.Listbox(lf, activestyle="none", font=("Segoe UI", 10), exportselection=False)
        self.lb.pack(fill="both", expand=True)
        self.lb.bind("<<ListboxSelect>>", self._sel)
        rf = ttk.Frame(pw, padding=(10, 0)); pw.add(rf, weight=3)
        ttk.Label(rf, text="Název podpisu (zobrazí se v nabídce):").pack(anchor="w")
        self.name = tk.StringVar(); ttk.Entry(rf, textvariable=self.name).pack(fill="x", pady=(2, 8))
        ttk.Label(rf, text="Text podpisu:").pack(anchor="w")
        self.text = tk.Text(rf, height=12, wrap="word", font=("Segoe UI", 10), undo=True); self.text.pack(fill="both", expand=True)
        b = ttk.Frame(rf); b.pack(fill="x", pady=6)
        ttk.Button(b, text="Nový podpis", command=self._new).pack(side="left")
        ttk.Button(b, text="Kopírovat", command=self._dup).pack(side="left", padx=4)
        ttk.Button(b, text="Smazat", command=self._delete).pack(side="left")
        ttk.Button(b, text="Uložit", command=self._save).pack(side="right")
        self._fill(); self._new()

    def _close(self):
        self.destroy()
        if self.on_close:
            try: self.on_close()
            except tk.TclError: pass

    def _fill(self):
        self.rows = signatures_list(self.app.con)
        self.lb.delete(0, "end")
        for r in self.rows:
            self.lb.insert("end", r["name"])

    def _new(self):
        self.sid = None; self.lb.selection_clear(0, "end")
        self.name.set(""); self.text.delete("1.0", "end")

    def _sel(self, _e=None):
        i = self.lb.curselection()
        if not i:
            return
        r = self.rows[i[0]]
        self.sid = r["id"]; self.name.set(r["name"])
        self.text.delete("1.0", "end"); self.text.insert("1.0", r["text"] or "")

    def _dup(self):
        if self.sid:
            self.sid = None; self.name.set(self.name.get() + " (kopie)"); self.lb.selection_clear(0, "end")

    def _save(self):
        name, txt = self.name.get().strip(), self.text.get("1.0", "end-1c").rstrip()
        if not name:
            messagebox.showwarning(APP, "Vyplňte název podpisu.", parent=self); return
        con = self.app.con
        if self.sid:
            con.execute("UPDATE signatures SET name=?, text=? WHERE id=?", (name, txt, self.sid))
        else:
            self.sid = con.execute("INSERT INTO signatures(name,text) VALUES(?,?)", (name, txt)).lastrowid
        con.commit()
        keep = self.sid; self._fill()
        for i, r in enumerate(self.rows):
            if r["id"] == keep:
                self.lb.selection_set(i); self.lb.see(i)

    def _delete(self):
        if self.sid and messagebox.askyesno(APP, f"Smazat podpis „{self.name.get()}“?", parent=self):
            con = self.app.con
            con.execute("DELETE FROM signatures WHERE id=?", (self.sid,))
            con.execute("UPDATE labels SET sig_id=0, use_sig=0 WHERE sig_id=?", (self.sid,))
            con.execute("UPDATE identities SET sig_id=0 WHERE sig_id=?", (self.sid,))
            con.commit(); self._fill(); self._new()


class Identities(tk.Toplevel):
    """Adresy, ze kterých lze odesílat (pole Od:)."""
    def __init__(self, app, on_close=None):
        super().__init__(app)
        self.app, self.on_close, self.iid = app, on_close, None
        self.title("Odesílatelé")
        self.geometry("900x430")
        self.protocol("WM_DELETE_WINDOW", self._close)
        pw = ttk.PanedWindow(self, orient="horizontal"); pw.pack(fill="both", expand=True, padx=6, pady=6)
        lf = ttk.Frame(pw); pw.add(lf, weight=2)
        self.tv = ttk.Treeview(lf, columns=("pres", "vych"), selectmode="browse")
        for c, t, w in (("#0", "Odesílatel", 300), ("pres", "Odesílá se přes", 150), ("vych", "Výchozí", 60)):
            self.tv.heading(c, text=t); self.tv.column(c, width=w)
        self.tv.pack(fill="both", expand=True)
        self.tv.bind("<<TreeviewSelect>>", self._sel)
        rf = ttk.Frame(pw, padding=(10, 0)); pw.add(rf, weight=3)
        rf.columnconfigure(1, weight=1)
        self.v = {k: tk.StringVar() for k in ("name", "email", "mode", "smtp_host", "smtp_port", "smtp_user", "smtp_pass")}
        self.default = tk.BooleanVar()
        ttk.Label(rf, text="Jméno (zobrazí se příjemci):").grid(row=0, column=0, sticky="w", pady=3)
        ttk.Entry(rf, textvariable=self.v["name"]).grid(row=0, column=1, sticky="ew")
        ttk.Label(rf, text="E-mail:").grid(row=1, column=0, sticky="w", pady=3)
        ttk.Entry(rf, textvariable=self.v["email"]).grid(row=1, column=1, sticky="ew")
        ttk.Radiobutton(rf, text=f"Odesílat přes hlavní účet ({app.cfg.get('email', '')})", value="gmail",
                        variable=self.v["mode"], command=self._mode).grid(row=2, column=0, columnspan=2, sticky="w", pady=(8, 0))
        ttk.Label(rf, foreground="#555", wraplength=480, justify="left", text=(
            "Adresa musí být v Gmailu přidaná v Nastavení → Účty a import → „Odesílat poštu jako“, "
            "jinak Gmail odesílatele přepíše na hlavní adresu.")).grid(row=3, column=0, columnspan=2, sticky="w", padx=(20, 0))
        ttk.Radiobutton(rf, text="Odesílat přes vlastní SMTP (např. vlastní Gmail účet s heslem pro aplikace)", value="smtp",
                        variable=self.v["mode"], command=self._mode).grid(row=4, column=0, columnspan=2, sticky="w", pady=(8, 0))
        self.smtp_w = []
        for i, (k, t) in enumerate((("smtp_host", "Server SMTP:"), ("smtp_port", "Port (465 nebo 587):"),
                                    ("smtp_user", "Přihlašovací jméno:"), ("smtp_pass", "Heslo / heslo pro aplikace:")), start=5):
            lbl = ttk.Label(rf, text=t); lbl.grid(row=i, column=0, sticky="w", padx=(20, 0), pady=2)
            e = ttk.Entry(rf, textvariable=self.v[k], show="•" if k == "smtp_pass" else ""); e.grid(row=i, column=1, sticky="ew")
            self.smtp_w += [lbl, e]
        ttk.Label(rf, text="Podpis tohoto odesílatele:").grid(row=9, column=0, sticky="w", pady=(10, 0))
        self.sigv = tk.StringVar()
        self.sig_cb = ttk.Combobox(rf, textvariable=self.sigv, state="readonly")
        self.sig_cb.grid(row=9, column=1, sticky="ew", pady=(10, 0))
        self._load_sigs()
        ttk.Checkbutton(rf, text="Výchozí odesílatel", variable=self.default).grid(row=10, column=1, sticky="w", pady=(8, 0))
        b = ttk.Frame(rf); b.grid(row=11, column=0, columnspan=2, sticky="ew", pady=10)
        ttk.Button(b, text="Podpisy…", command=lambda: Signatures(app, on_close=self._load_sigs)).pack(side="right", padx=6)
        ttk.Button(b, text="Nový", command=self._new).pack(side="left")
        ttk.Button(b, text="Smazat", command=self._delete).pack(side="left", padx=4)
        ttk.Button(b, text="Otestovat odesílání", command=self._test).pack(side="left")
        ttk.Button(b, text="Uložit", command=self._save).pack(side="right")
        self._fill(); self._new()

    def _close(self):
        self.destroy()
        if self.on_close:
            try: self.on_close()
            except tk.TclError: pass

    def _load_sigs(self):
        try:
            self.sigs = {"(bez podpisu)": 0}
            self.sigs.update({r["name"]: r["id"] for r in signatures_list(self.app.con)})
            self.sig_cb.configure(values=list(self.sigs))
            if self.sigv.get() not in self.sigs:
                self.sigv.set("(bez podpisu)")
        except tk.TclError:
            pass

    def _mode(self):
        st = "normal" if self.v["mode"].get() == "smtp" else "disabled"
        for w in self.smtp_w:
            try: w.configure(state=st)
            except tk.TclError: pass

    def _fill(self):
        self.tv.delete(*self.tv.get_children())
        for r in identities(self.app.con):
            self.tv.insert("", "end", iid=str(r["id"]), text=ident_label(r),
                           values=("hlavní účet" if r["mode"] != "smtp" else f"{r['smtp_host']}", "Ano" if r["is_default"] else ""))

    def _new(self):
        self.iid = None
        self.tv.selection_remove(self.tv.selection())
        for k, var in self.v.items():
            var.set("")
        self.v["name"].set(self.app.cfg.get("name", "")); self.v["mode"].set("gmail")
        self.v["smtp_host"].set("smtp.gmail.com"); self.v["smtp_port"].set("465")
        self.default.set(False); self.sigv.set("(bez podpisu)"); self._mode()

    def _sel(self, _e=None):
        s = self.tv.selection()
        if not s:
            return
        r = self.app.con.execute("SELECT * FROM identities WHERE id=?", (int(s[0]),)).fetchone()
        self.iid = r["id"]
        for k in self.v:
            self.v[k].set("" if r[k] is None else str(r[k]))
        self.sigv.set(next((n for n, i in self.sigs.items() if i == r["sig_id"]), "(bez podpisu)"))
        self.default.set(bool(r["is_default"])); self._mode()

    def _rec(self):
        try:
            port = int(self.v["smtp_port"].get() or 465)
        except ValueError:
            port = 465
        return {"name": self.v["name"].get().strip(), "email": self.v["email"].get().strip(),
                "mode": self.v["mode"].get() or "gmail", "smtp_host": self.v["smtp_host"].get().strip() or "smtp.gmail.com",
                "smtp_port": port, "smtp_user": self.v["smtp_user"].get().strip(),
                "smtp_pass": self.v["smtp_pass"].get().replace(" ", "") if "gmail" in self.v["smtp_host"].get() else self.v["smtp_pass"].get(),
                "is_default": int(self.default.get()), "sig_id": self.sigs.get(self.sigv.get(), 0)}

    def _save(self):
        rec = self._rec()
        if "@" not in rec["email"]:
            messagebox.showwarning(APP, "Vyplňte platný e-mail.", parent=self); return
        con, cols = self.app.con, list(rec)
        if rec["is_default"]:
            con.execute("UPDATE identities SET is_default=0")
        if self.iid:
            con.execute(f"UPDATE identities SET {','.join(c + '=?' for c in cols)} WHERE id=?", [rec[c] for c in cols] + [self.iid])
        else:
            self.iid = con.execute(f"INSERT INTO identities({','.join(cols)}) VALUES({','.join('?' * len(cols))})",
                                   [rec[c] for c in cols]).lastrowid
        con.commit()
        keep = str(self.iid); self._fill(); self.tv.selection_set(keep)

    def _delete(self):
        if not self.iid:
            return
        if self.app.con.execute("SELECT COUNT(*) FROM identities").fetchone()[0] <= 1:
            messagebox.showinfo(APP, "Aspoň jeden odesílatel musí zůstat.", parent=self); return
        if messagebox.askyesno(APP, "Smazat tohoto odesílatele?", parent=self):
            self.app.con.execute("DELETE FROM identities WHERE id=?", (self.iid,))
            self.app.con.execute("UPDATE labels SET identity_id=0 WHERE identity_id=?", (self.iid,))
            self.app.con.commit(); self._fill(); self._new()

    def _test(self):
        rec = self._rec()
        self.config(cursor="watch"); self.update()
        try:
            s = _smtp_connect(self.app.cfg, rec); s.quit()
            extra = "" if rec["mode"] == "smtp" else ("\n\nPozor: adresa musí být v Gmailu v „Odesílat poštu jako“, "
                                                      "jinak se odešle jako " + self.app.cfg.get("email", "") + ".")
            messagebox.showinfo(APP, "Přihlášení k odesílání funguje." + extra, parent=self)
        except Exception as e:
            messagebox.showerror(APP, f"Přihlášení se nezdařilo:\n{e}", parent=self)
        finally:
            self.config(cursor="")


class AddressComplete:
    """Našeptávač adres pod polem Komu / Kopie / Skrytá kopie."""
    def __init__(self, win, entry, var, app):
        self.win, self.e, self.var, self.app = win, entry, var, app
        self.pop = self.lb = None; self.items = []
        entry.bind("<KeyRelease>", self._key, add="+")
        entry.bind("<Down>", lambda ev: self._move(1)); entry.bind("<Up>", lambda ev: self._move(-1))
        entry.bind("<Return>", self._accept_key); entry.bind("<Tab>", self._accept_key)
        entry.bind("<Escape>", lambda ev: self._close()); entry.bind("<FocusOut>", lambda ev: self.win.after(250, self._close_if_unfocused))

    def _current(self):
        txt = self.var.get()
        pos = self.e.index("insert")
        start = txt.rfind(",", 0, pos) + 1
        return txt[start:pos].strip(), start, pos

    def _key(self, ev):
        if ev.keysym in ("Down", "Up", "Return", "Tab", "Escape"):
            return
        word, _s, _p = self._current()
        if len(word) < 2:
            self._close(); return
        w = word.lower()
        hits = [(n, a) for n, a, _c in self.app.address_book() if w in a or w in n.lower()]
        hits.sort(key=lambda x: 0 if (x[1].startswith(w) or x[0].lower().startswith(w)) else 1)
        self.items = hits[:10]
        if not self.items:
            self._close(); return
        if self.pop is None:
            self.pop = tk.Toplevel(self.win); self.pop.overrideredirect(True); self.pop.attributes("-topmost", True)
            self.lb = tk.Listbox(self.pop, font=("Segoe UI", 10), activestyle="none", height=10, exportselection=False)
            self.lb.pack(fill="both", expand=True)
            self.lb.bind("<Button-1>", lambda ev: (self._accept(self.lb.nearest(ev.y)), "break")[1])
            self.lb.bind("<Motion>", lambda ev: self._hover(self.lb.nearest(ev.y)))
        self.lb.delete(0, "end")
        for n, a in self.items:
            self.lb.insert("end", f"{n} <{a}>" if n else a)
        self.lb.configure(height=len(self.items)); self.lb.selection_set(0)
        x, y = self.e.winfo_rootx(), self.e.winfo_rooty() + self.e.winfo_height()
        self.pop.geometry(f"{max(360, self.e.winfo_width())}x{len(self.items) * 21 + 6}+{x}+{y}")

    def _move(self, d):
        if not self.pop:
            return
        i = (self.lb.curselection() or (0,))[0]
        i = max(0, min(len(self.items) - 1, i + d))
        self.lb.selection_clear(0, "end"); self.lb.selection_set(i); self.lb.see(i)
        return "break"

    def _accept_key(self, ev):
        if self.pop:
            self._accept(); return "break"

    def _hover(self, index):
        if self.lb is not None and 0 <= index < len(self.items):
            self.lb.selection_clear(0, "end"); self.lb.selection_set(index)

    def _close_if_unfocused(self):
        if self.pop is None:
            return
        try:
            focused = self.win.focus_get()
        except (KeyError, tk.TclError):
            focused = None
        if focused in (self.e, self.lb, self.pop):
            return
        self._close()

    def _accept(self, index=None):
        if not self.pop:
            return
        i = index if index is not None and 0 <= index < len(self.items) else (self.lb.curselection() or (0,))[0]
        n, a = self.items[i]
        txt = self.var.get()
        _w, start, pos = self._current()
        rest = txt[pos:]
        rest = rest[rest.find(",") + 1:] if "," in rest else ""
        chosen = display_addr(n, a)
        new = (txt[:start].rstrip() + (" " if start else "") + chosen + ", " + rest.lstrip()).lstrip(", ")
        self.var.set(new)
        self.e.icursor(len(txt[:start].rstrip()) + (1 if start else 0) + len(chosen) + 2)
        self._close(); self.e.focus_set()

    def _close(self):
        if self.pop is not None:
            try: self.pop.destroy()
            except tk.TclError: pass
        self.pop = self.lb = None


class MessageWindow(tk.Toplevel):
    """Zpráva v samostatném okně."""
    def __init__(self, app, r):
        super().__init__(app)
        self.app, self.r = app, r
        self.title(r["subject"] or "(bez předmětu)")
        self.geometry("900x700")
        bar = ttk.Frame(self, padding=6); bar.pack(fill="x")
        for key, txt, cmd in (("reply", "Odpovědět", lambda: self._do(lambda: app.reply(False))),
                              ("replyall", "Všem", lambda: self._do(lambda: app.reply(True))),
                              ("forward", "Přeposlat", lambda: self._do(app.forward)),
                              ("alarm", "Připomenout", lambda: self._do(app.new_reminder)),
                              ("print", "Tisk", lambda: app.print_messages([self.r])),
                              ("trash", "Smazat", self._delete)):
            ttk.Button(bar, image=app.img[key], text=txt, compound="top", style="Tool.TButton", width=10,
                       command=cmd).pack(side="left", padx=1)
        if has_html(r["raw"] or b""):
            ttk.Button(bar, text="🌐 Zobrazit v prohlížeči", command=lambda: app.open_in_browser(self.r)).pack(side="left", padx=10)
        if parse_invitation(bytes(r["raw"] or b"")):
            ttk.Button(bar, text="📅 Přidat do kalendáře", style="Accent.TButton",
                       command=lambda: app.add_to_calendar(self.r)).pack(side="left", padx=4)
        if is_foreign(r["body"]) or r["translation"]:
            ttk.Button(bar, text="🌐 Přeložit do češtiny", command=self._translate).pack(side="left", padx=4)
        h = f"Od: {r['sender']}\nKomu: {r['recipients']}" + (f"\nKopie: {r['cc']}" if r["cc"] else "") + \
            f"\nPředmět: {r['subject']}\nDatum: {r['date']}"
        colors = getattr(app, "theme_colors", THEMES["light"])
        header_box = AddressText(self, app, background=colors.get("card", "#f8fafc"), foreground=colors.get("fg", "#000000"),
                                 font=("Segoe UI", 10), selectbackground=colors.get("accent", "#2563eb"),
                                 selectforeground="#ffffff", padx=10, pady=6)
        header_box.set(h)
        header_box.pack(fill="x")
        atts = json.loads(r["attachments"] or "[]")
        if atts:
            af = ttk.Frame(self, padding=(10, 4)); af.pack(fill="x")
            ttk.Button(af, text="💾 Uložit přílohy…", style="Accent.TButton",
                       command=lambda: app.save_attachments(self.r)).pack(side="left", padx=(0, 8))
            open_frame = ttk.Frame(af); open_frame.pack(side="left")
            fill_open_buttons(open_frame, atts, lambda index: app.open_attachment(index, self.r))
            if len(atts) > 3:
                ttk.Label(af, text=f"+ další {len(atts) - 3}", foreground="#555").pack(side="left", padx=4)
        tf = ttk.Frame(self, padding=6); tf.pack(fill="both", expand=True)
        self.text = tk.Text(tf, wrap="word", font=("Segoe UI", 10), relief="flat", padx=10, pady=8)
        sb = ttk.Scrollbar(tf, command=self.text.yview); self.text.configure(yscrollcommand=sb.set)
        self.text.pack(side="left", fill="both", expand=True); sb.pack(side="right", fill="y")
        self.text.insert("1.0", r["body"] or "")
        self.text.tag_configure("link", foreground="#1a5fb4", underline=True)
        self.links = {}
        body = self.text.get("1.0", "end-1c")
        for n, m in enumerate(URL_RE.finditer(body)):
            url = m.group(0).rstrip(".,;:!?")
            a, b = f"1.0+{m.start()}c", f"1.0+{m.start() + len(url)}c"
            self.text.tag_add("link", a, b); self.text.tag_add(f"u{n}", a, b)
            self.links[f"u{n}"] = url if not url.lower().startswith("www.") else "http://" + url
        self.text.tag_bind("link", "<Enter>", lambda e: self.text.config(cursor="hand2"))
        self.text.tag_bind("link", "<Leave>", lambda e: self.text.config(cursor=""))
        self.text.tag_bind("link", "<Button-1>", self._click)
        self.text.configure(state="disabled")
        self.bind("<Escape>", lambda e: self.destroy())

    def _translate(self):
        r = self.app.con.execute("SELECT * FROM messages WHERE id=?", (self.r["id"],)).fetchone()
        key = self.app.cfg.get("mistral_key", "").strip()
        if r["translation"]:
            self._set_text("🌐 PŘEKLAD DO ČEŠTINY\n\n" + r["translation"]); return
        if not key:
            import webbrowser
            webbrowser.open(google_translate_url(r["body"])); return
        self._set_text("Překládám…")
        def work():
            try:
                tr = translate_mistral(r["body"], key)
                c = db(); c.execute("UPDATE messages SET translation=? WHERE id=?", (tr, r["id"])); c.commit(); c.close()
                self.after(0, lambda: self._set_text("🌐 PŘEKLAD DO ČEŠTINY\n\n" + tr))
            except Exception as e:
                msg = f"Překlad se nepodařil: {e}"
                self.after(0, lambda: self._set_text(msg + "\n\n" + (r["body"] or "")))
        threading.Thread(target=work, daemon=True).start()

    def _set_text(self, t):
        try:
            self.text.configure(state="normal"); self.text.delete("1.0", "end")
            self.text.insert("1.0", t); self.text.configure(state="disabled")
        except tk.TclError:
            pass

    def _click(self, e):
        for t in self.text.tag_names(f"@{e.x},{e.y}"):
            if t in self.links:
                self.app.open_link(self.links[t], parent=self); break
        return "break"

    def _do(self, fn):
        self.app.current_msg = self.r
        fn()

    def _delete(self):
        iid = f"m{self.r['id']}"
        if self.app.tree_m.exists(iid):
            self.app.tree_m.selection_set(iid)
            self.app.delete_selected()
        self.destroy()


def parse_when(d, t):
    return datetime.datetime.strptime(f"{d.strip()} {t.strip()}", "%d.%m.%Y %H:%M").timestamp()


class Reminder(tk.Toplevel):
    """Nová nebo upravovaná připomínka."""
    def __init__(self, app, text="", msg_id=0, rid=None):
        super().__init__(app)
        self.app, self.msg_id, self.rid = app, msg_id, rid
        self.title("⏰ Připomínka"); self.resizable(False, False)
        when = datetime.datetime.now() + datetime.timedelta(hours=1)
        sound = True
        if rid:
            r = app.con.execute("SELECT * FROM reminders WHERE id=?", (rid,)).fetchone()
            text, self.msg_id, sound = r["text"], r["msg_id"], bool(r["sound"])
            when = datetime.datetime.fromtimestamp(r["due"])
        f = ttk.Frame(self, padding=12); f.pack(fill="both")
        ttk.Label(f, text="Připomenout:").grid(row=0, column=0, sticky="w")
        self.text = tk.StringVar(value=text)
        e = ttk.Entry(f, textvariable=self.text, width=56); e.grid(row=0, column=1, columnspan=4, sticky="ew", pady=4)
        ttk.Label(f, text="Datum:").grid(row=1, column=0, sticky="w")
        date_row = ttk.Frame(f); date_row.grid(row=1, column=1, sticky="w")
        self.d = tk.StringVar(value=when.strftime("%d.%m.%Y"))
        date_entry = ttk.Entry(date_row, textvariable=self.d, width=12); date_entry.pack(side="left")
        ttk.Button(date_row, text="📅", width=3, command=lambda: DatePicker(self, date_entry, self.d)).pack(side="left", padx=(2, 0))
        date_entry.bind("<Button-1>", lambda event: self.after(10, lambda: DatePicker(self, date_entry, self.d)))
        date_entry.bind("<MouseWheel>", lambda event: self._shift_date(1 if event.delta > 0 else -1))
        date_entry.bind("<Up>", lambda event: (self._shift_date(1), "break")[1])
        date_entry.bind("<Down>", lambda event: (self._shift_date(-1), "break")[1])
        ttk.Label(f, text="Čas:").grid(row=1, column=2, sticky="e", padx=(10, 2))
        time_row = ttk.Frame(f); time_row.grid(row=1, column=3, sticky="w")
        self.t = tk.StringVar(value=when.strftime("%H:%M"))
        time_entry = ttk.Entry(time_row, textvariable=self.t, width=7); time_entry.pack(side="left")
        ttk.Button(time_row, text="🕒", width=3, command=lambda: TimePicker(self, time_entry, self.t)).pack(side="left", padx=(2, 0))
        time_entry.bind("<Button-1>", lambda event: self.after(10, lambda: TimePicker(self, time_entry, self.t)))
        time_entry.bind("<MouseWheel>", lambda event: self._shift_time(5 if event.delta > 0 else -5))
        time_entry.bind("<Up>", lambda event: (self._shift_time(5), "break")[1])
        time_entry.bind("<Down>", lambda event: (self._shift_time(-5), "break")[1])
        ttk.Label(f, foreground="#777", text="klikněte do data nebo času, nebo použijte kolečko myši").grid(
            row=1, column=4, sticky="w", padx=(10, 0))
        q = ttk.Frame(f); q.grid(row=2, column=0, columnspan=5, sticky="w", pady=8)
        for lbl, delta in (("+15 min", 15), ("+30 min", 30), ("+1 hod", 60), ("+2 hod", 120)):
            ttk.Button(q, text=lbl, command=lambda m=delta: self._set(datetime.datetime.now() + datetime.timedelta(minutes=m))).pack(side="left", padx=2)
        ttk.Button(q, text="Dnes 16:00", command=lambda: self._set(datetime.datetime.now().replace(hour=16, minute=0))).pack(side="left", padx=2)
        ttk.Button(q, text="Zítra 8:00", command=lambda: self._set((datetime.datetime.now() + datetime.timedelta(days=1)).replace(hour=8, minute=0))).pack(side="left", padx=2)
        self.sound = tk.BooleanVar(value=sound)
        ttk.Checkbutton(f, text="Se zvukem budíku", variable=self.sound).grid(row=3, column=0, columnspan=3, sticky="w")
        if self.msg_id:
            ttk.Label(f, text="✉ Připomínka je propojená s vybranou zprávou.", foreground="#555").grid(row=4, column=0, columnspan=5, sticky="w", pady=(4, 0))
        b = ttk.Frame(f); b.grid(row=5, column=0, columnspan=5, sticky="e", pady=(10, 0))
        ttk.Button(b, text="Zrušit", command=self.destroy).pack(side="right")
        ttk.Button(b, text="Uložit připomínku", command=self._save).pack(side="right", padx=6)
        e.focus_set(); self.bind("<Return>", lambda ev: self._save())

    def _set(self, dt):
        self.d.set(dt.strftime("%d.%m.%Y")); self.t.set(dt.strftime("%H:%M"))

    def _current(self):
        try:
            return datetime.datetime.fromtimestamp(parse_when(self.d.get(), self.t.get()))
        except (ValueError, OSError):
            return datetime.datetime.now().replace(second=0, microsecond=0)

    def _shift_date(self, days):
        self._set(self._current() + datetime.timedelta(days=days))

    def _shift_time(self, minutes):
        moment = self._current()
        moment = moment.replace(minute=(moment.minute // 5) * 5) + datetime.timedelta(minutes=minutes)
        self._set(moment)

    def _save(self):
        try:
            due = parse_when(self.d.get(), self.t.get())
        except ValueError:
            messagebox.showwarning(APP, "Zadejte datum jako 18.11.2026 a čas jako 14:30.", parent=self); return
        txt = self.text.get().strip() or "Připomínka"
        con = self.app.con
        if self.rid:
            con.execute("UPDATE reminders SET due=?, text=?, sound=?, done=0 WHERE id=?", (due, txt, int(self.sound.get()), self.rid))
        else:
            con.execute("INSERT INTO reminders(due,text,msg_id,sound,created) VALUES(?,?,?,?,?)",
                        (due, txt, self.msg_id or 0, int(self.sound.get()), f"{datetime.datetime.now():%d.%m.%Y %H:%M}"))
        con.commit()
        when = datetime.datetime.fromtimestamp(due).strftime("%d.%m.%Y v %H:%M")
        self.app.status.set(f"⏰ Připomínka nastavena na {when}: {txt}")
        self.destroy()


CZ_MONTHS = ("leden", "únor", "březen", "duben", "květen", "červen", "červenec", "srpen", "září", "říjen", "listopad", "prosinec")


class _PickerPopup(tk.Toplevel):
    """Společný základ: malé okénko pod políčkem, zavře se kliknutím mimo nebo Esc."""
    def __init__(self, owner, anchor_widget):
        previous = getattr(owner, "_open_picker", None)
        if previous is not None:
            try:
                previous.destroy()
            except tk.TclError:
                pass
        super().__init__(owner)
        owner._open_picker = self
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        self.frame = tk.Frame(self, background="#ffffff", highlightthickness=1, highlightbackground="#9aa3af")
        self.frame.pack(fill="both", expand=True)
        self.bind("<Escape>", lambda event: self.destroy())
        self.bind("<FocusOut>", lambda event: self.after(150, self._close_if_unfocused))
        self._anchor = anchor_widget

    def place_below(self):
        self.update_idletasks()
        x = self._anchor.winfo_rootx()
        y = self._anchor.winfo_rooty() + self._anchor.winfo_height() + 2
        self.geometry(f"+{x}+{y}")
        self.focus_force()

    def _close_if_unfocused(self):
        try:
            focused = self.focus_get()
            if focused is None or not str(focused).startswith(str(self)):
                self.destroy()
        except (KeyError, tk.TclError):
            pass


class DatePicker(_PickerPopup):
    """Kalendář: ◀ ▶ měsíc, kliknutí na den vybere datum."""
    def __init__(self, owner, anchor_widget, variable):
        super().__init__(owner, anchor_widget)
        self.variable = variable
        try:
            self.selected = datetime.datetime.strptime(variable.get().strip(), "%d.%m.%Y").date()
        except ValueError:
            self.selected = datetime.date.today()
        self.month = self.selected.replace(day=1)
        self._draw()
        self.place_below()

    def _draw(self):
        for child in self.frame.winfo_children():
            child.destroy()
        head = tk.Frame(self.frame, background="#ffffff"); head.grid(row=0, column=0, columnspan=7, sticky="ew", pady=(4, 2))
        tk.Button(head, text="◀", relief="flat", background="#ffffff", command=lambda: self._move(-1)).pack(side="left", padx=4)
        tk.Label(head, text=f"{CZ_MONTHS[self.month.month - 1]} {self.month.year}", background="#ffffff",
                 font=("Segoe UI", 10, "bold")).pack(side="left", expand=True)
        tk.Button(head, text="▶", relief="flat", background="#ffffff", command=lambda: self._move(1)).pack(side="right", padx=4)
        for column, day_name in enumerate(("Po", "Út", "St", "Čt", "Pá", "So", "Ne")):
            tk.Label(self.frame, text=day_name, background="#ffffff", foreground="#6b7280",
                     font=("Segoe UI", 9)).grid(row=1, column=column, padx=1)
        today = datetime.date.today()
        first_column = self.month.weekday()
        next_month = (self.month.replace(day=28) + datetime.timedelta(days=4)).replace(day=1)
        days_in_month = (next_month - self.month).days
        for day in range(1, days_in_month + 1):
            date = self.month.replace(day=day)
            position = first_column + day - 1
            is_selected, is_today = date == self.selected, date == today
            background = "#2563eb" if is_selected else ("#dbeafe" if is_today else "#ffffff")
            foreground = "#ffffff" if is_selected else ("#b91c1c" if position % 7 >= 5 else "#111827")
            tk.Button(self.frame, text=str(day), width=3, relief="flat", background=background, foreground=foreground,
                      activebackground="#bfdbfe", font=("Segoe UI", 10, "bold" if is_today or is_selected else "normal"),
                      command=lambda chosen=date: self._pick(chosen)).grid(row=2 + position // 7, column=position % 7, padx=1, pady=1)
        tk.Button(self.frame, text="Dnes", relief="flat", background="#f3f4f6",
                  command=lambda: self._pick(today)).grid(row=9, column=0, columnspan=7, sticky="ew", padx=4, pady=(2, 4))

    def _move(self, months):
        index = self.month.year * 12 + self.month.month - 1 + months
        self.month = datetime.date(index // 12, index % 12 + 1, 1)
        self._draw()
        self.focus_force()

    def _pick(self, date):
        self.variable.set(date.strftime("%d.%m.%Y"))
        self.destroy()


class TimePicker(_PickerPopup):
    """Čas kliknutím: nahoře hodina, dole minuty."""
    def __init__(self, owner, anchor_widget, variable):
        super().__init__(owner, anchor_widget)
        self.variable = variable
        try:
            current = datetime.datetime.strptime(variable.get().strip(), "%H:%M")
            self.hour, self.minute = current.hour, current.minute
        except ValueError:
            self.hour, self.minute = 8, 0
        self._draw()
        self.place_below()

    def _draw(self):
        for child in self.frame.winfo_children():
            child.destroy()
        tk.Label(self.frame, text="Hodina", background="#ffffff", foreground="#6b7280").grid(row=0, column=0, columnspan=6, pady=(4, 0))
        for hour in range(24):
            selected = hour == self.hour
            tk.Button(self.frame, text=f"{hour:02d}", width=3, relief="flat",
                      background="#2563eb" if selected else ("#ffffff" if 7 <= hour <= 19 else "#f3f4f6"),
                      foreground="#ffffff" if selected else "#111827",
                      command=lambda chosen=hour: self._pick_hour(chosen)).grid(row=1 + hour // 6, column=hour % 6, padx=1, pady=1)
        tk.Label(self.frame, text="Minuty", background="#ffffff", foreground="#6b7280").grid(row=5, column=0, columnspan=6, pady=(6, 0))
        for index, minute in enumerate(range(0, 60, 5)):
            selected = minute == self.minute
            tk.Button(self.frame, text=f":{minute:02d}", width=3, relief="flat",
                      background="#2563eb" if selected else "#ffffff", foreground="#ffffff" if selected else "#111827",
                      command=lambda chosen=minute: self._pick_minute(chosen)).grid(row=6 + index // 6, column=index % 6, padx=1, pady=1)
        tk.Button(self.frame, text="Hotovo", relief="flat", background="#f3f4f6", command=self.destroy).grid(
            row=8, column=0, columnspan=6, sticky="ew", padx=4, pady=(4, 4))

    def _pick_hour(self, hour):
        self.hour = hour
        self.variable.set(f"{self.hour:02d}:{self.minute:02d}")
        self._draw()
        self.focus_force()

    def _pick_minute(self, minute):
        self.minute = minute
        self.variable.set(f"{self.hour:02d}:{self.minute:02d}")
        self.destroy()


class AlarmWindow(tk.Toplevel):
    """Výrazné okno budíku nad všemi okny + zvuk."""
    def __init__(self, app, r):
        super().__init__(app)
        self.app, self.rid, self.msg_id = app, r["id"], r["msg_id"]
        self.title("⏰ Připomínka – Gmail Offline")
        self.attributes("-topmost", True)
        self.configure(bg="#fff4d6")
        self.protocol("WM_DELETE_WINDOW", lambda: self._snooze(10))
        due = datetime.datetime.fromtimestamp(r["due"]).strftime("%d.%m.%Y %H:%M")
        tk.Label(self, text="⏰", font=("Segoe UI Emoji", 40), bg="#fff4d6").pack(pady=(14, 0))
        tk.Label(self, text=r["text"], font=("Segoe UI", 15, "bold"), bg="#fff4d6", wraplength=520, justify="center").pack(padx=24, pady=6)
        tk.Label(self, text=f"Naplánováno na {due}", font=("Segoe UI", 10), bg="#fff4d6", fg="#666").pack()
        b = tk.Frame(self, bg="#fff4d6"); b.pack(pady=16, padx=16)
        ttk.Button(b, text="✔ Hotovo", command=self._done).pack(side="left", padx=4)
        ttk.Button(b, text="Odložit 10 min", command=lambda: self._snooze(10)).pack(side="left", padx=4)
        ttk.Button(b, text="Odložit 1 hod", command=lambda: self._snooze(60)).pack(side="left", padx=4)
        if self.msg_id:
            ttk.Button(b, text="Otevřít zprávu", command=self._open_msg).pack(side="left", padx=4)
        self.update_idletasks()
        w, h = max(560, self.winfo_reqwidth()), self.winfo_reqheight()
        x = app.winfo_rootx() + (app.winfo_width() - w) // 2 if app.state() != "withdrawn" else (self.winfo_screenwidth() - w) // 2
        y = app.winfo_rooty() + 120 if app.state() != "withdrawn" else (self.winfo_screenheight() - h) // 3
        self.geometry(f"{w}x{h}+{max(0, x)}+{max(0, y)}")
        self.lift(); self.focus_force()
        flash_window(app._hwnd(), 10)
        try:
            if app.tray:
                app.tray.notify(r["text"][:200], "⏰ Připomínka")
        except Exception:
            pass
        self._sound_on = bool(r["sound"])
        self._play()

    def _play(self):
        if not self._sound_on:
            return
        try:
            import winsound
            alarm = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Media", "Alarm01.wav")
            if os.path.exists(alarm):
                winsound.PlaySound(alarm, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
            else:
                winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS | winsound.SND_ASYNC)
                self.after(2500, self._play)
        except Exception:
            try: self.bell()
            except tk.TclError: pass
        self.after(120000, self._stop)          # zvuk nejdéle 2 minuty

    def _stop(self):
        self._sound_on = False
        try:
            import winsound
            winsound.PlaySound(None, 0)
        except Exception:
            pass

    def _close(self):
        self._stop()
        self.app._alarms_open.pop(self.rid, None)
        self.destroy()

    def _done(self):
        self.app.con.execute("UPDATE reminders SET done=1 WHERE id=?", (self.rid,)); self.app.con.commit()
        self._close()

    def _snooze(self, minutes):
        self.app.con.execute("UPDATE reminders SET due=? WHERE id=?", (time.time() + minutes * 60, self.rid)); self.app.con.commit()
        self.app.status.set(f"⏰ Připomínka odložena o {minutes} min")
        self._close()

    def _open_msg(self):
        r = self.app.con.execute("SELECT label FROM messages WHERE id=?", (self.msg_id,)).fetchone()
        self._done()
        if r:
            self.app.deiconify(); self.app.lift()
            if self.app.tree_l.exists(r["label"]):
                self.app.tree_l.selection_set(r["label"]); self.app.tree_l.see(r["label"])
                self.app.current = r["label"]; self.app.refresh_list()
            iid = f"m{self.msg_id}"
            if self.app.tree_m.exists(iid):
                self.app.tree_m.selection_set(iid); self.app.tree_m.see(iid)


class ReminderList(tk.Toplevel):
    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.title("⏰ Připomínky"); self.geometry("720x380")
        self.tv = ttk.Treeview(self, columns=("kdy", "stav"), selectmode="browse")
        for c, t, w in (("#0", "Připomínka", 430), ("kdy", "Kdy", 140), ("stav", "Stav", 90)):
            self.tv.heading(c, text=t); self.tv.column(c, width=w)
        self.tv.pack(fill="both", expand=True, padx=6, pady=6)
        self.tv.bind("<Double-1>", lambda e: self._edit())
        b = ttk.Frame(self, padding=6); b.pack(fill="x")
        ttk.Button(b, text="Nová…", command=lambda: (Reminder(app), self.after(500, self._wait))).pack(side="left")
        ttk.Button(b, text="Upravit…", command=self._edit).pack(side="left", padx=4)
        ttk.Button(b, text="Smazat", command=self._delete).pack(side="left")
        ttk.Button(b, text="Smazat hotové", command=self._clear_done).pack(side="right")
        self._fill()

    def _wait(self):
        if self.winfo_exists():
            self._fill(); self.after(2000, self._wait)

    def _fill(self):
        sel = self.tv.selection()
        self.tv.delete(*self.tv.get_children())
        for r in self.app.con.execute("SELECT * FROM reminders ORDER BY done, due"):
            when = datetime.datetime.fromtimestamp(r["due"]).strftime("%d.%m.%Y %H:%M")
            stav = "hotovo" if r["done"] else ("probíhá" if r["due"] <= time.time() else "čeká")
            self.tv.insert("", "end", iid=str(r["id"]), text=("✉ " if r["msg_id"] else "") + r["text"], values=(when, stav))
        if sel and self.tv.exists(sel[0]):
            self.tv.selection_set(sel[0])

    def _edit(self):
        s = self.tv.selection()
        if s:
            Reminder(self.app, rid=int(s[0])); self.after(500, self._wait)

    def _delete(self):
        s = self.tv.selection()
        if s and messagebox.askyesno(APP, "Smazat připomínku?", parent=self):
            self.app.con.execute("DELETE FROM reminders WHERE id=?", (int(s[0]),)); self.app.con.commit(); self._fill()

    def _clear_done(self):
        self.app.con.execute("DELETE FROM reminders WHERE done=1"); self.app.con.commit(); self._fill()


if __name__ == "__main__":
    mailto = next((a for a in sys.argv[1:] if a.lower().startswith("mailto:")), None)
    attach_paths = sys.argv[sys.argv.index("--attach") + 1:] if "--attach" in sys.argv else []
    if "--profile" in attach_paths:
        del attach_paths[attach_paths.index("--profile"):attach_paths.index("--profile") + 2]
    if mailto and pass_to_running(mailto):
        sys.exit(0)                          # odkaz převzalo už běžící okno
    if attach_paths and hand_over_attachments(attach_paths):
        sys.exit(0)                          # soubory převzalo už běžící okno
    if PROFILE and os.name == "nt":              # vlastní tlačítko na hlavním panelu (jinak by se okna účtů slila do jednoho)
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(profile_app_id(PROFILE))
        except Exception:
            pass
    try:
        app = App()
        if mailto:
            app.after(800, lambda: app.open_mailto(mailto))
        if attach_paths:
            app.after(900, lambda: app.open_attach(attach_paths))
        app.mainloop()
    except Exception:
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(os.path.join(DATA_DIR, "chyba.log"), "a", encoding="utf-8") as f:
            f.write(f"\n--- {datetime.datetime.now()}\n{traceback.format_exc()}")
        raise
