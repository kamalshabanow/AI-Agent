"""MOCK "brain": pre-written decisions instead of a real LLM call.

Used when there is no API key (or with --mock), so the live demo always works.
Only the brain is fake: the loop and all tools run for real and really
write the Excel file, the drafts and the calendar.
"""
import itertools
import json
import time
from types import SimpleNamespace

ME = "Xəzər Ofis Təchizatı"
_ids = itertools.count(1)


# The helpers build items shaped like OpenAI Responses API output items
def think(text):
    return SimpleNamespace(type="message", content=[SimpleNamespace(type="output_text", text=text)])


def tool(name, **args):
    return SimpleNamespace(type="function_call", call_id=f"mock_{next(_ids)}", name=name,
                           arguments=json.dumps(args, ensure_ascii=False))


def row(date, sender, category, priority, summary, action):
    return tool("save_to_sheet", row=dict(date=date, sender=sender, category=category,
                                          priority=priority, summary=summary, action=action))


def reply(email_id, greeting, body):
    return tool("draft_reply", id=email_id, text=f"{greeting},\n\n{body}\n\nHörmətlə,\n{ME}")


# Each item = one model answer (one turn of the loop)
SCRIPT = [
    [think("Tapşırıq: bütün gələnlər qutusunu emal etmək. Əvvəlcə məktubların siyahısına baxıram."),
     tool("list_emails")],

    # --- Email 1: customer order
    [think("8 məktub var. #1-dən başlayıram: mövzuya görə müştəri sifarişidir."),
     tool("read_email", id=1)],
    [think("Yeni müştəri 40 stul istəyir: satış imkanı, prioritet yüksək. Cədvələ yazıram və cavab qaralaması hazırlayıram."),
     row("2026-12-14 08:42", "Nigar Məmmədova (Laman Mebel MMC)", "Sifariş", "Yüksək",
         "40 ədəd \"Ergo Plus\" ofis stulu üçün qiymət və çatdırılma müddəti soruşulur.",
         "Anbar qalığını yoxlamaq, qiymət təklifi göndərmək."),
     reply(1, "Hörmətli Nigar xanım",
           "Sorğunuz üçün təşəkkür edirik. 40 ədəd \"Ergo Plus\" stulu üçün qiymət təklifini və "
           "çatdırılma müddətini satış meneceri bu gün sizə göndərəcək.")],

    # --- Email 2: meeting request
    [think("#2 görüş təklifinə oxşayır, oxuyuram."),
     tool("read_email", id=2)],
    [think("Görüş: 18 dekabr, 15:00. Təqvimə əlavə edirəm, cədvələ yazıram və təsdiq qaralaması hazırlayıram."),
     row("2026-12-14 09:05", "Rəşad Əliyev (TechPark)", "Görüş", "Orta",
         "Uzunmüddətli əməkdaşlığı müzakirə etmək üçün 18 dekabr 15:00-da görüş təklif olunur.",
         "Görüşü təsdiqləmək, formatı (ofis/onlayn) seçmək."),
     tool("create_calendar_event", title="TechPark ilə görüş (Rəşad Əliyev)", date="2026-12-18", time="15:00"),
     reply(2, "Hörmətli Rəşad bəy",
           "Təklifiniz üçün təşəkkür edirik. 18 dekabr, saat 15:00 bizə uyğundur. "
           "Görüşün formatını (ofis və ya onlayn) sabah təsdiqləyəcəyik.")],

    # --- Email 3: invoice question
    [think("#3 faktura ilə bağlıdır, oxuyuram."),
     tool("read_email", id=3)],
    [think("Fakturada məbləğ fərqi var (1 850 vs 1 580 AZN). Ödəniş bundan asılıdır, mühasibatlıq yoxlamalıdır."),
     row("2026-12-14 09:31", "Gülnar Həsənova (AzCargo)", "Maliyyə", "Orta",
         "№2026-114 fakturada məbləğ 1 850 AZN yazılıb, müqaviləyə görə 1 580 AZN olmalıdır.",
         "Mühasibatlıq fakturanı yoxlayıb düzəldilmiş variantı göndərsin."),
     reply(3, "Hörmətli Gülnar xanım",
           "Məlumat üçün təşəkkür edirik. №2026-114 fakturanı mühasibatlığımız yoxlayır; "
           "düzəldilmiş faktura 1 iş günü ərzində sizə göndəriləcək.")],

    # --- Email 4: complaint
    [think("#4 mövzusunda 'Şikayət' sözü var, diqqətlə oxuyuram."),
     tool("read_email", id=4)],
    [think("Narazı müştəri: gecikmə + zədəli məhsul, ikinci dəfə. Prioritet yüksək. Pul qaytarmağı özüm vəd etmirəm, menecerə yönləndirirəm."),
     row("2026-12-14 10:12", "Elvin Quliyev", "Şikayət", "Yüksək",
         "#A-3381 sifarişi 5 gün gecikib və printer zədəli çatıb; müştəri dəyişmə və ya geri ödəniş istəyir.",
         "Menecer bu gün zəng etsin; dəyişmə/geri ödəniş qərarı, logistikanı yoxlamaq."),
     reply(4, "Hörmətli Elvin bəy",
           "Yaşadığınız narahatlığa görə üzr istəyirik. #A-3381 sifarişi ilə bağlı müraciətiniz qeydə alındı. "
           "Müştəri xidmətləri meneceri bu gün sizinlə əlaqə saxlayıb dəyişmə və ya geri ödəniş variantlarını təklif edəcək.")],

    # --- Email 5: spam / phishing
    [think("#5 şübhəli görünür ('iPhone qazandınız'). Oxuyub yoxlayıram."),
     tool("read_email", id=5)],
    [think("Kart məlumatı istəyir və şübhəli link var: bu fişinqdir. Cavab yazmıram, yalnız cədvəldə qeyd edirəm."),
     row("2026-12-14 10:20", "MEGA UDUŞ (promo@win-prize.example)", "Spam/Reklam", "Aşağı",
         "'iPhone qazandınız' adı ilə kart məlumatı istəyən fişinq məktubu.",
         "Cavab verməmək, linkə keçməmək, spam kimi işarələmək.")],

    # --- Email 6: urgent request from the manager
    [think("#6 direktordandır və 'TƏCİLİ' yazılıb, oxuyuram."),
     tool("read_email", id=6)],
    [think("Direktor bu gün 18:00-a qədər IV rüb hesabatını istəyir. Ən yüksək prioritet: son tarixi təqvimə qoyuram."),
     row("2026-12-14 11:03", "Kamran Abbasov (Direktor)", "Təcili tapşırıq", "Yüksək",
         "IV rüb satış hesabatı (gəlir, top-5 məhsul, ötən rüblə müqayisə) bu gün 18:00-a qədər lazımdır.",
         "Hesabatı hazırlamaq və bu gün 18:00-a qədər direktora göndərmək."),
     tool("create_calendar_event", title="SON TARİX: IV rüb satış hesabatı → direktor", date="2026-12-14", time="18:00"),
     reply(6, "Kamran müəllim",
           "Tapşırıq qəbul olundu. IV rüb üzrə satış hesabatı (məhsul qrupları üzrə gəlir, top-5 məhsul, "
           "ötən rüblə müqayisə) bu gün saat 18:00-a qədər sizə göndəriləcək.")],

    # --- Email 7: online meeting
    [think("#7 onlayn görüş təklifidir, oxuyuram."),
     tool("read_email", id=7)],
    [think("Təchizatçı 17 dekabr 11:00-da Zoom görüşü təklif edir. Təqvimə əlavə edib təsdiq yazıram."),
     row("2026-12-14 11:47", "Leyla Kərimova (PaperLine)", "Görüş", "Orta",
         "Təchizatçı 2027 qiymət siyahısını təqdim etmək üçün 17 dekabr 11:00-da Zoom görüşü təklif edir.",
         "Görüşü təsdiqləmək, satınalma mütəxəssisini dəvət etmək."),
     tool("create_calendar_event", title="PaperLine: 2027 qiymət siyahısı (Zoom)", date="2026-12-17", time="11:00"),
     reply(7, "Hörmətli Leyla xanım",
           "Dəvətiniz üçün təşəkkür edirik. 17 dekabr, saat 11:00-da Zoom görüşü bizə uyğundur. "
           "Zəhmət olmasa görüş linkini göndərin.")],

    # --- Email 8: newsletter / advert
    [think("Sonuncu, #8: mövzuya görə reklam bülletenidir."),
     tool("read_email", id=8)],
    [think("Reklamdır, cavab lazım deyil. Aşağı prioritetlə cədvələ yazıram."),
     row("2026-12-14 12:15", "OfficeShop Xəbərlər", "Spam/Reklam", "Aşağı",
         "Printer və kartriclərə 31 dekabra qədər 30% endirim kampaniyası.",
         "Cavab lazım deyil; istəsəniz satınalma şöbəsi qiymətlərə baxa bilər.")],

    # --- Final answer
    [think("Hazırdır: 8 məktubun hamısı emal olundu və cədvələ yazıldı. "
           "3 yüksək prioritetli məsələ var: direktorun hesabatı (bu gün 18:00), müştəri şikayəti və yeni sifariş. "
           "6 cavab qaralaması və 3 təqvim hadisəsi yaradıldı. Qaralamalar göndərilməyib — insan yoxlayıb təsdiqləməlidir.")],
]


class MockBrain:
    def __init__(self, delay: float = 0.35):
        self.turn = 0
        self.delay = delay   # a short pause so the audience can follow the steps

    def ask(self, system: str, history: list):
        time.sleep(self.delay)
        items = SCRIPT[min(self.turn, len(SCRIPT) - 1)]
        self.turn += 1
        text = " ".join(p.text for i in items if i.type == "message" for p in i.content)
        return SimpleNamespace(output=items, output_text=text, status="completed")
