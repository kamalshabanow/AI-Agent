# Çıxış üçün qeydlər (speaker notes)

Təqdimat: **Süni intellekt agentləri və onların gündəlik işlərin avtomatlaşdırılmasında rolu**
Təxmini müddət: 12–15 dəqiqə + 2–3 dəqiqə canlı demo.

---

## 1. Başlıq
- Salam, mənim adım … . Bu gün süni intellekt agentləri haqqında danışacağam.
- Əsas sual: AI yalnız sualımıza cavab verə bilirmi, yoxsa bizim əvəzimizə iş də görə bilər?
- Sonda kiçik bir canlı demo göstərəcəyəm: e-poçtları emal edən agent.

## 2. Mövzunun aktuallığı
- McKinsey-nin 2025-ci il sorğusuna görə respondentlərin 88%-i təşkilatlarının AI-dan ən azı bir funksiyada istifadə etdiyini deyir.
- 62%-i artıq AI agentləri ilə eksperiment edir, 23%-i isə onları miqyaslandırır.
- Gartner proqnozlaşdırır ki, 2028-ə qədər korporativ proqramların 33%-ində agentic AI olacaq; 2024-də bu, 1%-dən az idi.
- E-poçt isə ofis işçisinin vaxtının təxminən dörddə birini aparır — ona görə demo üçün e-poçtu seçdim.

## 3. Chatbot, LLM və AI agent
- Klassik chatbot hazır ssenari ilə işləyir: ssenaridən kənar sual verəndə çaşır.
- LLM mətni anlayır və yaradır, amma özü heç bir hərəkət etmir — yalnız mətn qaytarır.
- AI agent isə LLM-ə “əllər” verir: tool-lar vasitəsilə faylı oxuyur, cədvələ yazır, təqvimə əlavə edir.
- Yəni soldan sağa avtonomluq artır: cavab verməkdən iş görməyə keçirik.

## 4. AI agentin əsas komponentləri
- Mərkəzdə LLM durur — bu, agentin “beyni”dir: anlayır və qərar verir.
- Planning: böyük məqsədi kiçik addımlara bölür.
- Tools: agentin xarici dünya ilə əlaqəsi — e-poçt, Excel, API.
- Memory: indiyə qədər nə etdiyini yadda saxlayır; bizim demoda bu, söhbətin və addımların tarixidir.

## 5. Agent necə işləyir — ReAct
- Agent dövr (loop) ilə işləyir: düşünür, tool çağırır, nəticəyə baxır və yenidən düşünür.
- Bu yanaşma ReAct adlanır — Reasoning + Acting, 2022-ci ildə Yao və həmkarlarının məqaləsində təklif olunub.
- Sağda bizim demodan real addımlar var: agent şikayət məktubunu oxuyur, prioriteti “yüksək” qoyur və cavab qaralaması yazır.
- Məqsədə çatanda dövr bitir və agent “Done” deyir.

## 6. RPA vs AI agent
- RPA və qaydalı avtomatlaşdırma sabit addımlarla işləyir: sürətli və proqnozlaşdırılandır.
- Amma format dəyişəndə sınır və sərbəst mətni anlamır.
- AI agent mətni anlayır və uyğunlaşır, amma səhv edə bilər.
- Anthropic-in tövsiyəsi: mümkün qədər sadə həll seçmək; çox vaxt ən yaxşısı hibrid yanaşmadır.

## 7. Gündəlik işlərdə istifadə sahələri
- E-poçt: çeşidləmə, xülasə, cavab qaralaması.
- Təqvim və görüşlər, hesabatların hazırlanması.
- Müştəri dəstəyi: ilk cavabı vermək və sorğunu düzgün şöbəyə göndərmək.
- Data analizi: cədvəllərdən nəticə çıxarmaq. Ortaq cəhət: təkrarlanan və mətnə əsaslanan işlər.

## 8. Demo: Email Assistant Agent
- Kiçik ofis ləvazimatı şirkəti təsəvvür edin: səhər qutuda 8 məktub var.
- Agent hər məktubu oxuyur, kateqoriya və prioritet verir, Excel-ə yazır, lazım olanlara cavab qaralaması hazırlayır, görüşləri təqvimə əlavə edir.
- Python və OpenAI SDK ilə yazılıb (function calling); agentin 5 tool-u var.
- Vacib: agent heç nə göndərmir — yalnız qaralama hazırlayır, son qərar insanındır.

## 9. Demo nəticələri
- Solda terminal: hər addımda agentin düşüncəsi, çağırdığı tool və nəticəsi görünür.
- Aşağıda avtomatik hesabat: 8 məktub, 8 sətir, 6 qaralama, 3 təqvim hadisəsi.
- Sağda agentin doldurduğu Excel cədvəli: prioritetlər rənglə işarələnib.
- Diqqət edin: spam və reklam məktublarına agent cavab yazmayıb.

## 10. Əvvəl vs sonra
- Əl ilə bir məktubu oxumaq, qeyd etmək və cavab yazmaq təxminən 3 dəqiqə çəkir — 8 məktub üçün ~24 dəqiqə.
- Agentlə insan yalnız yoxlayır və təsdiqləyir: təxminən 5 dəqiqə.
- Bu, bizim fərziyyəmizə əsaslanan təxmini hesablamadır, ölçülmüş statistika deyil.
- Məktub sayı artdıqca qənaət də artır.

## 11. Üstünlüklər
- Ən görünən üstünlük vaxta qənaətdir.
- Agent 24/7 işləyir və hər məktubu eyni formatda emal edir.
- Strukturlaşmamış mətni anlayır və asanlıqla miqyaslanır.
- Nəticədə insanlar daha yaradıcı və mürəkkəb işlərə vaxt ayırır.

## 12. Risklər və məhdudiyyətlər
- Hallucination: model yanlış, amma inandırıcı cavab verə bilər.
- Privacy və security: məktublar xarici serverə gedir; məktubun içindəki zərərli təlimat agenti aldada bilər (prompt injection).
- Ona görə human-in-the-loop vacibdir: göndərmək, ödəmək kimi addımları insan təsdiqləməlidir.
- Gartner proqnozlaşdırır ki, agentic AI layihələrinin 40%-dən çoxu xərc və qeyri-müəyyən dəyər səbəbindən 2027-nin sonuna qədər ləğv oluna bilər.

## 13. Azərbaycanda imkanlar
- Banklar: müştəri müraciətlərinin çeşidlənməsi və sənədlərin ilkin yoxlanması.
- Telekom: abunəçi sorğuları və nasazlıq müraciətləri.
- Kiçik bizneslər üçün bizim demo kimi sadə agentlər ən tez fayda verə bilər.
- 2025-ci ildə 2025–2028-ci illər üçün Süni İntellekt Strategiyası təsdiqlənib; əsas çağırışlar Azərbaycan dilində data, məlumatların qorunması və kadrlardır.

## 14. Nəticə
- AI agent = LLM + tools + memory + planning.
- ReAct dövrü sayəsində agent addım-addım işləyir və nəticəyə baxıb qərar verir.
- Demo göstərdi ki, sadə agent belə gündəlik rutini xeyli azalda bilər.
- Agent insanı əvəz etmir — rutini öz üzərinə götürür, qərarı isə insana saxlayır. Təşəkkür edirəm!

## 15. İstinadlar
- Burada istifadə etdiyim mənbələr göstərilib: klassik dərslik, ReAct məqaləsi, Anthropic-in məqaləsi və McKinsey, Gartner hesabatları.
- Bütün rəqəmlər bu mənbələrdən götürülüb; vaxt qənaəti isə öz təxmini hesablamamdır.
- Suallarınız varsa, məmnuniyyətlə cavab verərəm.

---

# Canlı demo üçün bələdçi

**Hazırlıq (təqdimatdan əvvəl):**
1. PowerShell-i açın və layihə qovluğuna keçin:
   ```powershell
   cd C:\Users\User\ai-agents-presentation
   .\.venv\Scripts\Activate.ps1
   ```
2. Terminalın şriftini böyüdün (Ctrl + mouse təkəri) və pəncərəni geniş edin.
3. Bir dəfə yoxlayın: `python main.py --mock --fast`

**Demo zamanı (8-ci slayddan sonra, ~2–3 dəqiqə):**
1. Əvvəlcə bir məktubu göstərin: `data\inbox\email_04.json` (şikayət).
2. Agenti işə salın:
   ```powershell
   python main.py --mock
   ```
   Mock rejim internet və API açarı tələb etmir, ona görə həmişə işləyir.
3. Terminalda göstərin: `[Thought]` → `[Tool]` → `[Result]` addımları; sonda `[Done]` və hesabat cədvəli.
4. Nəticələri açın:
   ```powershell
   start output\emails_summary.xlsx
   notepad output\drafts\reply_04.txt
   notepad output\calendar.json
   ```
5. Vurğulayın: spam (#5) və reklam (#8) məktublarına cavab yazılmayıb; qaralamalar göndərilməyib.

**Real OpenAI modeli ilə (internet və API açarı varsa):**
Açar layihə qovluğundakı `.env` faylında olmalıdır (`OPENAI_API_KEY=sk-...`). Təqdimat zamanı `.env` faylını ekranda **açmayın** — açar görünər.
```powershell
python main.py
```
Bu zaman qərarları model özü verir, ona görə addımlar və mətnlər hər dəfə bir az fərqli olacaq. İnternet problemi olarsa, dərhal `python main.py --mock` ilə davam edin.

**Mümkün suallar:**
- *“Bu, həqiqətən AI-dır?”* — Mock rejimdə qərarlar əvvəlcədən yazılıb, amma loop və tool-lar realdır. Real rejimdə eyni kod OpenAI GPT modelinə qoşulur.
- *“Məlumatlar təhlükəsizdirmi?”* — Demoda məktublar uydurmadır. Real işdə məxfilik qaydaları və insan nəzarəti vacibdir.
