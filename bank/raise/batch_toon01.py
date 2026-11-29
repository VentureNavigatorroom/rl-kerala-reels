# raise toon 01 (29 Nov): 2D story series "അനഘയുടെ ആദ്യ റൗണ്ട്", eps 1-4 (CURRICULUM raise angles 1-4). Facts only from topics.FACTS_RAISE. Never promise funding, an investor, a valuation, a return or a timeline.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_PRESEED, CTA_RAISE = topics.CTA_PRESEED, topics.CTA_RAISE
SER = "അനഘയുടെ ആദ്യ റൗണ്ട്"
CAST = {"A": ("അനഘ", "young_woman"), "B": ("അമ്മൂമ്മ", "ammachi"), "C": ("ഗോകുൽ", "young_man")}

toon("rzx01", "preseed_mvp", "A", CAST, "\"എല്ലാരും ഫണ്ട്\nറെയ്സ് ചെയ്യുന്നു,\nനീയും ചെയ്യ്!\"", [
 ("C", "അനഘേ, ഇപ്പോ എല്ലാ സ്റ്റാർട്ടപ്പും ഫണ്ട് റെയ്സ് ചെയ്യുന്നു. നിന്റെ ട്യൂഷൻ ആപ്പിനും വേണം!"),
 ("A", "അമ്മൂമ്മേ, ഞാനും ഫണ്ട് റെയ്സ് ചെയ്യട്ടെ?"),
 ("B", "ആദ്യം പറ, ഏത് പണം? ലോൺ പലിശയോടെ തിരിച്ചടയ്ക്കണം. ഇക്വിറ്റി എന്നാൽ കമ്പനിയുടെ ഒരു പങ്ക് കൊടുക്കൽ."),
 ("A", "അപ്പോ ഗ്രാന്റോ?"),
 ("B", "ഗ്രാന്റ് നിബന്ധനകളോടെ, അനുവദിച്ച കാര്യത്തിന് മാത്രം. ചെലവാക്കിയതിന്റെ കണക്കും കൊടുക്കണം.")],
 dict(title="മൂന്ന് തരം പണം", rows=[("ലോൺ", "പലിശയോടെ തിരിച്ച്"), ("ഇക്വിറ്റി", "ഒരു പങ്ക് കൊടുക്കണം"), ("ഗ്രാന്റ്", "നിബന്ധനയും കണക്കും")], total=("ആദ്യ ചോദ്യം", "ഏത് പണം?")),
 ["എല്ലാരും ചെയ്യുന്നു എന്നത് ഒരു കാരണമല്ല.", "ഏത് പണം വേണം എന്ന് അറിഞ്ഞിട്ട് ചോദിക്കുക."],
 "ഫണ്ട് എന്നാൽ\nമൂന്ന് വഴി", CTA_RAISE, mentor="B", series=SER, ep=1, next="ഞാൻ ഏത് ഘട്ടത്തിൽ?", scene="home", theme="new",
 cap_ml="ഫണ്ട് റെയ്സിംഗ് എന്നാൽ ഒരു വഴി മാത്രമല്ല. ലോൺ പലിശയോടെ തിരിച്ചടയ്ക്കണം; ഇക്വിറ്റിയിൽ കമ്പനിയുടെ ഒരു പങ്ക് കൊടുക്കുന്നു; ഗ്രാന്റ് നിബന്ധനകളോടെ, കണക്ക് കാണിച്ച് മാത്രം. നിങ്ങൾക്ക് ഏത് പണമാണ് ചേരുന്നത്?",
 cap_en="Everyone says 'raise funds', but which money? A loan is repaid with interest, equity means giving away a share of the company, and a grant comes with conditions and a spending report. Which one fits you?",
 cap_mg="Fund raising ennaal oru vazhi maathramalla. Loan palishayode thiricchadaykkanam; equity-il company-yude oru panku kodukkunnu; grant nibandhanakalode, kanakku kaanicchu maathram. Ningalkku ethu panamaanu cherunnathu?")

toon("rzx02", "preseed_mvp", "B", CAST, "\"ഞാൻ നേരെ\nസീരീസ് എ!\"\nആപ്പ് ഇതുവരെ ഇല്ല", [
 ("A", "അമ്മൂമ്മേ, ഒരു വീഡിയോ കണ്ടു. ഞാൻ നേരെ സീരീസ് എ റെയ്സ് ചെയ്യാൻ പോകുന്നു."),
 ("B", "മോളേ, ആപ്പ് റെഡിയാണോ? പണം തന്ന് ഉപയോഗിക്കുന്ന എത്ര കസ്റ്റമർ ഉണ്ട്?"),
 ("A", "ഡിസൈൻ മാത്രം റെഡി. കസ്റ്റമർ ഇതുവരെ ഇല്ല."),
 ("B", "എങ്കിൽ നീ പ്രീ-സീഡ് ഘട്ടത്തിലാണ്: ആശയത്തിൽ നിന്ന് ആദ്യ എം.വി.പി വരെ."),
 ("A", "എം.വി.പി എന്താ?"),
 ("B", "ആളുകൾക്ക് ശരിക്കും ഉപയോഗിക്കാൻ പറ്റുന്ന ഏറ്റവും ലളിതമായ പതിപ്പ്. സീരീസ് എ വളരുന്ന വരുമാനം ഉള്ളവർക്കാണ്.")],
 dict(title="എന്റെ ഘട്ടം", rows=[("എന്ത് ഉണ്ടാക്കി", "ഡിസൈൻ മാത്രം"), ("പണം തരുന്ന കസ്റ്റമർ", "ഇല്ല"), ("വരുമാനം", "ഇല്ല"), ("ടീം", "രണ്ട് പേർ")], total=("ഘട്ടം", "പ്രീ-സീഡ്")),
 ["വീഡിയോ അല്ല, നിന്റെ കണക്കാണ് ഘട്ടം പറയുന്നത്.", "സീരീസ് എ ആവർത്തിച്ച് വളരുന്ന ബിസിനസിനാണ്."],
 "ഘട്ടം അറിഞ്ഞിട്ട്\nചോദിക്കൂ", CTA_PRESEED, mentor="B", series=SER, ep=2, next="ആദ്യ പണം കസ്റ്റമറിൽ നിന്ന്", scene="home", theme="faq",
 cap_ml="നിങ്ങളുടെ ഘട്ടം പറയുന്നത് നാല് കാര്യങ്ങളാണ്: എന്ത് ഉണ്ടാക്കി, പണം തരുന്ന എത്ര കസ്റ്റമർ, വരുമാനവും വളർച്ചയും, ടീം. ഡിസൈൻ മാത്രം ഉണ്ടെങ്കിൽ പ്രീ-സീഡ്: ആദ്യ എം.വി.പി (ആളുകൾക്ക് ഉപയോഗിക്കാവുന്ന ഏറ്റവും ലളിതമായ പതിപ്പ്) വരെ. നിങ്ങൾ ഏത് ഘട്ടത്തിലാണ്?",
 cap_en="Anagha wants to raise a Series A with only a design. Your stage comes from four things: what you've built, paying customers, revenue and growth, and the team. With no product yet she is pre-seed: idea to first MVP (minimum viable product, the simplest version people can really use). Which stage are you?",
 cap_mg="Ningalude ghattam parayunnathu naalu kaaryangalaanu: enthu undaakki, panam tharunna ethra customer, varumaanavum valarcchayum, team. Design maathram undenkil pre-seed: aadya MVP (aalukalkku upayogikkaavunna ettavum lalithamaaya pathippu) vare. Ningal ethu ghattathilaanu?")

toon("rzx03", "preseed_mvp", "A", CAST, "ഇൻവെസ്റ്ററെ തേടി\nആറ് മാസം.\nഒരു കസ്റ്റമർ പോലും ഇല്ല", [
 ("C", "അനഘേ, ആറ് മാസമായി ഇൻവെസ്റ്റർമാരെ തേടി നടക്കുന്നു. ആപ്പ് എപ്പോ തുടങ്ങും?"),
 ("A", "അമ്മൂമ്മേ, പണം കിട്ടാതെ ഞാൻ എങ്ങനെ തുടങ്ങും?"),
 ("B", "ആപ്പില്ലാതെ തുടങ്ങാം മോളേ. പത്ത് ട്യൂട്ടർമാരെയും പത്ത് വീട്ടുകാരെയും ഫോണിൽ ബന്ധിപ്പിച്ച് നോക്ക്."),
 ("A", "അവർ അതിന് പണം തന്നാലോ?"),
 ("B", "അതാണ് ഏറ്റവും നല്ല പണം. ഷെയർ കൊടുക്കണ്ട, ഇൻവെസ്റ്ററെ കാണിക്കാൻ ഒരു തെളിവും ആയി.")],
 dict(title="വരുമാനം ആദ്യം", rows=[("ഇൻവെസ്റ്ററെ തേടൽ", "ആറ് മാസം"), ("പണം തന്ന കസ്റ്റമർ", "പൂജ്യം"), ("പുതിയ പ്ലാൻ", "കൈകൊണ്ട് പത്ത് ഓർഡർ")], total=("ആദ്യ പണം", "കസ്റ്റമറിൽ നിന്ന്")),
 ["കസ്റ്റമറുടെ പണത്തിന് ഷെയർ കൊടുക്കേണ്ട.", "പണം തരുന്ന ആദ്യ പത്ത് പേരാണ് ആദ്യ തെളിവ്."],
 "കസ്റ്റമറുടെ പണം\nഏറ്റവും നല്ല പണം", CTA_PRESEED, mentor="B", series=SER, ep=3, next="അമ്മാവന്റെ പണം: എഴുതി വെക്കണോ?", scene="teashop", theme="new",
 cap_ml="ഇൻവെസ്റ്ററെ കാത്തിരിക്കാതെ കൈകൊണ്ട് തുടങ്ങാം: ആദ്യ പത്ത് ഓർഡർ ഫോണിലും നേരിട്ടും. കസ്റ്റമർ തരുന്ന പണത്തിന് ഷെയർ കൊടുക്കേണ്ട, അത് പിന്നീട് ഇൻവെസ്റ്റർക്ക് മുന്നിൽ തെളിവുമാകും. നിങ്ങൾക്ക് ആദ്യ കസ്റ്റമർ കിട്ടിയോ?",
 cap_en="Six months chasing investors and not one customer. Start by hand: your first ten paid orders by phone or in person. Customer money costs you no shares, and it's the proof investors ask for later. Got your first paying customer yet?",
 cap_mg="Investor-e kaathirikkaathe kaikondu thudangaam: aadya pathu order phone-ilum nerittum. Customer tharunna panathinu share kodukkenda, athu pinneedu investor-kku munnil thelivum aakum. Ningalkku aadya customer kittiyo?")

toon("rzx04", "preseed_mvp", "B", {"A": ("അനഘ", "young_woman"), "B": ("അമ്മൂമ്മ", "ammachi"), "C": ("അമ്മാവൻ", "uncle")}, "\"നീ എടുത്തോ,\nഎഴുത്തൊന്നും\nവേണ്ട\"", [
 ("C", "അനഘേ, ആപ്പിന് ഞാൻ കുറച്ച് പണം തരാം. എഴുത്തൊന്നും വേണ്ട, നമ്മൾ കുടുംബമല്ലേ."),
 ("A", "അമ്മൂമ്മേ, കേട്ടോ! എഴുതാതെ വാങ്ങിയാൽ പോരേ?"),
 ("B", "പോരാ മോളേ. ആദ്യം തീരുമാനിക്ക്: ഇത് ലോൺ ആണോ, ഷെയർ ആണോ?"),
 ("A", "അതിൽ വ്യത്യാസം ഉണ്ടോ?"),
 ("B", "ലോൺ ആണെങ്കിൽ എപ്പോ തിരിച്ച് എന്ന് എഴുതണം. ഷെയർ ആണെങ്കിൽ എത്ര ശതമാനം, ശരിയായ രേഖകളോടെ."),
 ("A", "അപ്പോ നാളെ ഇൻവെസ്റ്റർ വരുമ്പോൾ ആരുടെ പങ്ക് എത്ര എന്ന് തർക്കം വരില്ല.")],
 dict(title="കുടുംബത്തിന്റെ പണം", rows=[("ലോൺ", "തിരിച്ചടവ് എഴുതണം"), ("ഷെയർ", "ശതമാനവും രേഖയും"), ("കൈ കൊടുത്ത്", "ഒന്നും തെളിവില്ല")], total=("ഉറപ്പ്", "എഴുത്തിൽ മാത്രം")),
 ["സ്നേഹം ഉണ്ടെങ്കിലും കണക്ക് എഴുതണം.", "ഷെയർ കൊടുക്കും മുമ്പ് ശരിയായ നടപടി അറിയുക."],
 "സ്നേഹത്തിനും\nഒരു എഴുത്ത്", CTA_RAISE, mentor="B", series=SER, ep=4, next="ഇൻവെസ്റ്ററിന് മുമ്പ് ഗ്രാന്റും ഇൻകുബേറ്ററും?", scene="home", theme="faq",
 cap_ml="കുടുംബത്തിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ പണം വാങ്ങുമ്പോൾ കൈ കൊടുത്താൽ മാത്രം പോരാ. ലോൺ ആണെങ്കിൽ തിരിച്ചടവ് എഴുതുക; ഷെയർ ആണെങ്കിൽ എത്ര ശതമാനം എന്ന് ശരിയായ രേഖകളോടെ. ഈ ഇൻവെസ്റ്റ്മെന്റ് എടുക്കുന്ന ആരെയെങ്കിലും അറിയാമോ? അയച്ചുകൊടുക്കൂ.",
 cap_en="Her uncle offers money with 'no paperwork, we're family'. Decide first: is it a loan (write down when it's repaid) or shares (what %, with proper records)? It saves a fight when the first investor asks who owns what. Know someone taking family money? Send this to them.",
 cap_mg="Kudumbathil ninno suhruthukkalil ninno panam vaangumpol kai koduthaal maathram poraa. Loan aanenkil thiricchadavu ezhuthuka; share aanenkil ethra shathamaanam ennu shariyaaya rekhakalode. Ee situation-il ulla aarenkilum ariyaamo? Ayacchukodukku.")
