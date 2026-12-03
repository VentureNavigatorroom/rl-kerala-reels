# intern tips 02 (3 Dec, 08:17 slot, session B): tip reels as duo3d scenes, theme="tip". Facts only from topics.FACTS_INTERN.
# Curriculum angles: 6 learning plans, 8 remote interns, 9 stipend and fair pay, 10 interns count for POSH.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CN, CA = topics.CTA_INTERNSHIP, topics.CTA_APPRENTICE

# tip: a one-page learning plan (angle 6)
duo('ixt005', 'student_interns', 'A', 'classroom', 'രണ്ട് മാസം കഴിഞ്ഞു.\nഡിസൈൻ ഇന്റേൺ\nചായ മാത്രം വാങ്ങി', [
 ('A', 'wide', 'ആദർശ്, ഡിസൈൻ സ്റ്റുഡിയോയിലെ ഇന്റേൺ ചോദിക്കുന്നു, രണ്ട് മാസത്തിൽ എന്താ പഠിക്കുന്നത് എന്ന്. എനിക്കും അറിയില്ല.'),
 ('V', 'V', 'നിമ്മി, ഒരു പേജ് ലേണിംഗ് പ്ലാൻ എഴുത്. ഓരോ ആഴ്ചയും എന്ത് പഠിക്കും, എന്ത് ചെയ്യും.'),
 ('A', 'A', 'ആര് നോക്കും?'),
 ('V', 'V', 'ഒരു മെന്റർ, അതായത് വഴികാട്ടുന്ന സീനിയർ. ആഴ്ചയിൽ ഒരിക്കൽ പത്ത് മിനിറ്റ് സംസാരം.'),
 ('A', 'wide', 'പ്ലാൻ ഉണ്ടെങ്കിൽ ഇന്റേൺഷിപ്പ്, ഇല്ലെങ്കിൽ ചായ വാങ്ങൽ.')],
 'പ്ലാൻ ഉണ്ടെങ്കിൽ\nഇന്റേൺഷിപ്പ്', CN, theme='tip',
 cap_ml='ഇന്റേണിന് ഒരു പേജ് ലേണിംഗ് പ്ലാൻ കൊടുക്കൂ: ഓരോ ആഴ്ചയും എന്ത് പഠിക്കും, എന്ത് ചെയ്യും. ഒരു മെന്റർ (വഴികാട്ടുന്ന സീനിയർ) ആഴ്ചയിൽ ഒരിക്കൽ കാണണം. നിങ്ങളുടെ ഇന്റേണിന് പ്ലാൻ ഉണ്ടോ?',
 cap_en='Give every intern a one-page learning plan: what they learn and do each week. A mentor (a senior who guides them) should meet them weekly. Does your intern have a plan?',
 cap_mg='Intern-inu oru page learning plan kodukku: oro aazhchayum enthu padikkum, enthu cheyyum. Oru mentor (vazhikaattunna senior) aazhchayil orikkal kaananam. Ningalude intern-inu plan undo?')

# tip: remote interns need the same letter (angle 8)
duo('ixt006', 'student_interns', 'B', 'hostel', '"വർക്ക് ഫ്രം ഹോം\nഇന്റേൺ ആണല്ലോ,\nകത്ത് ഒന്നും വേണ്ട"', [
 ('A', 'wide', 'സഞ്ജു, ഹോസ്റ്റലിൽ ഇരുന്ന് ഒരു സ്റ്റാർട്ടപ്പിന് ഓൺലൈൻ ഇന്റേൺഷിപ്പ് ചെയ്യുന്നു. കത്ത് ഇല്ല, ഗ്രൂപ്പിൽ മെസേജ് മാത്രം.'),
 ('V', 'V', 'അലീന, ഓൺലൈൻ ആയാലും ഇന്റേൺഷിപ്പ് ലെറ്റർ വേണം: കാലാവധി, സമയം, സ്റ്റൈപെൻഡ് ഉണ്ടെങ്കിൽ അത്, മെന്റർ.'),
 ('A', 'A', 'വീട്ടിലിരുന്ന് ചെയ്ത വർക്ക് ആരുടേതാ?'),
 ('V', 'V', 'അതും കത്തിൽ എഴുതണം, പിന്നെ രഹസ്യസ്വഭാവവും. കോളേജിനും കത്തും സർട്ടിഫിക്കറ്റും വേണ്ടിവരും.'),
 ('A', 'wide', 'സ്ക്രീൻ ദൂരെയാകാം, കത്ത് അടുത്ത് വേണം.')],
 'സ്ക്രീൻ ദൂരെ,\nകത്ത് അടുത്ത്', CN, theme='tip',
 cap_ml='റിമോട്ട് ഇന്റേണിനും ഇന്റേൺഷിപ്പ് ലെറ്റർ വേണം: കാലാവധി, സമയം, സ്റ്റൈപെൻഡ് ഉണ്ടെങ്കിൽ, മെന്റർ, രഹസ്യസ്വഭാവം, വർക്ക് ആരുടേത്, സർട്ടിഫിക്കറ്റ്. കോളേജുകൾ പലപ്പോഴും കത്ത് ചോദിക്കും. നിങ്ങളുടെ ഓൺലൈൻ ഇന്റേണിന് കത്ത് കൊടുത്തോ?',
 cap_en="Remote interns need an internship letter too: duration, hours, stipend if any, mentor, confidentiality, who owns the work, certificate. Colleges often ask for it. Did your online intern get a letter?",
 cap_mg='Remote intern-inum internship letter venam: kaalaavadhi, samayam, stipend undenkil, mentor, rahasyaswabhaavam, work aarudethu, certificate. College-ukal palappozhum kathu chodikkum. Ningalude online intern-inu kathu koduttho?')

# tip: long full-time work is a job (angle 9)
duo('ixt007', 'free_labour_trap', 'A', 'garage', 'ആറ് മാസം.\nദിവസം ഒമ്പത് മണിക്കൂർ.\nപേര് ഇപ്പോഴും "ഇന്റേൺ"', [
 ('A', 'wide', 'ജിതിൻ, ഗാരേജിലെ ഇന്റേൺ ആറ് മാസമായി ദിവസം മുഴുവൻ പണി ചെയ്യുന്നു. ഇന്റേൺ അല്ലേ, ശമ്പളം വേണ്ടല്ലോ?'),
 ('V', 'V', 'ഐശ്വര്യ, നീണ്ട കാലം മുഴുവൻ സമയം സ്ഥിരം പണി ചെയ്യുന്ന ഇന്റേണിനെ ജീവനക്കാരനായി കണക്കാക്കാം.'),
 ('A', 'A', 'അപ്പോ എന്ത് ചെയ്യണം?'),
 ('V', 'V', 'ന്യായമായി ശമ്പളം കൊടുക്ക്, അല്ലെങ്കിൽ ജോലിക്ക് എടുത്ത് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്ക്. പേര് മാറ്റിയാൽ പണി മാറില്ല.'),
 ('A', 'wide', 'പണി ജോലിയാണെങ്കിൽ, പേരും ജോലി.')],
 'പണി ജോലിയാണെങ്കിൽ,\nപേരും ജോലി', CN, theme='tip',
 cap_ml='മാസങ്ങളോളം മുഴുവൻ സമയം സ്ഥിരം പണി ചെയ്യുന്ന "ഇന്റേൺ" ജീവനക്കാരനായി കണക്കാക്കപ്പെടാം. ന്യായമായി ശമ്പളം കൊടുക്കൂ, അല്ലെങ്കിൽ ജോലിക്ക് എടുത്ത് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കൂ. നിങ്ങളുടെ ഇന്റേൺഷിപ്പ് എത്ര നീളം?',
 cap_en="An 'intern' doing long, full-time regular work can be treated as an employee. Pay fairly, or hire them with an appointment letter. How long are your internships?",
 cap_mg="Maasangalolam muzhuvan samayam sthiram pani cheyyunna 'intern' jeevanakkaaranaayi kanakkaakkappedaam. Nyaayamaayi shambalam kodukku, allenkil jolikku eduthu appointment letter kodukku. Ningalude internship ethra neelam?")

# tip: interns count toward the POSH 10 (angle 10, link team)
duo('ixt008', 'student_interns', 'C', 'cafe', 'ഏഴ് സ്റ്റാഫ്.\nനാല് ഇന്റേൺസ്.\n"നമുക്ക് POSH വേണ്ടല്ലോ"', [
 ('A', 'wide', 'റോഷൻ, നമ്മൾ ഏഴ് സ്റ്റാഫ് മാത്രം. പത്ത് ആയില്ലല്ലോ, POSH കമ്മിറ്റി വേണ്ട.'),
 ('V', 'V', 'ആൽവിൻ, ഈ സമ്മറിൽ നാല് ഇന്റേൺസ് കൂടി ഉണ്ട്. POSH എണ്ണത്തിൽ ഇന്റേണും പാർട്ട് ടൈമും കൂടും.'),
 ('A', 'A', 'അപ്പോ പതിനൊന്ന്?'),
 ('V', 'V', 'അതെ. ജോലിസ്ഥലത്തെ ലൈംഗിക അതിക്രമം തടയുന്ന POSH നിയമപ്രകാരം ഇന്റേണൽ കമ്മിറ്റി വേണം.'),
 ('A', 'wide', 'ഇന്റേണും എണ്ണത്തിൽ, സുരക്ഷയിലും.')],
 'ഇന്റേണും എണ്ണത്തിൽ,\nസുരക്ഷയിലും', CN, theme='tip',
 cap_ml='POSH (ജോലിസ്ഥലത്തെ ലൈംഗിക അതിക്രമം തടയുന്ന നിയമം) 10 പേരുടെ എണ്ണത്തിൽ ഇന്റേണും പാർട്ട് ടൈമും കൂട്ടും. 10 ആയാൽ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധം. ഇന്റേൺസ് ഉൾപ്പെടെ നിങ്ങളുടെ എണ്ണം എത്ര?',
 cap_en='For the POSH (prevention of sexual harassment at work) count of 10, interns and part-timers are included. At 10, an Internal Committee is mandatory. What is your count including interns?',
 cap_mg='POSH (joli sthalathe laingika athikramam thadayunna niyamam) 10 perude ennathil intern-um part time-um koottum. 10 aayaal Internal Committee nirbandham. Interns ulppede ningalude ennam ethra?')
