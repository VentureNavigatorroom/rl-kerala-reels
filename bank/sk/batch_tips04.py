# Tips and tricks 04 (3 Dec, refill): tip reels as duo3d scenes. theme="tip". Facts only from topics.FACTS_SK.
# Never state grant amounts or promise selection. Seed fund = soft loan, not a grant.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_KSUM, CTA_GRANT = topics.CTA_KSUM, topics.CTA_GRANT

# tip: what to cut and what to keep ready before writing a KSUM grant budget
duo('mt012', 'kerala_registered', "B", 'library', 'ഗ്രാന്റ് ബജറ്റിലെ\nആദ്യ വരി: "എന്റെ ശമ്പളം"\nവെട്ടിക്കോ', [
 ("V","wide","ദേവികേ, കേരള സ്റ്റാർട്ടപ്പ് മിഷന്റെ, അതായത് KSUM-ന്റെ ഗ്രാന്റിന് ബജറ്റ് എഴുതി. ആദ്യ വരി എന്റെ ശമ്പളം, രണ്ടാമത് ഓഫീസ് വാടക."),
 ("A","A","അജ്മലേ, രണ്ടും വെട്ട്. KSUM ഇന്നൊവേഷൻ ഗ്രാന്റിൽ നിന്ന് ഫൗണ്ടറുടെ ശമ്പളവും വാടകയും കൊടുക്കാൻ പറ്റില്ല."),
 ("V","V","ബാക്കി തുക മുഴുവൻ ഒറ്റയടിക്ക് വരുമല്ലോ?"),
 ("A","A","ഇല്ല, ഗഡുക്കളായി. സാധാരണ പകുതി ആദ്യം. ബാക്കി ഇടക്കാല റിപ്പോർട്ടും ചെലവിന്റെ തെളിവായ യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും കഴിഞ്ഞ്."),
 ("A","A","പിന്നെ നിന്റെ സ്വന്തം വിഹിതം, മാർജിൻ മണി, കൈയിൽ കരുതണം. ചെലവ് മുഴുവൻ ഗ്രാന്റ് വഹിക്കില്ല."),
 ("V","wide","മനസ്സിലായി. ഗ്രാന്റ് സ്റ്റാർട്ടപ്പിനാ, ഫൗണ്ടറുടെ ശമ്പളത്തിനല്ല.")],
 'ഗ്രാന്റ് സ്റ്റാർട്ടപ്പിന്,\nശമ്പളത്തിനല്ല', CTA_GRANT, names=("ദേവിക", "അജ്മൽ"), theme="tip",
 cap_ml='KSUM ഇന്നൊവേഷൻ ഗ്രാന്റ് ബജറ്റ് എഴുതും മുമ്പ്: ഫൗണ്ടറുടെ ശമ്പളവും വാടകയും അതിൽ നിന്ന് പറ്റില്ല. പണം ഗഡുക്കളായി, സാധാരണ പകുതി ആദ്യം, ബാക്കി ഇടക്കാല റിപ്പോർട്ടും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും കഴിഞ്ഞ്. സ്വന്തം മാർജിൻ മണിയും കരുതണം. നിങ്ങളുടെ ബജറ്റിൽ ഇത് ശരിയാണോ?',
 cap_en='Before you write a KSUM (Kerala Startup Mission) innovation grant budget: grant money cannot pay founder salaries or rent; it comes in tranches, usually half first and the rest after an interim report and a utilisation certificate; and you need your own margin money ready. Does your budget pass this check?',
 cap_mg='KSUM innovation grant budget ezhuthum mumbu: founder-inte shambalavum vaadakayum athil ninnu pattilla. Paisa gadukkalaayi, saadhaarana pakuthi aadyam, baakki idakkaala report-um utilisation certificate-um kazhinju. Swantham margin money-yum karuthanam. Ningalude budget-il ithu shariyaano?')

# tip: KSUM innovation grants are steps under one overall cap, not separate prizes
duo('mt013', 'idea_stage', "B", 'beach', 'KSUM ഗ്രാന്റുകൾ\n5 ലോട്ടറി അല്ല,\nഒരു ഏണിയാണ്', [
 ("V","wide","ഫർഹാനാ, കേരള സ്റ്റാർട്ടപ്പ് മിഷനിൽ, KSUM-ൽ, അഞ്ച് ഗ്രാന്റ് ഉണ്ടെന്ന് കേട്ടു. അഞ്ചിനും അപേക്ഷിച്ച് അഞ്ചും വാങ്ങിയാലോ?"),
 ("A","A","റിസ്വാനേ, അത് ലോട്ടറിയല്ല, ഏണിയാ. ഐഡിയ, പ്രോഡക്ട് ആക്കുന്ന പ്രോഡക്ടൈസേഷൻ, മാർക്കറ്റ് ആക്സിലറേഷൻ, സ്കെയിൽ-അപ്പ്, ഗവേഷണം."),
 ("V","V","ഓരോ പടിക്കും പുതിയ പണമല്ലേ?"),
 ("A","A","അല്ല. എല്ലാറ്റിനും കൂടി ഒരു മൊത്തം പരിധി. പിന്നീടുള്ള ഗ്രാന്റ് ആ പരിധിയിലെ ബാക്കി മാത്രമേ തരൂ."),
 ("A","A","പടി കയറുമ്പോൾ നിന്റെ സ്വന്തം വിഹിതവും കൂടും. ഐഡിയയിൽ 10%, സ്കെയിൽ-അപ്പിൽ 50% വരെ."),
 ("V","wide","ഏണി കയറാം. പക്ഷേ ഓരോ പടിയും നമ്മുടെ സ്വന്തം കാലിലാ.")],
 'ലോട്ടറിയല്ല,\nഏണി', CTA_KSUM, names=("ഫർഹാന", "റിസ്വാൻ"), theme="tip",
 cap_ml='KSUM ഇന്നൊവേഷൻ ഗ്രാന്റുകൾ (ഐഡിയ, പ്രോഡക്ടൈസേഷൻ, മാർക്കറ്റ് ആക്സിലറേഷൻ, സ്കെയിൽ-അപ്പ്, ഗവേഷണം) ഒരു ഏണി പോലെയാണ്: പിന്നീടുള്ള ഗ്രാന്റ് ഒരു മൊത്തം പരിധിയിലെ ബാക്കി മാത്രം. സ്വന്തം വിഹിതം ഐഡിയയിൽ 10% മുതൽ സ്കെയിൽ-അപ്പിൽ 50% വരെ. നിങ്ങൾ ഏത് പടിയിലാണ്?',
 cap_en='KSUM (Kerala Startup Mission) innovation grants, from idea and productisation to market acceleration, scale-up and R&D, work like a ladder: later grants pay only the balance of one overall cap, and your own margin money grows from 10% at idea stage up to 50% at scale-up. Which step are you on?',
 cap_mg='KSUM innovation grants (idea, productisation, market acceleration, scale-up, R&D) oru eni pole aanu: pinneedulla grant oru mottham paridhiyile baakki maathram. Swantham vihitham idea-yil 10% muthal scale-up-il 50% vare. Ningal ethu padiyilaanu?')
