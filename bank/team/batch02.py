# team batch 02 (1 Dec, 08:17 slot): 8 3D reels. Facts only from topics.FACTS_TEAM. Curriculum: glossary explainers (POSH, F&F,
# gratuity), 7 leave and hours, 8 appraisals, 9 notice periods, 10 relieving / experience letters, 12 mistakes.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CP, CE = topics.CTA_POSH, topics.CTA_EXIT

# explainer: What is POSH?
duo('wxd003', 'posh_ten', 'A', 'office', 'പോഷ് എന്നാൽ\nവലിയ കമ്പനികൾക്ക്\nമാത്രം?', [
 ('V', 'V', 'നേഹ, പോഷ് എന്ന് മീറ്റിംഗിൽ കേട്ടു. അത് വലിയ കമ്പനികളുടെ കാര്യമല്ലേ?'),
 ('A', 'A', 'രാഹുലേ, അല്ല. ജോലിസ്ഥലത്തെ ലൈംഗിക പീഡനം തടയാനുള്ള നിയമം. എല്ലാ ജോലിസ്ഥലത്തിനും ബാധകം.'),
 ('V', 'V', 'പിന്നെ പത്ത് പേർ എന്ന് കേട്ടത്?'),
 ('A', 'A', 'പത്തോ കൂടുതലോ ആയാൽ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധം. ഒരു മുതിർന്ന സ്ത്രീ നയിക്കണം, ഒരു പുറത്തുള്ള അംഗവും.'),
 ('V', 'wide', 'ചെറിയ ടീമിലും സുരക്ഷ വേണം.'),
 ('A', 'wide', 'എല്ലാവർക്കും.')],
 'എല്ലാ ജോലിസ്ഥലത്തും\nസുരക്ഷ', CP, theme='faq',
 cap_ml='പോഷ് എന്നാൽ ജോലിസ്ഥലത്തെ ലൈംഗിക പീഡനം തടയാനുള്ള നിയമം; എല്ലാ ജോലിസ്ഥലത്തിനും ബാധകം. പത്തോ കൂടുതലോ ജീവനക്കാർ ഉണ്ടെങ്കിൽ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധം: ഒരു മുതിർന്ന സ്ത്രീ നയിക്കണം, പുറത്തുനിന്ന് ഒരു അംഗം. നിങ്ങളുടെ ടീമിൽ ഇത് അറിയാമോ?',
 cap_en='POSH is the law against sexual harassment at work, and it applies to every workplace. With 10 or more employees an Internal Committee is mandatory, led by a senior woman, with one external member. Does your team know this?',
 cap_mg='POSH ennaal joli sthalathe laingika peedanam thadayaanulla niyamam; ella joli sthalathinum baadhakam. Patho kooduthalo jeevanakkaar undenkil Internal Committee nirbandham: oru muthirnna sthree nayikkanam, purathu ninnu oru angam. Ningalude team-il ithu ariyaamo?')

# explainer: What is full and final settlement?
duo('wxd004', 'final_settlement', 'B', 'library', 'എഫ് ആൻഡ് എഫ്\nഅടുത്ത മാസം\nതരാം', [
 ('A', 'wide', 'അനൂപേ, രാജി വെച്ച സ്റ്റാഫ് എഫ് ആൻഡ് എഫ് ചോദിക്കുന്നു. അതെന്താ?'),
 ('V', 'V', 'ഗ്രീഷ്മേ, ഫുൾ ആൻഡ് ഫൈനൽ സെറ്റിൽമെന്റ്. പോകുന്ന ആൾക്ക് കിട്ടാനുള്ളതെല്ലാം കൊടുത്ത് കണക്ക് തീർക്കൽ.'),
 ('A', 'A', 'അടുത്ത മാസം ശമ്പളത്തോടൊപ്പം കൊടുക്കാമെന്ന് വിചാരിച്ചു.'),
 ('V', 'V', 'വേജസ് ഇപ്പോൾ രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം കൊടുക്കണം. ഗ്രാറ്റുവിറ്റി പോലുള്ളവയ്ക്ക് അവരുടേതായ സമയം.'),
 ('A', 'wide', 'അവസാന ദിവസം കണക്ക് തയ്യാറാക്കാം.'),
 ('V', 'wide', 'അതാണ് വഴി.')],
 'രണ്ട് ദിവസം,\nകണക്ക് തീർക്കൂ', CE, theme='faq',
 cap_ml='എഫ് ആൻഡ് എഫ് (ഫുൾ ആൻഡ് ഫൈനൽ സെറ്റിൽമെന്റ്) എന്നാൽ പോകുന്ന സ്റ്റാഫിന് കിട്ടാനുള്ളതെല്ലാം കൊടുത്ത് കണക്ക് തീർക്കൽ. കോഡ് ഓൺ വേജസ് പ്രകാരം രാജി, പിരിച്ചുവിടൽ എന്നിവയിൽ വേജസ് രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം. ഗ്രാറ്റുവിറ്റിക്കും മറ്റും അവരുടേതായ സമയപരിധി. നിങ്ങൾ എത്ര ദിവസം എടുക്കാറുണ്ട്?',
 cap_en='F&F (full and final settlement) means paying a leaving employee everything due. Under the Code on Wages, wages on resignation or removal are due within two working days; gratuity and some other dues follow their own timelines. How long do you take?',
 cap_mg='F&F (Full and Final Settlement) ennaal pokunna staff-inu kittaanullathellaam koduthu kanakku theerkkal. Code on Wages prakaaram raaji, pirichuvidal ennivayil wages randu pravruthi divasathinakam. Gratuity-kkum mattum avarudethaaya samaya paridhi. Ningal ethra divasam edukkaarundu?')

# explainer: What is gratuity?
duo('wxd005', 'resignation', 'A', 'veranda', 'അഞ്ച് വർഷം\nജോലി ചെയ്തു.\nഗ്രാറ്റുവിറ്റി?', [
 ('V', 'V', 'ശാന്തേ, പഴയ സ്റ്റാഫ് ഗ്രാറ്റുവിറ്റി ചോദിച്ചു. അതെന്താ എന്ന് പോലും എനിക്ക് ഉറപ്പില്ല.'),
 ('A', 'A', 'ബാലാ, ദീർഘകാലം ജോലി ചെയ്തവർക്ക് പോകുമ്പോൾ കിട്ടുന്ന ഒരു തുക. നന്ദിയുടെ ഒരു നിയമരൂപം.'),
 ('V', 'V', 'എപ്പോൾ മുതൽ?'),
 ('A', 'A', 'സ്ഥിരം സ്റ്റാഫിന് അഞ്ച് വർഷം തുടർച്ചയായ സേവനം. ഫിക്സഡ് ടേം സ്റ്റാഫിന് ഒരു വർഷം.'),
 ('V', 'wide', 'അപ്പോൾ ഇപ്പോഴേ കണക്ക് വെക്കണം.'),
 ('A', 'wide', 'നേരത്തെ ഒരുങ്ങൂ.')],
 'അഞ്ച് വർഷം,\nഅല്ലെങ്കിൽ ഒന്ന്', CE, theme='faq',
 cap_ml='ഗ്രാറ്റുവിറ്റി എന്നാൽ ദീർഘകാലം ജോലി ചെയ്തവർക്ക് പോകുമ്പോൾ കിട്ടുന്ന ഒരു തുക. സ്ഥിരം സ്റ്റാഫിന് അഞ്ച് വർഷം തുടർച്ചയായ സേവനം, ഫിക്സഡ് ടേം സ്റ്റാഫിന് ഒരു വർഷം. ഇപ്പോഴേ കണക്ക് വെക്കൂ. നിങ്ങളുടെ ഏറ്റവും പഴയ സ്റ്റാഫ് എത്ര വർഷമായി?',
 cap_en='Gratuity is a lump sum paid for long service when someone leaves: after 5 years of continuous service for permanent staff, 1 year for fixed-term staff. Plan for it early. How long has your longest-serving staff been with you?',
 cap_mg='Gratuity ennaal deerghakaalam joli cheythavarkku pokumpol kittunna oru thuka. Sthiram staff-inu anchu varsham thudarchayaaya sevanam, fixed term staff-inu oru varsham. Ippozhe kanakku vekku. Ningalude ettavum pazhaya staff ethra varshamaayi?')

# 7 leave and hours
duo('wxd006', 'hr_policy', 'B', 'gym', 'ഒരാൾക്ക് ലീവ്\nകൊടുത്തു.\nമറ്റൊരാൾക്ക് ഇല്ല', [
 ('A', 'wide', 'ജസ്റ്റിനേ, ഒരാൾക്ക് ലീവ് കൊടുത്തു, മറ്റൊരാൾക്ക് ഇല്ല. ഇപ്പോൾ പക്ഷപാതം എന്ന് പരാതി.'),
 ('V', 'V', 'റിയേ, ലീവ് നിയമം എഴുതിയിട്ടുണ്ടോ? എത്ര ലീവ്, എങ്ങനെ ചോദിക്കണം, ആര് അനുവദിക്കും?'),
 ('A', 'A', 'ഇല്ല, അന്നന്ന് തീരുമാനിക്കും.'),
 ('V', 'V', 'അതാ പ്രശ്നം. ജോലി സമയവും ലീവും ഹാജരും എഴുതി എല്ലാവർക്കും കൊടുക്ക്. എല്ലാവർക്കും ഒരേ നിയമം.'),
 ('A', 'wide', 'എഴുതിയ നിയമം തർക്കം കുറയ്ക്കും.'),
 ('V', 'wide', 'ഒരേ നിയമം, എല്ലാവർക്കും.')],
 'ഒരേ നിയമം,\nഎല്ലാവർക്കും', CP, theme='faq',
 cap_ml='ലീവ് അന്നന്ന് തീരുമാനിച്ചാൽ പക്ഷപാതം എന്ന് പരാതി വരും. ജോലി സമയം, ലീവ്, ഹാജർ: എത്ര, എങ്ങനെ ചോദിക്കണം, ആര് അനുവദിക്കും എന്ന് എഴുതി എല്ലാവർക്കും കൊടുക്കൂ. നിങ്ങളുടെ ലീവ് നിയമം എഴുതിയതാണോ?',
 cap_en="Deciding leave case by case invites complaints of favouritism. Write the hours, leave and attendance rules (how much, how to ask, who approves) and give them to everyone. Is your leave policy written?",
 cap_mg='Leave annannu theerumaanichaal pakshapaatham ennu paraathi varum. Joli samayam, leave, haajar: ethra, engane chodikkanam, aaru anuvadikkum ennu ezhuthi ellaavarkkum kodukku. Ningalude leave niyamam ezhuthiyathaano?')

# 8 appraisals and regular reviews
duo('wxd007', 'warning_process', 'A', 'rooftop', 'ഒരു വർഷം\nഒന്നും പറഞ്ഞില്ല.\nപിന്നെ പിരിച്ചുവിട്ടു', [
 ('V', 'V', 'ആര്യേ, ഒരു സ്റ്റാഫിന്റെ പണി ഒരു വർഷമായി ശരിയല്ല. ഇനി പറഞ്ഞുവിടാം എന്ന് കരുതി.'),
 ('A', 'A', 'ശ്യാമേ, ഈ ഒരു വർഷത്തിൽ അവനോട് എപ്പോഴെങ്കിലും പറഞ്ഞോ?'),
 ('V', 'V', 'ഇല്ല, അവന് മനസ്സിലാകും എന്ന് വിചാരിച്ചു.'),
 ('A', 'A', 'പതിവായി റിവ്യൂ വേണം: എന്ത് നന്നായി, എന്ത് മാറണം, അടുത്ത ലക്ഷ്യം. എഴുതി വെക്ക്.'),
 ('V', 'wide', 'പറയാതെ മാറ്റം പ്രതീക്ഷിക്കരുത്.'),
 ('A', 'wide', 'പറഞ്ഞാലേ അറിയൂ.')],
 'പറഞ്ഞാലേ\nഅറിയൂ', CE, theme='faq',
 cap_ml='ഒരു വർഷം ഒന്നും പറയാതെ പെട്ടെന്ന് പിരിച്ചുവിടുന്നത് ന്യായമല്ല, തർക്കത്തിനും കാരണം. പതിവായി റിവ്യൂ നടത്തൂ: എന്ത് നന്നായി, എന്ത് മാറണം, അടുത്ത ലക്ഷ്യം. എഴുതി വെക്കൂ. നിങ്ങൾ എത്ര തവണ റിവ്യൂ ചെയ്യുന്നു?',
 cap_en='A year of silence followed by a sudden exit is unfair and invites disputes. Hold regular reviews (what went well, what must change, the next goal) and keep notes. How often do you review?',
 cap_mg='Oru varsham onnum parayaathe pettennu pirichuvidunnathu nyaayamalla, tharkkathinum kaaranam. Pathivaayi review nadathu: enthu nannaayi, enthu maaranam, adutha lakshyam. Ezhuthi vekku. Ningal ethra thavana review cheyyunnu?')

# 9 notice periods
duo('wxd008', 'resignation', 'B', 'metro', 'ഇന്ന് രാജി.\nനാളെ മുതൽ\nവരില്ല', [
 ('A', 'wide', 'കിരണേ, ഡിസൈനർ ഇന്ന് രാജി വെച്ചു, നാളെ മുതൽ വരില്ല എന്ന്. പ്രോജക്റ്റ് പകുതിയിൽ.'),
 ('V', 'V', 'അഞ്ജലീ, അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ നോട്ടീസ് പീരിയഡ് എത്ര എന്ന് എഴുതിയിരുന്നോ?'),
 ('A', 'A', 'ലെറ്റർ തന്നെ ഇല്ല.'),
 ('V', 'V', 'അതാ കാര്യം. നോട്ടീസ് ലെറ്ററിലെ നിബന്ധന വഴിയാണ് വരുന്നത്. ഇനി എല്ലാവർക്കും ലെറ്റർ, രണ്ട് ഭാഗത്തിനും ഒരേ നോട്ടീസ്.'),
 ('A', 'wide', 'ഇപ്പോൾ കൈമാറ്റം സംസാരിച്ച് തീർക്കാം.'),
 ('V', 'wide', 'അടുത്ത തവണ എഴുതി.')],
 'നോട്ടീസ്\nലെറ്ററിലാണ്', CE, theme='faq',
 cap_ml='നോട്ടീസ് പീരിയഡ് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലെ നിബന്ധനയിൽ നിന്നാണ്. ലെറ്റർ ഇല്ലെങ്കിൽ തർക്കം. എല്ലാവർക്കും ലെറ്റർ കൊടുക്കൂ, നോട്ടീസ് വ്യക്തമായി എഴുതൂ. നിങ്ങളുടെ നോട്ടീസ് പീരിയഡ് എത്ര?',
 cap_en="The notice period comes from the appointment letter. No letter, more disputes. Give everyone a letter with the notice written clearly. What is your notice period?",
 cap_mg='Notice period appointment letter-ile nibandhanayil ninnaanu. Letter illenkil tharkkam. Ellaavarkkum letter kodukku, notice vyakthamaayi ezhuthu. Ningalude notice period ethra?')

# 10 relieving / experience letters
duo('wxd009', 'resignation', 'A', 'home', 'പുതിയ ജോലി കിട്ടി.\nറിലീവിംഗ് ലെറ്റർ\nകിട്ടിയില്ല', [
 ('V', 'V', 'സ്നേഹേ, പോയ സ്റ്റാഫ് റിലീവിംഗ് ലെറ്റർ ചോദിച്ച് വിളിക്കുന്നു. പുതിയ കമ്പനി ചോദിക്കുന്നു എന്ന്.'),
 ('A', 'A', 'അരുണേ, അത് പ്രധാനമാ. ജോലിയിൽ നിന്ന് ശരിയായി ഒഴിഞ്ഞു എന്നതിന്റെ തെളിവ്.'),
 ('V', 'V', 'എക്സ്പീരിയൻസ് ലെറ്ററും?'),
 ('A', 'A', 'അതും: റോൾ, കാലാവധി. കണക്ക് തീർത്ത്, ലാപ്ടോപ്പും ആക്സസും തിരികെ വാങ്ങി, വൈകാതെ കൊടുക്ക്.'),
 ('V', 'wide', 'നല്ല പിരിയലും ബ്രാൻഡാണ്.'),
 ('A', 'wide', 'അതെ.')],
 'നല്ല പിരിയലും\nബ്രാൻഡാണ്', CE, theme='faq',
 cap_ml='റിലീവിംഗ് ലെറ്റർ: ജോലിയിൽ നിന്ന് ശരിയായി ഒഴിഞ്ഞു എന്നതിന്റെ തെളിവ്. എക്സ്പീരിയൻസ് ലെറ്റർ: റോൾ, കാലാവധി. കണക്ക് തീർത്ത്, ലാപ്ടോപ്പും ആക്സസും തിരികെ വാങ്ങി, വൈകാതെ കൊടുക്കൂ. നിങ്ങൾ എത്ര ദിവസത്തിനകം കൊടുക്കാറുണ്ട്?',
 cap_en='A relieving letter proves someone left properly; an experience letter states role and period. Settle dues, recover the laptop and access, and issue them without delay. How soon do you give them?',
 cap_mg='Relieving letter: joliyil ninnu shariyaayi ozhinju ennathinte thelivu. Experience letter: role, kaalaavadhi. Kanakku theerthu, laptop-um access-um thirike vaangi, vaikaathe kodukku. Ningal ethra divasathinakam kodukkaarundu?')

# 12 mistakes
duo('wxd010', 'warning_process', 'B', 'hospital', 'ദേഷ്യത്തിൽ\nഫോണിൽ\nപിരിച്ചുവിട്ടു', [
 ('A', 'wide', 'ജോസഫേ, ഒരു തെറ്റ് കണ്ടപ്പോൾ ദേഷ്യത്തിൽ ഫോണിൽ തന്നെ പിരിച്ചുവിട്ടു. ഇപ്പോൾ അയാൾ പരാതി കൊടുക്കും എന്ന്.'),
 ('V', 'V', 'ലക്ഷ്മീ, പ്രശ്നം എഴുതി പറഞ്ഞോ? വിശദീകരിക്കാൻ ഒരു അവസരം കൊടുത്തോ?'),
 ('A', 'A', 'ഇല്ല. മുമ്പ് വാണിംഗും എഴുതിയിട്ടില്ല.'),
 ('V', 'V', 'അതാണ് തെറ്റ്. ഇനി ഇതിൽ ഒരു ലേബർ ലോയറെ കാണ്. അടുത്ത തവണ: പ്രശ്നം എഴുതി, മറുപടി കേട്ട്, പിന്നെ തീരുമാനം.'),
 ('A', 'wide', 'ദേഷ്യത്തിൽ തീരുമാനം വേണ്ട.'),
 ('V', 'wide', 'ന്യായമായ വഴി മാത്രം.')],
 'ദേഷ്യത്തിലല്ല,\nന്യായത്തിൽ', CE, theme='faq',
 cap_ml='ടീം കൈകാര്യത്തിലെ വലിയ തെറ്റ്: ദേഷ്യത്തിൽ, എഴുതാതെ, കേൾക്കാതെ പിരിച്ചുവിടൽ. പ്രശ്നം എഴുതി പറയൂ, വിശദീകരിക്കാൻ അവസരം കൊടുക്കൂ, വാണിംഗുകൾ രേഖപ്പെടുത്തൂ. തർക്കം വന്നാൽ ലേബർ ലോയറെ കാണൂ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങൾ വാണിംഗ് എഴുതി വെക്കാറുണ്ടോ?',
 cap_en="A big team mistake: firing in anger, with nothing written and no hearing. State the issue in writing, give a chance to explain, record warnings. If it turns into a dispute, see a labour lawyer. General information, not legal advice. Do you record warnings?",
 cap_mg='Team kaikaaryathile valiya thettu: deshyathil, ezhuthaathe, kelkkaathe pirichuvidal. Prashnam ezhuthi parayu, vishadeekarikkaan avasaram kodukku, warnings rekhappeduthu. Tharkkam vannaal labour lawyer-e kaanu. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningal warning ezhuthi vekkaarundo?')
