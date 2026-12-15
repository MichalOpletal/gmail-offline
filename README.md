# Gmail Offline

Jednoduchý poštovní program pro Windows pro **jeden účet Gmail**. Poštu si stáhne do počítače, takže ji lze číst i bez připojení, a novou zprávu ukáže během několika sekund.

Program vznikl na zadání Michala Opletala. **Veškerý kód vytvořila AI Claude od společnosti Anthropic.** Je volně šiřitelný pod licencí MIT – můžete si ho upravit pro vlastní potřebu.

> **Bez záruky.** Program používáte na vlastní odpovědnost. Autor neposkytuje podporu a neručí za ztrátu dat.

## Co umí

- čtení pošty bez připojení, složky podle štítků Gmailu, hledání
- hlídání nové pošty ve všech štítcích (zpráva se objeví do pár sekund)
- psaní a odesílání zpráv, koncepty, podpisy, více odesílatelů
- přílohy: otevření, uložení více příloh najednou, přetažení myší
- filtry, připomínky, tisk zpráv, přidání pozvánky do Google Kalendáře
- automatické ukládání příchozích faktur do složky (lze vypnout v Nastavení)
- automatické mazání starých zpráv podle složky (ve výchozím stavu vypnuto)
- překlad zpráv přes Mistral (nepovinné, vlastní API klíč)
- odeslání souboru pravým tlačítkem z Průzkumníka
- hromadná zpráva: adresy a oslovení z Excelu (xlsx, csv, schránka) nebo ručně, každý příjemce dostane vlastní e-mail
- další účet Gmail v samostatném okně s vlastní barevnou ikonou (Účet → Další účet v novém okně…)
- po zavření okna může zůstat na hlavním panelu ikona s počtem nepřečtených

## Co potřebujete

- Windows 10 nebo 11
- Python 3.10 nebo novější (instalátor ho umí doinstalovat)
- účet Gmail se zapnutým dvoufázovým ověřením a **heslo pro aplikace**

## Instalace

1. Stáhněte ZIP z části **Releases** a rozbalte ho.
2. Dvakrát klikněte na **Instalovat.bat** a počkejte na nápis HOTOVO.
3. Spusťte Gmail Offline z plochy, otevřete **Nastavení** a vyplňte e-mail a heslo pro aplikace.

Návod na vytvoření hesla pro aplikace je přímo v programu (Nastavení → „Jak vytvořit heslo“). Podrobný návod k programu je v souboru `ČTI_MĚ.txt`.

## Kde jsou data

Pošta, nastavení a heslo jsou jen ve vašem počítači ve složce `%APPDATA%\GmailOffline`. Nikam jinam se neodesílají. Tuto složku ani zálohu programu nikomu neposílejte – obsahuje heslo.

## Úpravy

Celý program je jeden soubor `gmail_klient_vNN.py` (Python + Tkinter, bez dalších knihoven). Přehled změn po verzích je na jeho začátku.

## English summary

Offline desktop client for a single Gmail account (Windows, Python/Tkinter, IMAP with an app password). The interface is in Czech. Created at the request of Michal Opletal; all code was written by Claude, an AI by Anthropic. MIT licensed, provided as is, without warranty or support.
