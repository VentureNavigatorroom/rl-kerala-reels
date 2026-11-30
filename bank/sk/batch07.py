# Kerala Startup Mission (KSUM) batch 07 (30 Nov, 12:17 slot): the 29 Nov grant facts (tranches, utilisation certificate, margin money,
# no salaries or rent, one overall cap, seed fund is a loan, SISFS closed). Facts only from topics.FACTS_SK.
# Never state grant amounts or promise selection. No prices. Invented names, sectors and towns.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_KSUM, CTA_GRANT = topics.CTA_KSUM, topics.CTA_GRANT

# faq: grant sanctioned, only part of it reached the account; KSUM grants come in tranches
duo("md058", "kerala_registered", "A", "office", "ഗ്രാന്റ് കിട്ടി.\nപക്ഷേ അക്കൗണ്ടിൽ\nപകുതി മാത്രം!", [
 ("V","wide","നേഹേ, KSUM ഗ്രാന്റ് അനുവദിച്ചു. പക്ഷേ അക്കൗണ്ടിൽ വന്നത് പകുതിയോളം മാത്രം. ബാക്കി എവിടെ പോയി?"),
 ("A","A","രാഹുലേ, പോയതല്ല. KSUM ഇന്നൊവേഷൻ ഗ്രാന്റുകൾ ഗഡുക്കളായാ വരുന്നത്. സാധാരണ ആദ്യം പകുതി."),
 ("V","V","ബാക്കി എപ്പോ?"),
 ("A","A","ഇടക്കാല റിപ്പോർട്ടും, ആദ്യ ഗഡു എങ്ങനെ ചെലവാക്കി എന്ന യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും കൊടുത്ത ശേഷം."),
 ("V","wide","ആദ്യ പകുതി നന്നായി ചെലവാക്കിയാലേ രണ്ടാം പകുതി വരൂ.")],
 "ഗ്രാന്റ് ഗഡുക്കളായി:\nറിപ്പോർട്ട്, പിന്നെ ബാക്കി", CTA_GRANT, theme="faq",
 cap_ml="KSUM (കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ) ഗ്രാന്റ് മുഴുവൻ ഒറ്റയടിക്ക് വരുമെന്ന് കരുതിയോ? ഇന്നൊവേഷൻ ഗ്രാന്റുകൾ ഗഡുക്കളായാണ്: സാധാരണ ആദ്യം പകുതി, ബാക്കി ഇടക്കാല റിപ്പോർട്ടും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും കൊടുത്ത ശേഷം. നിങ്ങളുടെ പ്ലാൻ ആദ്യ ഗഡു വെച്ചാണോ?",
 cap_en="Expecting the whole KSUM (Kerala Startup Mission) grant at once? Innovation grants come in tranches: usually half first, the rest after an interim report and a utilisation certificate. Is your plan built on the first tranche alone?",
 cap_mg="KSUM (Kerala Startup Mission) grant muzhuvan ottayadikku varumennu karuthiyo? Innovation grants gadukkalaayaanu: saadhaarana aadyam pakuthi, baakki idakkaala report-um utilisation certificate-um kodutha shesham. Ningalude plan aadya gadu vechaano?")

# new (explainer): "What is a utilisation certificate?"
duo("md059", "kerala_registered", "A", "library", "\"UC എവിടെ?\"\nഎന്ന് മെയിൽ.\nUC എന്നാൽ?", [
 ("V","wide","ഗ്രീഷ്മേ, KSUM-ൽ നിന്ന് മെയിൽ: രണ്ടാം ഗഡുവിന് UC അയക്കണം എന്ന്. UC എന്നാൽ എന്താ?"),
 ("A","A","അനൂപേ, യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ്. കിട്ടിയ ഗ്രാന്റ് പൈസ എന്തിനൊക്കെ ചെലവാക്കി എന്ന് കാണിക്കുന്ന രേഖ."),
 ("V","V","ബില്ലുകൾ ഒക്കെ സൂക്ഷിച്ചിട്ടില്ലല്ലോ!"),
 ("A","A","അതാ പ്രശ്നം. ഇന്ന് മുതൽ ഓരോ ചെലവിനും ബിൽ, കമ്പനി അക്കൗണ്ടിൽ നിന്ന് പേയ്മെന്റ്. ഇല്ലെങ്കിൽ രണ്ടാം ഗഡു വൈകും."),
 ("V","wide","ലൈബ്രറിയിൽ പുസ്തകത്തിന് രജിസ്റ്റർ. ഗ്രാന്റിന് ബിൽ.")],
 "UC: ഗ്രാന്റ് എങ്ങനെ\nചെലവാക്കി എന്നതിന്റെ രേഖ", CTA_GRANT, theme="new",
 cap_ml="യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് (UC) എന്താണ്? കിട്ടിയ ഗ്രാന്റ് പൈസ എന്തിനൊക്കെ ചെലവാക്കി എന്ന് കാണിക്കുന്ന രേഖ. KSUM ഗ്രാന്റുകളിൽ ബാക്കി ഗഡു വരുന്നത് ഇടക്കാല റിപ്പോർട്ടും UC-യും കഴിഞ്ഞാണ്. ആദ്യ ദിവസം മുതൽ ഓരോ ചെലവിന്റെയും ബിൽ സൂക്ഷിക്കുക. നിങ്ങൾ ബില്ലുകൾ എവിടെയാണ് സൂക്ഷിക്കുന്നത്?",
 cap_en="What is a utilisation certificate (UC)? A record showing what the grant money was spent on. In KSUM grants the next tranche comes after an interim report and the UC, so keep the bill for every expense from day one. Where do you keep your bills?",
 cap_mg="Utilisation certificate (UC) enthaanu? Kittiya grant paisa enthinokke chelavaakki ennu kaanikkunna rekha. KSUM grants-il baakki gadu varunnathu idakkaala report-um UC-yum kazhinjaanu. Aadya divasam muthal oro chelavinteyum bill sookshikkuka. Ningal bills evideyaanu sookshikkunnathu?")

# faq: a founder plans the whole product on grant money; KSUM grants need the founder's own margin money
duo("md060", "idea_stage", "A", "cafe", "\"ഗ്രാന്റ് കിട്ടിയാൽ\nഎന്റെ കയ്യിൽ നിന്ന്\nഒന്നും വേണ്ട\"", [
 ("V","wide","ആൽവിനേ, ഗ്രാന്റ് കിട്ടിയാൽ കോഫി സബ്സ്ക്രിപ്ഷൻ ആപ്പ് മുഴുവൻ അതുകൊണ്ട് ചെയ്യാം. എന്റെ കയ്യിൽ നിന്ന് ഒന്നും വേണ്ട."),
 ("A","A","റോഷാ, അങ്ങനെയല്ല. KSUM ഗ്രാന്റുകൾക്ക് ഫൗണ്ടറുടെ സ്വന്തം മാർജിൻ മണി വേണം."),
 ("V","V","മാർജിൻ മണി? അതെത്ര?"),
 ("A","A","പ്രോജക്റ്റിൽ നീ ഇടേണ്ട സ്വന്തം പങ്ക്. ഐഡിയ ഗ്രാന്റിൽ 10% മുതൽ സ്കെയിൽ-അപ്പിൽ 50% വരെ. ഇപ്പോഴത്തെ കോൾ നോക്കണം."),
 ("V","wide","ഗ്രാന്റ് ഒരു കൈ. മറ്റേ കൈ നമ്മുടേതാ.")],
 "മാർജിൻ മണി:\n10% മുതൽ 50% വരെ സ്വന്തം", CTA_GRANT, theme="faq",
 cap_ml="KSUM ഗ്രാന്റ് കിട്ടിയാൽ സ്വന്തം പൈസ വേണ്ട എന്ന് കരുതിയോ? ഫൗണ്ടർ സ്വന്തം മാർജിൻ മണി (പ്രോജക്റ്റിലെ സ്വന്തം പങ്ക്) ഇടണം: ഐഡിയ ഗ്രാന്റിൽ 10% മുതൽ സ്കെയിൽ-അപ്പ് ഗ്രാന്റിൽ 50% വരെ. ഇപ്പോഴത്തെ കോൾ എപ്പോഴും നോക്കുക. നിങ്ങളുടെ പങ്ക് മാറ്റിവെച്ചോ?",
 cap_en="Think a KSUM grant means none of your own money? The founder puts in margin money (their own share of the project): from 10% for the idea grant up to 50% for scale-up. Always check the live call. Have you set your share aside?",
 cap_mg="KSUM grant kittiyaal swantham paisa venda ennu karuthiyo? Founder swantham margin money (project-ile swantham panku) idanam: idea grant-il 10% muthal scale-up grant-il 50% vare. Ippozhathe call eppozhum nokkuka. Ningalude panku maattivecho?")

# crm (invented): a hostel-room founder wants to pay herself a salary from the grant
duo("md061", "campus", "B", "hostel", "\"ഗ്രാന്റിൽ നിന്ന്\nഎനിക്ക് മാസം\nശമ്പളം എടുക്കാം\"", [
 ("A","wide","സഞ്ജൂ, ഗ്രാന്റ് വന്നാൽ ജോലി വിട്ട് ഫുൾടൈം ആകാം. എനിക്കുള്ള ശമ്പളം ഗ്രാന്റിൽ നിന്ന് എടുക്കാം."),
 ("V","V","അലീനേ, അത് നടക്കില്ല. KSUM ഗ്രാന്റ് ഫൗണ്ടർമാരുടെ ശമ്പളത്തിനും വാടകയ്ക്കും ഉപയോഗിക്കാൻ പറ്റില്ല."),
 ("A","A","പിന്നെ എന്തിനാ ഉപയോഗിക്കുക?"),
 ("V","V","പ്രോജക്റ്റിന്റെ ജോലിക്ക്, കോളിൽ പറയുന്ന ചെലവുകൾക്ക്. നിന്റെ ജീവിതച്ചെലവിന് വേറെ പ്ലാൻ വേണം."),
 ("A","wide","ഗ്രാന്റ് ഉൽപ്പന്നത്തിന്. എന്റെ ചോറിന് എന്റെ പ്ലാൻ.")],
 "ഗ്രാന്റിൽ നിന്ന്\nഫൗണ്ടർ ശമ്പളം ഇല്ല", CTA_KSUM, theme="crm",
 cap_ml="KSUM ഗ്രാന്റിൽ നിന്ന് സ്വന്തം ശമ്പളം എടുക്കാമെന്ന് കരുതി ജോലി വിടാൻ പ്ലാനുണ്ടോ? KSUM ഗ്രാന്റുകൾ ഫൗണ്ടർമാരുടെ ശമ്പളത്തിനോ വാടകയ്ക്കോ ഉപയോഗിക്കാൻ പറ്റില്ല. ജീവിതച്ചെലവിന് വേറെ പ്ലാൻ ആദ്യം ഉറപ്പാക്കുക. ജോലി വിടും മുമ്പ് ഇത് അറിഞ്ഞിരുന്നോ?",
 cap_en="Planning to quit your job and pay yourself from a KSUM grant? KSUM grants cannot pay founder salaries or rent. Sort out your living costs with a separate plan first. Did you know this before resigning?",
 cap_mg="KSUM grant-il ninnu swantham shambalam edukkaamennu karuthi joli vidaan plan undo? KSUM grants founders-inte shambalathino vaadakaykko upayogikkaan pattilla. Jeevitha-chelavinu vere plan aadyam urappaakkuka. Joli vidum munpu ithu arinjirunno?")

# faq: a balcony-workshop founder budgets the new office's rent from the grant
duo("md062", "women_founder", "A", "balcony", "പുതിയ ഓഫീസ്.\nഒരു വർഷത്തെ വാടക\nഗ്രാന്റിൽ നിന്ന്?", [
 ("A","wide","വിവേകേ, ഗ്രാന്റ് വന്നാൽ നഗരത്തിൽ ഒരു ഓഫീസ് എടുക്കാം. ഒരു വർഷത്തെ വാടക അതിൽ നിന്ന് കൊടുക്കാം."),
 ("V","V","അമ്മൂ, വാടക ഗ്രാന്റിൽ നിന്ന് പറ്റില്ല. KSUM ഗ്രാന്റ് വാടകയ്ക്കും ഫൗണ്ടർ ശമ്പളത്തിനും ഉപയോഗിക്കരുത്."),
 ("A","A","അയ്യോ, ബജറ്റിൽ പകുതിയും വാടകയാ!"),
 ("V","V","എങ്കിൽ ബജറ്റ് ഇപ്പോഴേ മാറ്റി എഴുത്. അല്ലെങ്കിൽ UC-യിൽ, അതായത് ചെലവിന്റെ കണക്കിൽ, കുടുങ്ങും."),
 ("A","wide","ബാൽക്കണി തന്നെ തൽക്കാലം നല്ല ഓഫീസാ.")],
 "ഗ്രാന്റ് വാടകയ്ക്കല്ല", CTA_KSUM, theme="faq",
 cap_ml="KSUM ഗ്രാന്റ് ബജറ്റിൽ ഓഫീസ് വാടക എഴുതിയിട്ടുണ്ടോ? KSUM ഗ്രാന്റുകൾ വാടകയ്ക്കോ ഫൗണ്ടർ ശമ്പളത്തിനോ ഉപയോഗിക്കാൻ പറ്റില്ല. ബജറ്റ് ഇപ്പോഴേ തിരുത്തുക, അല്ലെങ്കിൽ ചെലവിന്റെ കണക്ക് (യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ്) കൊടുക്കുമ്പോൾ കുടുങ്ങും. നിങ്ങളുടെ ബജറ്റിൽ ഏറ്റവും വലിയ ചെലവ് ഏതാണ്?",
 cap_en="Is office rent written into your KSUM grant budget? KSUM grants cannot pay rent or founder salaries. Fix the budget now, or it will stall when you file the utilisation certificate. What is the biggest line in your budget?",
 cap_mg="KSUM grant budget-il office vaadaka ezhuthiyittundo? KSUM grants vaadakaykko founder shambalathino upayogikkaan pattilla. Budget ippozhe thiruthuka, allenkil chelavinte kanakku (utilisation certificate) kodukkumpol kudungum. Ningalude budget-il ettavum valiya chelavu ethaanu?")

# faq: an idea-grant founder expects the next grant in full on top; later grants pay only the balance of one overall cap
duo("md063", "kerala_registered", "B", "metro", "ഐഡിയ ഗ്രാന്റ് കിട്ടി.\nഇനി അടുത്ത ഗ്രാന്റ്\nമുഴുവനും കൂടെ?", [
 ("V","wide","അഞ്ജലീ, ഐഡിയ ഗ്രാന്റ് കഴിഞ്ഞു. ഇനി പ്രൊഡക്റ്റൈസേഷൻ ഗ്രാന്റ് മുഴുവനും അതിന് മുകളിൽ കിട്ടുമല്ലോ?"),
 ("A","A","കിരണേ, അങ്ങനെ കൂട്ടാൻ പറ്റില്ല. KSUM ഗ്രാന്റുകൾക്ക് ഒരു ആകെ പരിധിയുണ്ട്."),
 ("V","V","അപ്പോ?"),
 ("A","A","പിന്നീടുള്ള ഗ്രാന്റുകൾ ആ പരിധിയിൽ ബാക്കിയുള്ള തുക മാത്രം തരും. കിട്ടിയത് ആ പരിധിയിൽ നിന്ന് കുറയും."),
 ("V","wide","മെട്രോ കാർഡ് പോലെ. ഓരോ യാത്രയും ബാലൻസിൽ നിന്നാ.")],
 "ഗ്രാന്റുകൾക്ക് ഒരു\nആകെ പരിധി", CTA_GRANT, theme="faq",
 cap_ml="ഓരോ KSUM ഗ്രാന്റും വെവ്വേറെ മുഴുവനായി കിട്ടുമെന്ന് കരുതിയോ? ഐഡിയ, പ്രൊഡക്റ്റൈസേഷൻ, മാർക്കറ്റ് ആക്സിലറേഷൻ, സ്കെയിൽ-അപ്പ് ഗ്രാന്റുകൾക്ക് ഒരു ആകെ പരിധിയുണ്ട്; പിന്നീടുള്ളവ അതിൽ ബാക്കിയുള്ളത് മാത്രം. പ്ലാൻ അതനുസരിച്ച് എഴുതുക. നിങ്ങൾ ഏത് ഘട്ടത്തിലാണ്?",
 cap_en="Think each KSUM grant comes in full on its own? The idea, productisation, market-acceleration and scale-up grants share one overall cap, and later grants pay only the balance. Plan with that in mind. Which stage are you at?",
 cap_mg="Oro KSUM grant-um vevvere muzhuvanaayi kittumennu karuthiyo? Idea, productisation, market acceleration, scale-up grants-nu oru aake paridhiyundu; pinneedullava athil baakkiyullathu maathram. Plan athanusarichu ezhuthuka. Ningal ethu ghattathilaanu?")

# faq: a founder plans to treat the KSUM seed fund as free money; it is a soft loan
duo("md064", "kerala_registered", "A", "bank", "\"സീഡ് ഫണ്ട് കിട്ടിയാൽ\nതിരിച്ചു കൊടുക്കേണ്ട\"\nശരിയാണോ?", [
 ("V","wide","ശ്രുതീ, KSUM സീഡ് ഫണ്ട് കിട്ടിയാൽ ഗ്രാന്റ് പോലെ ആണല്ലോ, തിരിച്ചു കൊടുക്കേണ്ടല്ലോ?"),
 ("A","A","മനോജേ, തെറ്റ്. KSUM സീഡ് ഫണ്ട് ഗ്രാന്റല്ല, സോഫ്റ്റ് ലോൺ ആണ്."),
 ("V","V","സോഫ്റ്റ് ലോൺ എന്നാൽ?"),
 ("A","A","സാധാരണ ലോണിനെക്കാൾ എളുപ്പമുള്ള നിബന്ധനകളുള്ള ലോൺ. പക്ഷേ ലോൺ തന്നെ, തിരിച്ചടയ്ക്കണം. ഔദ്യോഗിക പേജിൽ ഇപ്പോൾ 'ഉടൻ വരുന്നു' എന്നാ."),
 ("V","wide","പേരിൽ ഫണ്ട്. കണക്കിൽ ലോൺ.")],
 "KSUM സീഡ് ഫണ്ട്\n= ലോൺ, ഗ്രാന്റല്ല", CTA_KSUM, theme="faq",
 cap_ml="KSUM സീഡ് ഫണ്ട് തിരിച്ചു കൊടുക്കേണ്ട പൈസ ആണെന്ന് കരുതിയോ? അത് ഗ്രാന്റല്ല, സോഫ്റ്റ് ലോൺ ആണ് (എളുപ്പമുള്ള നിബന്ധനകളുള്ള ലോൺ, തിരിച്ചടയ്ക്കണം). 2026 നവംബർ 29-ന് ഔദ്യോഗിക പേജിൽ ഇത് 'coming soon' എന്നാണ് കാണിച്ചത്. നിങ്ങൾ ഇത് ഗ്രാന്റ് ആയാണോ കേട്ടത്?",
 cap_en="Think the KSUM seed fund never has to be paid back? It is not a grant but a soft loan (a loan on easier terms, still repaid). On 29 Nov 2026 the official page showed it as 'coming soon'. Did you hear it called a grant?",
 cap_mg="KSUM seed fund thirichu kodukkenda paisa aanennu karuthiyo? Athu grant-alla, soft loan aanu (eluppamulla nibandhanakalulla loan, thirichadaykkanam). 2026 November 29-nu official page-il ithu 'coming soon' ennaanu kaanichathu. Ningal ithu grant aayaano kettathu?")

# faq: an old video says "apply for the Startup India Seed Fund"; SISFS closed to new applications on 31 May 2026
duo("md065", "idea_stage", "A", "railway", "പഴയ വീഡിയോ:\n\"സീഡ് ഫണ്ടിന്\nഇപ്പോൾ അപേക്ഷിക്കൂ\"", [
 ("V","wide","ഷീബേ, ട്രെയിനിൽ ഇരുന്ന് ഒരു വീഡിയോ കണ്ടു. സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ടിന് ഇപ്പോൾ അപേക്ഷിക്കാം എന്ന്."),
 ("A","A","ദിനേശേ, ആ വീഡിയോ എന്നത്തേതാ? സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട് സ്കീം 2026 മേയ് 31-ന് പുതിയ അപേക്ഷകൾ നിർത്തി."),
 ("V","V","അപ്പോ സീഡ് ഫണ്ട് എന്ന് കേട്ടാൽ എല്ലാം ഒന്നല്ല?"),
 ("A","A","അല്ല. KSUM-ന്റെ സീഡ് ഫണ്ട് വേറെ, അതൊരു സോഫ്റ്റ് ലോൺ ആണ്. ഏത് സ്കീമായാലും ഇപ്പോഴത്തെ ഔദ്യോഗിക പേജ് നോക്കണം."),
 ("V","wide","ട്രെയിൻ ടൈംടേബിൾ പോലെ. പഴയത് നോക്കിയാൽ വണ്ടി പോയിട്ടുണ്ടാകും.")],
 "SISFS: പുതിയ അപേക്ഷ\n2026 മേയ് 31-ന് നിർത്തി", CTA_KSUM, theme="faq",
 cap_ml="സീഡ് ഫണ്ടിന് അപേക്ഷിക്കാൻ പറയുന്ന പഴയ വീഡിയോ കണ്ടോ? സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട് സ്കീം (SISFS) 2026 മേയ് 31-ന് പുതിയ അപേക്ഷകൾ നിർത്തി. KSUM-ന്റെ സീഡ് ഫണ്ട് വേറെയാണ്, അതൊരു സോഫ്റ്റ് ലോൺ. ഏത് സ്കീമിനും ഇപ്പോഴത്തെ ഔദ്യോഗിക പേജ് നോക്കുക. നിങ്ങൾ കണ്ട വീഡിയോ എന്നത്തേതാണ്?",
 cap_en="Saw an old video telling you to apply for the seed fund? The Startup India Seed Fund Scheme (SISFS) closed to new applications on 31 May 2026. KSUM's seed fund is a different thing, and it is a soft loan. For any scheme, check the live official page. How old was the video you saw?",
 cap_mg="Seed fund-inu apekshikkaan parayunna pazhaya video kando? Startup India Seed Fund Scheme (SISFS) 2026 May 31-nu puthiya apekshakal nirthi. KSUM-inte seed fund vereyaanu, athoru soft loan. Ethu scheme-inum ippozhathe official page nokkuka. Ningal kanda video ennathethaanu?")
