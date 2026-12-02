# team batch 03 (3 Dec): 6 3D reels. Facts only from topics.FACTS_TEAM. Curriculum: glossary explainers (Internal Committee,
# relieving vs experience letter), 11 disputes to a labour lawyer, then second reels from new situations: 3 wages within two working
# days on dismissal, 5 HR policy on phones and data, 1 POSH count includes part-time staff.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CP, CE = topics.CTA_POSH, topics.CTA_EXIT

# explainer: What is the Internal Committee (IC)?
duo('wxd011', 'posh_ten', 'A', 'office', '"ഐസി ഉണ്ടോ?"\nഎന്ന് ഓഡിറ്റർ.\nഐസ്ക്രീം ആണോ?', [
 ('V', 'V', 'ശ്വേതേ, "പോഷ് ഐസി ഉണ്ടോ" എന്ന് ഓഡിറ്റർ ചോദിച്ചു. ഐസ്ക്രീം അല്ലല്ലോ, അതെന്താ?'),
 ('A', 'A', 'ഹരീ, ഐസി എന്നാൽ ഇന്റേണൽ കമ്മിറ്റി: ജോലിസ്ഥലത്തെ ലൈംഗിക പീഡന പരാതികൾ കേൾക്കുന്ന സമിതി. പത്തോ കൂടുതലോ ജീവനക്കാരെങ്കിൽ നിർബന്ധം.'),
 ('V', 'V', 'അതിൽ ആരൊക്കെ വേണം?'),
 ('A', 'A', 'നയിക്കാൻ ഒരു സീനിയർ വനിത, കൂടെ പുറത്ത് നിന്ന് ഒരു അംഗം. ഉണ്ടാക്കിയില്ലെങ്കിൽ 50,000 രൂപ വരെ പിഴ.'),
 ('V', 'wide', 'പേര് ചെറുത്, ചുമതല വലുത്.'),
 ('A', 'wide', 'ഹരീ, കമ്മിറ്റി ഉണ്ടെങ്കിലേ സ്റ്റാഫിന് പറയാൻ ധൈര്യം.')],
 'പേര് ചെറുത്,\nചുമതല വലുത്', CP, names=('ശ്വേത', 'ഹരി'), theme='faq',
 cap_ml='ഐസി എന്നാൽ ഇന്റേണൽ കമ്മിറ്റി: പോഷ് നിയമപ്രകാരം ജോലിസ്ഥലത്തെ ലൈംഗിക പീഡന പരാതികൾ കേൾക്കുന്ന സമിതി. പത്തോ കൂടുതലോ ജീവനക്കാരുണ്ടെങ്കിൽ നിർബന്ധം; ഒരു സീനിയർ വനിത നയിക്കണം, പുറത്ത് നിന്ന് ഒരു അംഗവും വേണം. ഉണ്ടാക്കിയില്ലെങ്കിൽ 50,000 രൂപ വരെ പിഴ. നിങ്ങളുടെ ഓഫീസിൽ ഐസി ഉണ്ടോ?',
 cap_en='The IC is the Internal Committee: under the POSH law it hears workplace sexual harassment complaints. It is mandatory with 10 or more employees, led by a senior woman, with one external member; not forming it can mean a fine of up to Rs 50,000. Does your workplace have an IC?',
 cap_mg='IC ennaal Internal Committee: POSH niyamaprakaaram joli sthalathe laingika peedana paraathikal kelkkunna samithi. Patho kooduthalo jeevanakkaarundenkil nirbandham; oru senior vanitha nayikkanam, purathu ninnu oru amgavum venam. Undaakkiyillenkil 50,000 roopa vare pizha. Ningalude office-il IC undo?')

# explainer: relieving letter vs experience letter
duo('wxd012', 'resignation', 'B', 'library', 'റിലീവിംഗ് ലെറ്ററും\nഎക്സ്പീരിയൻസ് ലെറ്ററും\nഒന്നാണോ?', [
 ('V', 'V', 'ശരണ്യേ, പോകുന്ന സ്റ്റാഫ് രണ്ട് ലെറ്റർ ചോദിക്കുന്നു: റിലീവിംഗും എക്സ്പീരിയൻസും. ഒന്ന് പോരേ?'),
 ('A', 'A', 'സനലേ, റിലീവിംഗ് ലെറ്റർ ആൾ ശരിയായി ജോലി വിട്ടു എന്നതിന്റെ തെളിവ്. എക്സ്പീരിയൻസ് ലെറ്ററിൽ റോളും ജോലി ചെയ്ത കാലവും.'),
 ('V', 'V', 'എപ്പോൾ കൊടുക്കണം?'),
 ('A', 'A', 'അവസാന ദിവസം. അന്ന് തന്നെ ലാപ്ടോപ്പ്, ഡാറ്റ, അക്കൗണ്ട് ആക്സസ് എല്ലാം തിരികെ വാങ്ങുക.'),
 ('V', 'wide', 'നല്ല പിരിയൽ, നല്ല ഓർമ്മ.'),
 ('A', 'wide', 'സനലേ, രണ്ട് ലെറ്റർ, ഒരു നല്ല യാത്രയയപ്പ്.')],
 'രണ്ട് ലെറ്റർ,\nനല്ല യാത്രയയപ്പ്', CE, names=('ശരണ്യ', 'സനൽ'), theme='faq',
 cap_ml='റിലീവിംഗ് ലെറ്റർ ജീവനക്കാരൻ ശരിയായി ജോലി വിട്ടു എന്നതിന്റെ തെളിവ്; എക്സ്പീരിയൻസ് ലെറ്ററിൽ റോളും ജോലി ചെയ്ത കാലവും. രണ്ടും അവസാന ദിവസം കൊടുക്കൂ, അന്ന് തന്നെ ലാപ്ടോപ്പും ഡാറ്റയും ആക്സസും തിരികെ വാങ്ങൂ. നിങ്ങൾ രണ്ടും കൊടുക്കാറുണ്ടോ?',
 cap_en='A relieving letter proves an employee left properly; an experience letter states the role and the period worked. Give both on the last day, and recover the laptop, data and account access the same day. Do you give both?',
 cap_mg='Relieving letter jeevanakkaaran shariyaayi joli vittu ennathinte theliv; experience letter-il role-um joli cheytha kaalavum. Randum avasaana divasam kodukku, annu thanne laptop-um data-yum access-um thirike vaangu. Ningal randum kodukkaarundo?')

# 11 disputes: legal notice from a former employee
duo('wxd013', 'warning_process', 'A', 'home', 'പോയ സ്റ്റാഫിന്റെ\nവക്കീൽ നോട്ടീസ്.\nവാട്സാപ്പിൽ മറുപടി?', [
 ('V', 'V', 'ശ്രുതീ, പഴയ സ്റ്റാഫ് വക്കീൽ നോട്ടീസ് അയച്ചു. അവന് വാട്സാപ്പിൽ നല്ല ഒരു മറുപടി ഇട്ടാലോ?'),
 ('A', 'A', 'ഷഫീഖേ, വേണ്ട. ദേഷ്യത്തിൽ അയക്കുന്ന മെസേജ് പിന്നീട് നിങ്ങൾക്കെതിരെ വരാം. നോട്ടീസ് ഒരു ലേബർ വക്കീലിനെ കാണിക്ക്.'),
 ('V', 'V', 'അതുവരെ ഞാൻ എന്ത് ചെയ്യും?'),
 ('A', 'A', 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, ശമ്പള രേഖകൾ, എഴുതിയ വാണിംഗുകൾ, രാജിക്കത്ത്: എല്ലാം ഒരു ഫോൾഡറിൽ എടുത്ത് വെക്ക്.'),
 ('V', 'wide', 'എഴുതി വെച്ചതാണ് എന്റെ ഭാഗം പറയുക.'),
 ('A', 'wide', 'ഷഫീഖേ, ദേഷ്യം മാറ്റി വെക്കൂ, രേഖ എടുക്കൂ.')],
 'ദേഷ്യം മാറ്റൂ,\nരേഖ എടുക്കൂ', CE, names=('ശ്രുതി', 'ഷഫീഖ്'), theme='faq',
 cap_ml='പഴയ സ്റ്റാഫിന്റെ വക്കീൽ നോട്ടീസ് കിട്ടിയാൽ വാട്സാപ്പിൽ തർക്കിക്കരുത്; ഒരു ലേബർ വക്കീലിനെ കാണിക്കൂ. അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, ശമ്പള രേഖകൾ, വാണിംഗുകൾ, രാജിക്കത്ത് ഒരുമിച്ച് എടുത്ത് വെക്കൂ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ സ്റ്റാഫ് രേഖകൾ ഒരിടത്താണോ?',
 cap_en="If a former employee sends a legal notice, don't argue on WhatsApp; show it to a labour lawyer. Gather the appointment letter, pay records, written warnings and the resignation letter in one place. General information, not legal advice. Are your staff records in one place?",
 cap_mg='Pazhaya staff-inte vakkeel notice kittiyaal WhatsApp-il tharkkikkaruthu; oru labour vakkeeline kaanikku. Appointment letter, shambala rekhakal, warning-ukal, raajikkathu orumichu eduthu vekku. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude staff rekhakal oridathaano?')

# 3 full and final: wages within two working days after a dismissal too
duo('wxd014', 'final_settlement', 'B', 'gym', '"പിരിച്ചുവിട്ടവന്\nശമ്പളം പിന്നെ\nനോക്കാം"', [
 ('V', 'V', 'നിളേ, സ്ഥിരം വൈകി വരുന്ന ഒരാളെ ഇന്ന് പിരിച്ചുവിട്ടു. അവന്റെ ബാക്കി ശമ്പളം പിന്നെ നോക്കിയാൽ പോരേ?'),
 ('A', 'A', 'സുജിത്തേ, കോഡ് ഓൺ വേജസ്, അതായത് ശമ്പള നിയമം, പറയുന്നു: രാജിയായാലും പിരിച്ചുവിടലായാലും ബാക്കി വേജസ് രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം.'),
 ('V', 'V', 'പിരിച്ചുവിട്ടാലും അതേ നിയമമോ?'),
 ('A', 'A', 'അതെ. ഗ്രാറ്റുവിറ്റി പോലുള്ളവയ്ക്ക് അവയുടെ സമയപരിധി വേറെ. തർക്കം ഉണ്ടെങ്കിൽ ഒരു ലേബർ വക്കീലിനോട് ചോദിക്ക്.'),
 ('V', 'wide', 'ദേഷ്യം ഒന്ന്, ശമ്പളം വേറൊന്ന്.'),
 ('A', 'wide', 'സുജിത്തേ, രണ്ട് ദിവസം, മറക്കരുത്.')],
 'ദേഷ്യം ഒന്ന്,\nശമ്പളം വേറൊന്ന്', CE, names=('നിള', 'സുജിത്'), theme='faq',
 cap_ml='കോഡ് ഓൺ വേജസ് സെക്ഷൻ 17(2) പ്രകാരം രാജി, പിരിച്ചുവിടൽ, ഡിസ്മിസൽ, റിട്രഞ്ച്മെന്റ് ഏതായാലും ബാക്കി വേജസ് രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം കൊടുക്കണം. ഗ്രാറ്റുവിറ്റിക്കും മറ്റ് ചിലതിനും അവയുടെ സമയപരിധി. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങൾ എത്ര ദിവസത്തിൽ സെറ്റിൽ ചെയ്യുന്നു?',
 cap_en='Under section 17(2) of the Code on Wages, wages due on resignation, removal, dismissal or retrenchment must be paid within two working days. Gratuity and some other dues follow their own timelines. General information, not legal advice. How fast do you settle?',
 cap_mg='Code on Wages section 17(2) prakaaram raaji, pirichuvidal, dismissal, retrenchment ethaayaalum baakki wages randu pravruthi divasathinakam kodukkanam. Gratuity-kkum mattu chilathinum avayude samayaparidhi. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningal ethra divasathil settle cheyyunnu?')

# 5 written HR policy: phones and customer data
duo('wxd015', 'hr_policy', 'A', 'beach', 'സെയിൽസ് സ്റ്റാഫ് പോയി.\n300 കസ്റ്റമർ നമ്പറും\nകൂടെ പോയി', [
 ('V', 'V', 'ഗായത്രീ, സെയിൽസിലെ ആൾ രാജി വെച്ചു. മുന്നൂറ് കസ്റ്റമേഴ്സിന്റെ നമ്പറും ചാറ്റും അവന്റെ സ്വന്തം ഫോണിൽ.'),
 ('A', 'A', 'ആൽബിനേ, ടീം നിയമങ്ങൾ, അതായത് എച്ച്ആർ പോളിസി, എഴുതിയിരുന്നോ? ഫോണും ഡാറ്റയും അതിൽ വേണം.'),
 ('V', 'V', 'ആറ് പേരുള്ള ടീമിന് പോളിസിയോ?'),
 ('A', 'A', 'ചെറിയ ടീമിനും വേണം: കസ്റ്റമർ ഡാറ്റ കമ്പനി അക്കൗണ്ടിൽ മാത്രം. പോകുന്ന ദിവസം ഡാറ്റയും ആക്സസും തിരികെ.'),
 ('V', 'wide', 'നമ്പർ പോയി, പാഠം കിട്ടി.'),
 ('A', 'wide', 'ആൽബിനേ, ഡാറ്റയുടെ നിയമം ആദ്യ ദിവസം തന്നെ.')],
 'ഡാറ്റയുടെ നിയമം\nആദ്യ ദിവസം', CE, names=('ഗായത്രി', 'ആൽബിൻ'), theme='faq',
 cap_ml='എഴുതിയ എച്ച്ആർ പോളിസിയിൽ (ടീമിന്റെ നിയമങ്ങൾ) ഫോണും ഡാറ്റയും ഉൾപ്പെടുത്തൂ: കസ്റ്റമർ ഡാറ്റ കമ്പനി അക്കൗണ്ടിൽ മാത്രം. ജീവനക്കാരൻ പോകുന്ന ദിവസം ഡാറ്റയും അക്കൗണ്ട് ആക്സസും തിരികെ വാങ്ങൂ. നിങ്ങളുടെ കസ്റ്റമർ നമ്പറുകൾ ആരുടെ ഫോണിൽ?',
 cap_en="Put phones and data in your written HR policy (the team's rules): customer data stays only in company accounts. Recover data and account access on an employee's last day. Whose phone holds your customer numbers?",
 cap_mg='Ezhuthiya HR policy-il (team-inte niyamangal) phone-um data-yum ulppeduthu: customer data company account-il maathram. Jeevanakkaaran pokunna divasam data-yum account access-um thirike vaangu. Ningalude customer numbers aarude phone-il?')

# 1 POSH at 10+: part-time staff count
duo('wxd016', 'posh_ten', 'B', 'hospital', '"ആറ് ഫുൾടൈം,\nനാല് പാർട്ട് ടൈം.\nപത്ത് ആയില്ലല്ലോ"', [
 ('V', 'V', 'ദേവികേ, ക്ലിനിക്കിൽ ആറ് ഫുൾടൈം, നാല് പാർട്ട് ടൈം. പത്ത് ആയില്ലല്ലോ, പോഷ് കമ്മിറ്റി വേണ്ട.'),
 ('A', 'A', 'സലീമേ, പോഷ് എന്നാൽ ജോലിസ്ഥലത്തെ ലൈംഗിക പീഡനം തടയാനുള്ള നിയമം. എണ്ണുമ്പോൾ പാർട്ട് ടൈമും ഇന്റേണും കൂട്ടണം.'),
 ('V', 'V', 'അപ്പോൾ പത്ത് തികഞ്ഞു.'),
 ('A', 'A', 'അതെ. നിയമം എല്ലാ ജോലിസ്ഥലത്തും ബാധകം; പത്ത് ആയാൽ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധം.'),
 ('V', 'wide', 'ഹാജർ ബുക്കിലെ എല്ലാ പേരും എണ്ണണം.'),
 ('A', 'wide', 'സലീമേ, കുറച്ച് എണ്ണിയാൽ ചുമതല കുറയില്ല.')],
 'കുറച്ച് എണ്ണിയാൽ\nചുമതല കുറയില്ല', CP, names=('ദേവിക', 'സലീം'), theme='faq',
 cap_ml='പോഷ് (ജോലിസ്ഥലത്തെ ലൈംഗിക പീഡനം തടയാനുള്ള നിയമം) എല്ലാ ജോലിസ്ഥലത്തും ബാധകം. പത്തോ കൂടുതലോ ജീവനക്കാർ ആയാൽ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധം; എണ്ണുമ്പോൾ പാർട്ട് ടൈം സ്റ്റാഫും ഇന്റേണുകളും കൂട്ടണം. നിങ്ങളുടെ ടീമിൽ എല്ലാവരെയും കൂട്ടിയാൽ എത്ര?',
 cap_en='POSH (the law against sexual harassment at work) applies to every workplace. With 10 or more employees an Internal Committee is mandatory, and part-time staff and interns count. How many are you when you count everyone?',
 cap_mg='POSH (joli sthalathe laingika peedanam thadayaanulla niyamam) ella joli sthalathum baadhakam. Patho kooduthalo jeevanakkaar aayaal Internal Committee nirbandham; ennumpol part time staff-um intern-ukalum koottanam. Ningalude team-il ellaavareyum koottiyaal ethra?')
