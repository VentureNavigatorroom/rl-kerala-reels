# sweat toon 01 (29 Nov): 2D story series "ഡെന്നിസിന്റെ ഷെയർ ഡീൽ", eps 1-4. Facts only from topics.FACTS_SWEAT. Never say an agency can get sweat equity, never "no tax", no standard %, no company value, no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_SWEAT, CTA_DEVSHARE = topics.CTA_SWEAT, topics.CTA_DEVSHARE
SER = "ഡെന്നിസിന്റെ ഷെയർ ഡീൽ"

toon("swx01", "advisor_equity", "A", {"A": "ഡെന്നിസ്", "B": "അമ്മൂമ്മ", "C": "മരിയ"}, "\"എന്റെ കോൺടാക്ടുകൾക്ക്\n10% ഷെയർ\"\nഅഡ്വൈസർ പറഞ്ഞു", [
 ("A", "അമ്മൂമ്മേ, ഒരു വലിയ മനുഷ്യൻ അഡ്വൈസർ ആകാമെന്ന്. പകരം 10% ഷെയർ ഇപ്പോൾ തന്നെ വേണം."),
 ("C", "ഒരു മീറ്റിംഗ് പോലും നടന്നില്ല ഡെന്നിസേ. ഇപ്പോഴേ ഷെയർ?"),
 ("B", "അഡ്വൈസർക്ക് ഷെയർ കൊടുക്കാം മോനേ, പക്ഷേ ഒരു പരിധി വെച്ച്. അദ്ദേഹം സഹായിക്കുന്ന കാലത്ത് മാത്രം വെസ്റ്റ് ആകണം."),
 ("A", "പിന്നെ സഹായം നിന്നാൽ?"),
 ("B", "വെസ്റ്റ് ആകാത്ത ഷെയർ തിരിച്ച് കമ്പനിക്ക്. എത്ര ശതമാനം എന്നത് അദ്ദേഹം തരുന്ന പണിയെ നോക്കി തീരുമാനിക്കണം.")],
 dict(title="അഡ്വൈസർ ഷെയർ", rows=[("ഒറ്റയടിക്ക് മുഴുവൻ", "റെഡ് ഫ്ലാഗ്"), ("പരിധി", "വേണം"), ("വെസ്റ്റിംഗ്", "സഹായിക്കുമ്പോൾ മാത്രം")], total=("ആദ്യം", "ചെയ്യുന്ന പണി എഴുതൂ")),
 ["വാക്കിന് അല്ല, ചെയ്യുന്ന പണിക്ക് ഷെയർ.", "അഡ്വൈസർ കരാറിൽ ചെയ്യേണ്ട കാര്യങ്ങൾ എഴുതുക."],
 "കോൺടാക്ട് കാണിക്കട്ടെ,\nപിന്നെ ഷെയർ", CTA_SWEAT, mentor="B", series=SER, ep=1, next="ലോക്ക്-ഇൻ ഉണ്ടല്ലോ, പിന്നെന്താ?", scene="office", theme="faq",
 cap_ml="അഡ്വൈസർ ഇപ്പോൾ തന്നെ വലിയ ഷെയർ ചോദിക്കുന്നോ? ഷെയറിന് ഒരു പരിധി വെക്കൂ, അദ്ദേഹം സഹായിക്കുന്ന കാലത്ത് മാത്രം വെസ്റ്റ് ആകട്ടെ. ഒരു സ്റ്റാൻഡേർഡ് ശതമാനം ഇല്ല; പണി നോക്കി തീരുമാനിക്കൂ. നിങ്ങളുടെ അഡ്വൈസർക്ക് എങ്ങനെ?",
 cap_en="An advisor wants ten percent upfront for his contacts, before a single meeting. Cap advisor equity and let it vest only while they actually help; unvested shares come back to the company. There's no standard percentage: decide by the work. How did you set yours?",
 cap_mg="Advisor ippol thanne valiya share chodikkunno? Share-inu oru parithi vekku, adheham sahaayikkunna kaalathu maathram vest aakatte. Oru standard percentage illa; pani nokki theerumaanikku. Ningalude advisor-kku engane?")

toon("swx02", "tech_cofounder", "B", {"A": "ഡെന്നിസ്", "B": "അമ്മൂമ്മ"}, "മൂന്ന് വർഷം\nലോക്ക്-ഇൻ ഉണ്ട്.\nഎന്നിട്ടും അവൻ പോയി", [
 ("A", "അമ്മൂമ്മേ, ഡയറക്ടർ ആക്കി സ്വെറ്റ് ഇക്വിറ്റി കൊടുത്ത ടെക് ലീഡ് രണ്ട് മാസത്തിൽ പോയി. ലോക്ക്-ഇൻ ഉണ്ടല്ലോ, ഷെയർ തിരിച്ച് വരില്ലേ?"),
 ("B", "ഇല്ല മോനേ. ലോക്ക്-ഇൻ ഷെയർ വിൽക്കുന്നത് മാത്രമേ തടയൂ. അത് വെസ്റ്റിംഗ് അല്ല."),
 ("A", "അപ്പോ ഷെയർ അവന്റെ കയ്യിൽ തന്നെ?"),
 ("B", "അതെ. ഷെയർ തിരിച്ചുകിട്ടാൻ വെസ്റ്റിംഗും ഗുഡ് ലീവർ, ബാഡ് ലീവർ വ്യവസ്ഥയും ബൈബാക്കും കരാറിൽ വേണമായിരുന്നു.")],
 dict(title="ലോക്ക്-ഇൻ vs വെസ്റ്റിംഗ്", rows=[("ലോക്ക്-ഇൻ", "വിൽപന തടയും"), ("വെസ്റ്റിംഗ്", "ഷെയർ സമ്പാദിക്കും"), ("ബൈബാക്ക്", "തിരിച്ചെടുക്കും")], total=("ലോക്ക്-ഇൻ മാത്രം", "പോരാ")),
 ["ലോക്ക്-ഇൻ ഉണ്ടെന്ന് കരുതി വെസ്റ്റിംഗ് മറക്കരുത്.", "പോകുന്നവരുടെ ഷെയർ എന്താകും എന്ന് ആദ്യ ദിവസം എഴുതുക."],
 "ലോക്ക്-ഇൻ പൂട്ടാണ്,\nവെസ്റ്റിംഗ് അല്ല", CTA_DEVSHARE, mentor="B", series=SER, ep=2, next="ഷെയർ കിട്ടിയവന് ടാക്സ്?", scene="home", theme="new",
 cap_ml="സ്വെറ്റ് ഇക്വിറ്റിയുടെ മൂന്ന് വർഷ ലോക്ക്-ഇൻ ഷെയർ വിൽക്കുന്നത് മാത്രം തടയും; അത് വെസ്റ്റിംഗ് അല്ല. പോകുന്നവരുടെ ഷെയർ തിരിച്ചുകിട്ടാൻ വെസ്റ്റിംഗ്, ഗുഡ്/ബാഡ് ലീവർ, ബൈബാക്ക് വ്യവസ്ഥ വേണം. നിങ്ങളുടെ കരാറിൽ ഉണ്ടോ?",
 cap_en="Dennis's tech lead got sweat equity as a director and left after two months. The 3-year lock-in only stops him selling; it is not vesting, so he keeps the shares. You need vesting, good-leaver / bad-leaver terms and a buy-back. Does your agreement have them?",
 cap_mg="Sweat equity-yude moonnu varsha lock-in share vilkkunnathu maathram thadayum; athu vesting alla. Pokunnavarude share thiricchukittaan vesting, good/bad leaver, buyback vyavastha venam. Ningalude karaaril undo?")

toon("swx03", "dev_for_equity", "A", {"A": "ഡെന്നിസ്", "B": "അമ്മൂമ്മ", "C": "മരിയ"}, "\"ഷെയർ അല്ലേ,\nപണമല്ലല്ലോ.\nടാക്സ് ഇല്ല\"", [
 ("C", "ഡെന്നിസേ, ശമ്പളത്തിന് പകരം ഷെയർ മതി. ഷെയറിന് ടാക്സ് ഇല്ലല്ലോ, എനിക്കതാ ലാഭം."),
 ("A", "അമ്മൂമ്മേ, ഏഞ്ചൽ ടാക്സ് പോയി എന്ന് കേട്ടു. അപ്പോ ആർക്കും ടാക്സ് ഇല്ലല്ലോ?"),
 ("B", "ഏഞ്ചൽ ടാക്സ് 2025-26 അസസ്മെന്റ് വർഷം മുതൽ ഇല്ല. പക്ഷേ ഷെയർ കിട്ടുന്ന ആൾക്ക് ടാക്സ് വരാം മോളേ."),
 ("B", "മരിയ വിദേശത്താണെങ്കിൽ ഫെമ നിയമങ്ങളും പാലിക്കണം. ഒരു സിഎയോട് ആദ്യം ചോദിക്കൂ.")],
 dict(title="ഷെയറിന് പകരം പണി", rows=[("ഏഞ്ചൽ ടാക്സ്", "ഇപ്പോൾ ഇല്ല"), ("ഷെയർ കിട്ടുന്നയാൾ", "ടാക്സ് വരാം"), ("വിദേശത്തെങ്കിൽ", "ഫെമ")], total=("ടാക്സ് ഇല്ല എന്ന്", "കരുതരുത്")),
 ["ഷെയർ കൊടുക്കും മുമ്പ് ടാക്സ് വശം രണ്ടുപേരും അറിയണം.", "വിദേശത്തുള്ളവർക്ക് ഷെയറെങ്കിൽ ഫെമ നോക്കുക."],
 "ഷെയറും വരുമാനമാകാം", CTA_SWEAT, mentor="B", series=SER, ep=3, next="കോ-ഫൗണ്ടറോ വെണ്ടറോ?", scene="office", theme="faq",
 cap_ml="ഏഞ്ചൽ ടാക്സ് 2025-26 അസസ്മെന്റ് വർഷം മുതൽ ഇല്ല. പക്ഷേ പണിക്ക് പകരം ഷെയർ കിട്ടുന്ന ആൾക്ക് ടാക്സ് വരാം; വിദേശത്തുള്ളവർക്ക് ഫെമ നിയമങ്ങളും. ആദ്യം ഒരു സിഎയോട് ചോദിക്കൂ. നിങ്ങൾ ഇതിനെ കുറിച്ച് ചിന്തിച്ചിരുന്നോ?",
 cap_en="Maria wants shares instead of salary because 'shares have no tax'. Angel tax no longer applies from AY 2025-26, but the person who receives shares for work can still be taxed, and non-residents need FEMA compliance. Ask a CA first. Had you thought about this?",
 cap_mg="Angel tax 2025-26 assessment varsham muthal illa. Pakshe panikku pakaram share kittunna aalkku tax varaam; videshathullavarkku FEMA niyamangalum. Aadyam oru CA-yodu chodikku. Ningal ithine kurichu chinthichirunno?")

toon("swx04", "tech_cofounder", "B", {"A": "ഡെന്നിസ്", "B": "അമ്മൂമ്മ", "C": "മരിയ"}, "കോ-ഫൗണ്ടറും\nവീക്കെൻഡ് ഡെവും\nഒരേ ഡീലിൽ?", [
 ("A", "അമ്മൂമ്മേ, മരിയ ഫുൾ ടൈം. വേറൊരു ഡെവലപ്പർ ശനിയും ഞായറും മാത്രം. രണ്ടുപേർക്കും ഒരേ ഷെയർ ഡീൽ മതിയോ?"),
 ("B", "ഇല്ല മോനേ. ദീർഘകാലം കൂടെയുള്ള യഥാർത്ഥ കോ-ഫൗണ്ടർ വേറെ, ഷെയറിന് പണി ചെയ്യുന്ന വെണ്ടർ വേറെ."),
 ("C", "വെണ്ടർക്ക് എന്ത് കൊടുക്കും?"),
 ("B", "പണവും ചെറിയ വെസ്റ്റിംഗ് ഷെയറും. അല്ലെങ്കിൽ എംവിപി, ലോഞ്ച് പോലുള്ള നാഴികക്കല്ലുകളിൽ വെസ്റ്റ് ആകുന്ന ഷെയർ."),
 ("B", "ഏത് വഴി എന്ന് ഒരു വിദഗ്ധനോട് ഉറപ്പിക്കൂ.")],
 dict(title="ആർക്ക് എന്ത് ഡീൽ", rows=[("ഫുൾ ടൈം കോ-ഫൗണ്ടർ", "ദീർഘ വെസ്റ്റിംഗ്"), ("വീക്കെൻഡ് ഡെവ്", "പണം + ചെറിയ പങ്ക്"), ("നാഴികക്കല്ല്", "എംവിപി, ലോഞ്ച്")], total=("എല്ലാർക്കും ഒരേ ഡീൽ", "തെറ്റ്")),
 ["ഷെയർ കൊടുക്കും മുമ്പ് ചോദിക്കുക: കോ-ഫൗണ്ടറോ വെണ്ടറോ?", "വെസ്റ്റിംഗ് പണിയുടെ നാഴികക്കല്ലുമായി ചേർക്കുക."],
 "കോ-ഫൗണ്ടറും വെണ്ടറും\nഒന്നല്ല", CTA_DEVSHARE, mentor="B", series=SER, ep=4, next="ആപ്പ് സ്റ്റോർ അക്കൗണ്ട് ആരുടെ പേരിൽ?", scene="teashop", theme="crm",
 cap_ml="ഫുൾ ടൈം കോ-ഫൗണ്ടറും ഷെയറിന് പണി ചെയ്യുന്ന വെണ്ടറും ഒന്നല്ല. വെണ്ടർക്ക് പണവും ചെറിയ വെസ്റ്റിംഗ് ഷെയറും, അല്ലെങ്കിൽ എംവിപി, ലോഞ്ച് പോലുള്ള നാഴികക്കല്ലുകളിൽ വെസ്റ്റിംഗ്. നിങ്ങളുടെ ടീമിൽ ആര് ഏത്?",
 cap_en="One full-time co-founder and one weekend developer, and Dennis wants to give both the same share deal. A real co-founder and a vendor paid in equity are different: for a vendor, think cash plus a smaller vesting stake, or vesting tied to milestones like the MVP and launch. Who is who on your team?",
 cap_mg="Full time co-founder-um share-inu pani cheyyunna vendor-um onnalla. Vendor-kku panavum cheriya vesting share-um, allenkil MVP, launch pole ulla naazhikakkallukalil vesting. Ningalude team-il aaru ethu?")
