# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd236', 'no_website', 'B', 'office', 'ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം മതിയോ\nകച്ചവടത്തിന്?', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം ഉണ്ടെങ്കിൽ അക്കൗണ്ട് പൂട്ടിയാൽ തീർന്നു.'), ('V', 'V', 'നേഹ, അതെയോ, അക്കൗണ്ട് പോയാൽ പിന്നെന്ത് ചെയ്യും?'), ('A', 'A', 'സ്വന്തം വെബ്സൈറ്റോ ആപ്പോ ആണെങ്കിൽ ഡാറ്റ നമ്മുടേതാണ്.'), ('V', 'wide', 'ബിസിനസ് സുരക്ഷിതമാകാൻ സ്വന്തം പ്ലാറ്റ്\u200cഫോം വേണം.')],
 'സ്വന്തം സൈറ്റ്\nഎപ്പോഴും കൂടെയുണ്ട്', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റാഗ്രാം അക്കൗണ്ട് മാത്രം കച്ചവടത്തിന് ആശ്രയിക്കുന്നത് അപകടമാണ്. സ്വന്തമായി ഒരു വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ ഡാറ്റ സുരക്ഷിതമായിരിക്കും. നിങ്ങളുടെ ബിസിനസിന് ഒരു വെബ്സൈറ്റ് ഉണ്ടോ?',
 cap_en='Depending only on an Instagram page for business is risky. Having your own website keeps your data safe. Do you have a website for your business?',
 cap_mg='Instagram account mathram kachavattin asrayikkunathu apadamanu. Swanthamayi oru website undengil data surakshithamായിirikkum. Ningalude businessnu oru website undo?')

duo('wbd237', 'online_shop', 'B', 'rooftop', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ചോദിക്കും\nസൈറ്റിന്റെ വിവരങ്ങൾ', [('A', 'wide', 'ശ്യാമേ, ഓൺലൈൻ പേയ്മെന്റ് തുടങ്ങാൻ നോക്കുമ്പോൾ ആപ്പ് വിവരങ്ങൾ വേണം.'), ('V', 'V', 'ആര്യേ, എന്തിനാണ് പേയ്മെന്റ് കമ്പനികൾ ഇതൊക്കെ ചോദിക്കുന്നത്?'), ('A', 'A', 'കെവൈസി പരിശോധനയ്ക്ക് വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് നിർബന്ധമാണ്.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ നൽകിയാൽ പേയ്മെന്റ് എളുപ്പമാകും.')],
 'പേയ്മെന്റിന് വേണം\nകൃത്യമായ സൈറ്റ്', topics.CTAS['web'][1], theme='faq',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വഴികൾ തുടങ്ങുമ്പോൾ വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് വിവരങ്ങൾ ചോദിക്കാറുണ്ട്. കെവൈസി പരിശോധനയ്ക്ക് ഇത് ആവശ്യമാണ്. നിങ്ങളുടെ സൈറ്റ് റെഡിയാണോ?',
 cap_en='When starting online payment gateways, they ask for website or app details. This is required for KYC verification. Is your site ready?',
 cap_mg='Online payment gateways thudangumbol website allengil app vivarangal chodikkarundu. KYC parisodhanakk ithu avashyamanu. Ningalude site readyyano?')

duo('wbd238', 'service_business', 'B', 'metro', 'വെബ്സൈറ്റിൽ വേണം\nഈ പ്രധാന പേജുകൾ', [('A', 'wide', 'കിരണേ, വെബ്സൈറ്റിൽ കോൺടാക്റ്റ് വിവരങ്ങൾ ഇല്ലെങ്കിൽ വിശ്വസിക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'അഞ്ജലീ, പിന്നെ എന്തൊക്കെ വിവരങ്ങൾ വേണം?'), ('A', 'A', 'നിബന്ധനകളും സ്വകാര്യതാ നയവും കൃത്യമായി ചേർക്കണം.'), ('V', 'wide', 'ഇവ കസ്റ്റമറുടെ വിശ്വാസം കൂട്ടാൻ സഹായിക്കും.')],
 'വിശ്വാസം നൽകും\nവ്യക്തമായ പേജുകൾ', topics.CTAS['web'][0], theme='new',
 cap_ml='വെബ്സൈറ്റിൽ കോൺടാക്റ്റ് വിവരങ്ങളും നിബന്ധനകളും കൃത്യമായി ചേർക്കണം. ഇത് കസ്റ്റമർമാർക്ക് വലിയ വിശ്വാസം നൽകും. നിങ്ങളുടെ സൈറ്റിൽ ഇതൊക്കെ ഉണ്ടോ?',
 cap_en='Contact details and terms must be clearly added to the website. This builds great trust with customers. Do you have these on your site?',
 cap_mg='Websiteil contact vivarangalum nibandhanakalum krithyamayi cherkkanam. Ithu customermarkku valiya viswasam nalkum. Ningalude siteil ithokke undo?')

duo('wbt239', 'mvp_founder', 'A', 'library', '3 കാര്യം:\nതുടക്കത്തിൽ വേണ്ടത്', [('A', 'wide', 'അനൂപേ, വലിയ ആപ്പ് ഒറ്റയടിക്ക് ഉണ്ടാക്കാൻ നോക്കിയാൽ പണം നഷ്ടപ്പെടാം.'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നെ എങ്ങനെയാണ് ഇത് ചെയ്യേണ്ടത്?'), ('A', 'A', 'പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന ഏറ്റവും ചെറിയ പതിപ്പ് ആദ്യം ഇറക്കുക.'), ('V', 'wide', 'വളർച്ചയ്ക്ക് അനുസരിച്ച് ഫീച്ചറുകൾ പിന്നീട് കൂട്ടാം.')],
 'ചെറിയ തുടക്കം\nവലിയ വിജയം', topics.CTAS['web'][1], theme='tip',
 cap_ml='ബിസിനസ് തുടക്കത്തിൽ എല്ലാ ഫീച്ചറുകളും വെച്ച് വലിയ ആപ്പ് ഉണ്ടാക്കാൻ നോക്കരുത്. പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന ചെറിയ പതിപ്പ് ആദ്യം ചെയ്യുക. നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do not try to build a big app with all features at the start. First make a small version that solves the main problem. Send this to your friend.',
 cap_mg='Business thudakkathil ella featuresum vech valiya app undakkan nokkaruth. Pradhana prasnam pariharikkunna cheriya pathippu adyam cheyyuka. Ningalude koottukaranu ithu ayachu kodukku.')

duo('wbd240', 'ops_software', 'B', 'home', 'ടീമിനായി സോഫ്റ്റ്\u200cവെയർ\nഎപ്പോൾ വേണം?', [('A', 'wide', 'അരുണേ, ഓർഡറുകളും സ്റ്റോക്കും മാനുവലായി നോക്കി നടക്കാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, എല്ലാ ജോലികളും കൂടിച്ചേർന്ന് കുഴപ്പത്തിലാകുന്നുണ്ടോ?'), ('A', 'A', 'ടീമിന്റെ പ്രവർത്തനങ്ങൾക്കായി പ്രത്യേക സോഫ്റ്റ്\u200cവെയർ ഉപയോഗിക്കാം.'), ('V', 'wide', 'ഇത് ജോലികൾ എളുപ്പമാക്കാനും പിഴവുകൾ ഒഴിവാക്കാനും സഹായിക്കും.')],
 'സോഫ്റ്റ്\u200cവെയർ സഹായിക്കും\nജോലി എളുപ്പമാക്കാൻ', topics.CTAS['web'][0], theme='crm',
 cap_ml='ടീമിന്റെ പ്രവർത്തനങ്ങളും സ്റ്റോക്കും മാനുവലായി നോക്കാൻ ബുദ്ധിമുട്ടാകുമ്പോൾ സോഫ്റ്റ്\u200cവെയർ ഉപയോഗിക്കുന്നത് നല്ലതാണ്. ഇത് ജോലികൾ വേഗത്തിലാക്കാൻ സഹായിക്കും. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='When it is difficult to manage team operations and stock manually, using software is good. This helps speed up work. Share this info with others.',
 cap_mg='Teaminte pravarthanangalum stockum manualayi nokkan buddimuttakumbol software upayogikkunathu nallathanu. Ithu jolikal vegathilakkan sahajikkum.')

duo('wbd241', 'old_website', 'A', 'hospital', 'ഫോണിൽ തുറക്കുമ്പോൾ\nസൈറ്റ് കിട്ടുന്നില്ലേ?', [('A', 'wide', 'ജോസഫേ, പഴയ വെബ്സൈറ്റ് ഫോണിൽ തുറന്നാൽ അക്ഷരങ്ങൾ ഒട്ടും കാണാൻ പറ്റില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് മൊബൈൽ ഉപയോക്താക്കളെ ബാധിക്കില്ലേ?'), ('A', 'A', 'സൈറ്റ് മൊബൈൽ ഫ്രണ്ട്ലി അല്ലെങ്കിൽ കസ്റ്റമർമാർ തിരിച്ചുപോകും.'), ('V', 'wide', 'എല്ലാ ഉപകരണങ്ങളിലും ശരിയായി കാണുന്ന രീതിയിൽ സൈറ്റ് മാറ്റണം.')],
 'മൊബൈൽ ഫ്രണ്ട്ലി\nആണ് പ്രധാനം', topics.CTAS['web'][1], theme='faq',
 cap_ml='മൊബൈൽ ഫോണിൽ ശരിയായി പ്രവർത്തിക്കാത്ത വെബ്സൈറ്റുകൾ കസ്റ്റമർമാർ ഒഴിവാക്കും. സൈറ്റ് ഏത് ഫോണിലും കൃത്യമായി കാണുന്ന രീതിയിലായിരിക്കണം. നിങ്ങളുടെ സൈറ്റ് മൊബൈൽ ഫ്രണ്ട്ലി ആണോ?',
 cap_en='Customers will avoid websites that do not work properly on mobile phones. The site should look correct on any phone. Is your site mobile-friendly?',
 cap_mg='Mobile phonil schariyayi pravarthikkatha websites customermark ozhivakkum. Site ethu phonilum krithyamayi kaanunna reethiyilayirikkanam. Ningalude site mobile friendlyyano?')

duo('wbd242', 'app_idea', 'B', 'gym', 'ആപ്പ് ഡെവലപ്പർക്ക്\nനൽകേണ്ടത് എന്ത്?', [('A', 'wide', 'ജസ്റ്റിനേ, ആപ്പ് ഉണ്ടാക്കാൻ കൊടുക്കുമ്പോൾ ബിസിനസ് പ്രശ്നം വ്യക്തമായി പറയണം.'), ('V', 'V', 'റിയാ, ഫീച്ചറുകളുടെ വലിയ ലിസ്റ്റ് കൊടുത്താൽ മതിയോ?'), ('A', 'A', 'ഏത് പ്രശ്നമാണ് പരിഹരിക്കേണ്ടത് എന്ന് കൃത്യമായി എഴുതി നൽകുക.'), ('V', 'wide', 'ബിസിനസ് മനസിലാക്കിയാൽ മാത്രമേ നല്ല ആപ്പ് ഉണ്ടാക്കാൻ പറ്റൂ.')],
 'പ്രശ്നം പറയൂ\nഫീച്ചർ പിന്നീട്', topics.CTAS['web'][0], theme='new',
 cap_ml='ആപ്പ് അല്ലെങ്കിൽ വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ വലിയ ഫീച്ചർ ലിസ്റ്റ് നൽകുന്നതിന് പകരം ബിസിനസ് പ്രശ്നം വ്യക്തമാക്കുക. ഇത് മികച്ച രീതിയിൽ പണിതുയർത്താൻ സഹായിക്കും. നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='When making an app or website, clearly state the business problem instead of a large feature list. This helps build it better. Comment your thoughts.',
 cap_mg='App allengil website cheyyumbol valiya feature list nalkunathinu pakaram business prasnam vyakthamakkuka. Ithu mikacha reethiyil paniyuyarthan sahajikkum.')

