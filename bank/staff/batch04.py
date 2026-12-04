# staff batch 04 (4 Dec, 08:17 refill, helper B): 4 3D reels, SHORT format (3 Dec rule). Thinnest CURRICULUM staff angles first:
# 3 pay and the 50% wages rule in the letter, 7 training bond = reasonable compensation, 8 consultant agreement for a freelance writer, 10 fix-it: ex-staff joins a rival.
# Facts only from topics.FACTS_STAFF. General information; never promise a clause will be enforced; no salary figures, stamp duty or prices; disputes to a labour-law professional.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CS, CO = topics.CTA_STAFF, topics.CTA_OFFERLETTER

# new (angle 3): the letter shows one total pay figure; nothing says what counts as wages
duo("sad020", "first_hire", "A", "handloom", "ശമ്പളത്തിൽ 50%\nനിയമം: ലെറ്ററിൽ\nഎഴുതിയോ?", [
 ("A", "wide", "ജോബീ, പുതിയ ഡിസൈനറുടെ ലെറ്ററിൽ ആകെ ശമ്പളം മാത്രം. ബേസിക്, അലവൻസ് ഒന്നും പിരിച്ചില്ല."),
 ("V", "V", "ഫർഹാനേ, ലേബർ കോഡിൽ അലവൻസ് ശമ്പളത്തിന്റെ പകുതി കടന്നാൽ, കൂടിയത് വേതനത്തിൽ തിരികെ ചേർക്കും."),
 ("A", "A", "അപ്പോ ലെറ്ററിൽ എന്ത് എഴുതണം?"),
 ("V", "wide", "ബേസിക്കും ഓരോ അലവൻസും വെവ്വേറെ. കണക്ക് ഒരു സി.എയെക്കൊണ്ട് നോക്കിക്ക്.")],
 "ആകെ തുക പോരാ,\nഓരോ ഭാഗവും എഴുതൂ", CO, theme="faq", names=("ഫർഹാന", "ജോബി"),
 cap_ml="ലേബർ കോഡുകൾ (21 നവംബർ 2025 മുതലുള്ള പുതിയ തൊഴിൽ നിയമങ്ങൾ) പ്രകാരം അലവൻസുകൾ ശമ്പളത്തിന്റെ 50% കടന്നാൽ, കൂടിയ ഭാഗം വേതന കണക്കുകളിൽ തിരികെ ചേർക്കും. അതുകൊണ്ട് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ആകെ തുക മാത്രം പോരാ: ബേസിക്കും ഓരോ അലവൻസും വെവ്വേറെ എഴുതുക, കണക്ക് ഒരു സിഎയെക്കൊണ്ട് നോക്കിക്കുക. നിങ്ങളുടെ ലെറ്ററിൽ ശമ്പളം പിരിച്ച് എഴുതിയിട്ടുണ്ടോ?",
 cap_en="Under the Labour Codes (the new labour laws in force from 21 Nov 2025), allowances above 50% of pay are added back for wage calculations. So one total figure in the appointment letter isn't enough: write basic and each allowance separately and have a CA check the numbers. Does your letter split the pay?",
 cap_mg="Labour Codes (21 November 2025 muthalulla puthiya thozhil niyamangal) prakaaram allowance-ukal shambalatthinte 50% kadannaal, koodiya bhaagam vethana kanakkukalil thirike cherkkum. Athukondu appointment letter-il aake thuka maathram poraa: basic-um oro allowance-um vevvere ezhuthuka, kanakku oru CA-yekkondu nokkikkuka. Ningalude letter-il shambalam piricchu ezhuthiyittundo?")

# new (angle 7): a mechanic sent on a company-paid course is leaving next month
duo("sad021", "training_bond", "B", "garage", "കോഴ്സിന് അയച്ച\nമെക്കാനിക്ക് അടുത്ത\nമാസം പോകുന്നു", [
 ("V", "wide", "അഞ്ജനേ, കമ്പനി ചെലവിൽ ഇലക്ട്രിക് വണ്ടി കോഴ്സിന് അയച്ച മെക്കാനിക്ക് പോകുന്നു."),
 ("A", "A", "വിപിനേ, ബോണ്ടിൽ എഴുതിയ വലിയ തുക മുഴുവൻ കിട്ടും എന്ന് കരുതണ്ട."),
 ("V", "V", "അപ്പോ ഒന്നും കിട്ടില്ലേ?"),
 ("A", "wide", "സെക്ഷൻ 74 പ്രകാരം കോടതി നോക്കുന്നത് ന്യായമായ നഷ്ടപരിഹാരം, കോഴ്സിന്റെ യഥാർത്ഥ ചെലവ് പോലെ.")],
 "ബോണ്ടിലെ തുകയല്ല,\nകോഴ്സിന്റെ ബില്ല്", CO, theme="faq", names=("അഞ്ജന", "വിപിൻ"),
 cap_ml="ട്രെയിനിംഗ് ബോണ്ട് അഥവാ \"പോയാൽ തുക അടയ്ക്കണം\" എന്ന വരി എഴുതിയ തുക മുഴുവൻ താനേ നടപ്പാകില്ല. കോൺട്രാക്ട് ആക്ടിലെ സെക്ഷൻ 74 പ്രകാരം കോടതികൾ ന്യായമായ നഷ്ടപരിഹാരം മാത്രമേ അനുവദിക്കൂ, ഉദാഹരണത്തിന് ട്രെയിനിംഗിന്റെ യഥാർത്ഥ ചെലവ്; അതിനാൽ ബില്ലുകൾ സൂക്ഷിക്കുക. പൊതുവായ വിവരം മാത്രം, തർക്കത്തിൽ ഒരു ലേബർ നിയമ വിദഗ്ധനെ കാണുക. നിങ്ങളുടെ ബോണ്ടിൽ എത്ര എഴുതി?",
 cap_en="A training bond, the 'pay us if you leave' line, isn't automatically enforceable for the full figure. Under Section 74 of the Contract Act, courts allow only reasonable compensation, for example the actual training cost, so keep the bills. General information only; for a dispute, see a labour-law professional. What does your bond say?",
 cap_mg="Training bond athavaa \"poyaal thuka adaykkanam\" enna vari ezhuthiya thuka muzhuvan thaane nadappaakilla. Contract Act-ile section 74 prakaaram kodathikal nyaayamaaya nashtaparihaaram maathrame anuvadikkoo, udaaharanatthinu training-inte yathaarththa chelavu; athinaal bill-ukal sookshikkuka. Pothuvaaya vivaram maathram, tharkkatthil oru labour niyama vidagdhane kaanuka. Ningalude bond-il ethra ezhuthi?")

# new (angle 8): a freelance writer put the 40 blogs he wrote for the company on his own site
duo("sad022", "consultant_intern", "A", "hostel", "40 ബ്ലോഗ് എഴുതിയ\nഫ്രീലാൻസർ:\n\"ഇത് എന്റേതാ\"", [
 ("A", "wide", "ആഷിക്കേ, ഫ്രീലാൻസ് എഴുത്തുകാരൻ നമുക്ക് എഴുതിയ 40 ബ്ലോഗും അവന്റെ സൈറ്റിൽ ഇട്ടു!"),
 ("V", "V", "സൽമേ, അവന് കൺസൾട്ടന്റ് എഗ്രിമെന്റ് വേണമായിരുന്നു. നമ്മൾ ഒന്നും എഴുതി വാങ്ങിയില്ല."),
 ("A", "A", "അതിൽ എന്തൊക്കെ വേണം?"),
 ("V", "wide", "എന്ത് പണി, എപ്പോൾ പണം, എഴുതിയതിന്റെ ഐപി അതായത് ഉടമസ്ഥത കമ്പനിക്ക്. ആദ്യം ഒപ്പ്.")],
 "ഫ്രീലാൻസർക്കും\nകടലാസ് വേണം", CS, theme="new", names=("സൽമ", "ആഷിക്"),
 cap_ml="ഫ്രീലാൻസർക്കും കൺസൾട്ടന്റിനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ അല്ല, വേറെ കൺസൾട്ടന്റ് എഗ്രിമെന്റ് വേണം: പണിയുടെ പരിധി, പണം നൽകുന്ന രീതി, ചെയ്ത പണിയുടെ ഐപി (ബൗദ്ധിക സ്വത്ത്: എഴുത്ത്, ഡിസൈൻ, കോഡ്) കമ്പനിക്ക് എന്ന കൈമാറ്റം. പണി തുടങ്ങും മുമ്പ് ഒപ്പിടുക. നിങ്ങളുടെ ഫ്രീലാൻസർമാർക്ക് എഗ്രിമെന്റ് ഉണ്ടോ?",
 cap_en="Freelancers and consultants need a separate consultant agreement, not an appointment letter: scope of work, how they're paid, and an assignment of the IP (intellectual property: writing, designs, code) to the company. Sign it before the work starts. Do your freelancers have one?",
 cap_mg="Freelancer-kkum consultant-inum appointment letter alla, vere consultant agreement venam: paniyude paridhi, panam nalkunna reethi, cheytha paniyude IP (bauddhika swatthu: ezhutthu, design, code) company-kku enna kaimaattam. Pani thudangum mumbu oppiduka. Ningalude freelancer-maarkku agreement undo?")

# new (angle 10, fix-it): the old wedding planner joined a rival; the owner wants to sue on the non-compete
duo("sad023", "staff_left", "B", "weddinghall", "പോയ പ്ലാനർ\nഎതിരാളിയുടെ കൂടെ.\nകേസ് കൊടുക്കണോ?", [
 ("V", "wide", "ഡെയ്സീ, നമ്മുടെ പഴയ പ്ലാനർ എതിരാളിയുടെ കൂടെ ചേർന്നു. ലെറ്ററിൽ നോൺ-കോംപീറ്റ് ഉണ്ട്!"),
 ("A", "A", "ശ്രീനാഥേ, ജോലി വിട്ട ശേഷമുള്ള നോൺ-കോംപീറ്റ് സെക്ഷൻ 27 പ്രകാരം പൊതുവെ സാധുവല്ല."),
 ("V", "V", "അപ്പോ ഒന്നും ചെയ്യാനില്ലേ?"),
 ("A", "wide", "ക്ലയന്റ് ലിസ്റ്റോ ഡിസൈനുകളോ കൊണ്ടുപോയോ എന്ന് നോക്ക്. പിന്നെ ലേബർ നിയമ വിദഗ്ധനെ കാണ്.")],
 "ദേഷ്യം അല്ല,\nരേഖകൾ നോക്കൂ", CO, theme="faq", names=("ഡെയ്സി", "ശ്രീനാഥ്"),
 cap_ml="ജോലി വിട്ട ആൾ എതിരാളിയുടെ കൂടെ ചേർന്നോ? ജോലി കഴിഞ്ഞുള്ള നോൺ-കോംപീറ്റ് (എതിരാളിയുടെ കൂടെ പോകരുത് എന്ന വരി) കോൺട്രാക്ട് ആക്ടിലെ സെക്ഷൻ 27 പ്രകാരം പൊതുവെ സാധുവല്ല. ദേഷ്യത്തിൽ നോട്ടീസ് അയക്കും മുമ്പ് രഹസ്യ വിവരങ്ങളോ കമ്പനിയുടെ പണിയോ കൊണ്ടുപോയോ എന്ന് നോക്കുക, ഒരു ലേബർ നിയമ വിദഗ്ധനെ കാണുക. ഇനി രഹസ്യ വരിയും ഐപി കൈമാറ്റവുമാണ് സംരക്ഷണം. പൊതുവായ വിവരം മാത്രം. ഇങ്ങനെ സംഭവിച്ചിട്ടുണ്ടോ?",
 cap_en="Did a former employee join a rival? Post-employment non-competes are generally void under Section 27 of the Contract Act. Before sending an angry notice, check whether confidential information or the company's work went with them, and see a labour-law professional. Going forward, confidentiality and IP assignment are your protection. General information only. Has this happened to you?",
 cap_mg="Joli vitta aal ethiraaliyude koode chernno? Joli kazhinjulla non-compete (ethiraaliyude koode pokaruthu enna vari) Contract Act-ile section 27 prakaaram pothuve saadhuvalla. Deshyatthil notice ayakkum mumbu rahasya vivarangalo company-ude paniyo kondupoyo ennu nokkuka, oru labour niyama vidagdhane kaanuka. Ini rahasya variyum IP kaimaattavumaanu samrakshanam. Pothuvaaya vivaram maathram. Ingane sambhavichittundo?")
