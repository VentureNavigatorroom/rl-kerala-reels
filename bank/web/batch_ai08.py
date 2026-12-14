# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd160', 'insta_only', 'B', 'office', 'ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം!\nനാളെ അക്കൗണ്ട് പൂട്ടിയാൽ\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം വെച്ച് കച്ചവടം നടത്തുന്നവരുണ്ട്.'), ('V', 'V', 'നേഹ, അത് നഷ്ടപ്പെട്ടാൽ പിന്നെന്ത് ചെയ്യും?'), ('A', 'A', 'പേജ് എപ്പോൾ വേണമെങ്കിലും ഹാക്ക് ചെയ്യപ്പെടാം അല്ലെങ്കിൽ പൂട്ടാം.'), ('V', 'wide', 'സ്വന്തം വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ കച്ചവടം സുരക്ഷിതമാണ്.')],
 'ഡിജിറ്റൽ കച്ചവടത്തിൽ\nസ്വന്തം വിലാസം വേണം', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം ആശ്രയിച്ച് കച്ചവടം നടത്തുമ്പോൾ ഉള്ള അപകടങ്ങൾ എന്തൊക്കെയാണ്? സ്വന്തമായി ഒരു വെബ്സൈറ്റ് ഉണ്ടെങ്കിലുള്ള ഗുണം എന്താണ്? നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Why relying only on an Instagram page for your business is risky and why having your own website matters. What do you think?',
 cap_mg='Instagram page mathram vachu business cheyyunnathu enthukondu risk aanu? Ningalude abhiprayam parayoo.')

duo('wbd161', 'old_website', 'B', 'home', 'വെബ്സൈറ്റ് ഉണ്ടെങ്കിലും\nഫോണിൽ തുറന്നാൽ\nകാണാൻ പറ്റുന്നില്ലേ?', [('A', 'wide', 'അരുണേ, ഫോണിൽ വെബ്സൈറ്റ് തുറക്കുമ്പോൾ അക്ഷരങ്ങൾ ഒക്കെ ചെറുതായി കിടക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് ശരിയാക്കാൻ എന്താണ് വഴി?'), ('A', 'A', 'മൊബൈലിൽ നോക്കുന്നവർക്ക് എളുപ്പത്തിൽ കാണുന്ന രീതിയിൽ വെബ്സൈറ്റ് മാറ്റണം.'), ('V', 'wide', 'ഫോൺ ഫ്രണ്ട്\u200cലി അല്ലാത്ത സൈറ്റുകൾ ആളുകൾ പെട്ടെന്ന് ഒഴിവാക്കും.')],
 'ഫോണിൽ കാണാത്ത\nവെബ്സൈറ്റ് വ്യർത്ഥം', topics.CTAS['web'][1], theme='faq',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് മൊബൈലിൽ ശരിയായി കാണുന്നുണ്ടോ? ഫോൺ ഫ്രണ്ട്\u200cലി അല്ലാത്ത സൈറ്റുകൾക്ക് എന്ത് സംഭവിക്കും? വെബ്പ്ലാൻ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Is your website mobile-friendly? Why site layout matters for phone users. Comment below to get a web plan.',
 cap_mg='Ningalude website mobile-il sheriyayittundu ennariyamo? Comment cheyyu.')

duo('wbd163', 'ops_software', 'B', 'library', 'ഓർഡറുകൾ എല്ലാം\nഡയറിയിൽ എഴുതി\nവെക്കുകയാണോ?', [('A', 'wide', 'അനൂപേ, ഓർഡറുകളും സ്റ്റോക്കും ഡയറിയിൽ എഴുതി വെക്കുമ്പോൾ തെറ്റുകൾ വരാറുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇതിന് എന്താണ് പരിഹാരം?'), ('A', 'A', 'സ്ഥാപനത്തിലെ ജോലികൾക്കായി പ്രത്യേക സോഫ്റ്റ്\u200cവെയർ ഉപയോഗിക്കാം.'), ('V', 'wide', 'ഓർഡറും സ്റ്റോക്കും കൃത്യമായി അറിയാൻ ഇത് സഹായിക്കും.')],
 'കണക്കുകൾ കൃത്യമാക്കാൻ\nസോഫ്റ്റ്\u200cവെയർ വേണം', topics.CTAS['web'][1], theme='crm',
 cap_ml='ബിസിനസ്സിലെ ഓർഡറുകളും സ്റ്റോക്കും കൈകാര്യം ചെയ്യാൻ സോഫ്റ്റ്\u200cവെയർ എങ്ങനെ സഹായിക്കുന്നു? വെബ്പ്ലാൻ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='How software helps manage business orders and stock efficiently. Comment below for a web plan.',
 cap_mg='Business orders-um stock-um manage cheyyan software engane sahajikkunnu? Comment cheyyu.')

duo('wbd164', 'online_shop', 'A', 'metro', 'ഓൺലൈൻ പേയ്മെന്റ്\nതുടങ്ങും മുമ്പ്\nസൈറ്റിൽ എന്തൊക്കെ വേണം?', [('A', 'wide', 'കിരണേ, ഓൺലൈൻ വഴി പൈസ വാങ്ങാൻ വെബ്സൈറ്റിൽ ഗേറ്റ്\u200cവേ ഇടാറുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, അതിന് എന്തൊക്കെ വിവരങ്ങൾ വേണം?'), ('A', 'A', 'കെവൈസി പരിശോധന സമയത്ത് പേയ്\u200cമെന്റ് കമ്പനികൾ കൃത്യമായ വിവരങ്ങൾ ചോദിക്കും.'), ('V', 'wide', 'ബന്ധപ്പെടാനുള്ള വിവരങ്ങളും നിയമപരമായ പേജുകളും നിർബന്ധമാണ്.')],
 'വിശ്വാസയോഗ്യമായ\nപേജുകൾ വേണം', topics.CTAS['web'][0], theme='faq',
 cap_ml='വെബ്സൈറ്റിൽ ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ എന്തൊക്കെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം? നിങ്ങളുടെ സംശയങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='What things are needed on a website to get an online payment gateway approved? Share your thoughts.',
 cap_mg='Website-il online payment gateway kittan enthellokke karyangal shraddhikkണം? Share cheyyu.')

duo('wbt165', 'mvp_founder', 'B', 'gym', '3 കാര്യം:\nവെബ്സൈറ്റ് ചെയ്യും മുമ്പ്\nഇത് നോക്കൂ', [('A', 'wide', 'ജസ്റ്റിനേ, ബിസിനസ് വെബ്സൈറ്റ് തുടങ്ങുമ്പോൾ ആദ്യം ചെയ്യേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'റിയാ, ഇത് ചെയ്യാതെ മുന്നോട്ട് പോയാൽ പണം നഷ്ടപ്പെടാം.'), ('A', 'A', 'ഒന്ന്, ബിസിനസിന്റെ പേരിൽ സ്വന്തം ഡൊമെയ്ൻ ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'രണ്ട്, ഉപഭോക്താക്കൾക്ക് എളുപ്പം ബന്ധപ്പെടാൻ വ്യക്തമായ വിവരങ്ങൾ വേണം.')],
 'വെബ്സൈറ്റ് തുടങ്ങും മുമ്പ്\nഈ മൂന്ന് കാര്യം ഉറപ്പാക്കൂ', topics.CTAS['web'][1], theme='tip',
 cap_ml='ഒരു വെബ്സൈറ്റ് നിർമ്മിക്കുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്? വെബ്പ്ലാൻ അറിയാൻ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Three important things to check before building a website for your business. Comment below for a web plan.',
 cap_mg='Oru website nirmikkunnathinu munpu arinjirikkanulla moonnu karyangal enthellokke aanu? Comment cheyyu.')

duo('wbd166', 'service_business', 'A', 'beach', 'വെബ്സൈറ്റിന്റെ അഡ്രസ്\nനമ്മുടെ പേരിൽ\nതന്നെയാണോ?', [('A', 'wide', 'നിഖിലേ, ചിലരുടെ വെബ്സൈറ്റ് അഡ്രസിൽ വേറെ ഏതെങ്കിലും കമ്പനിയുടെ പേര് കാണാറുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, ഇത് ബിസിനസിനെ ബാധിക്കുമോ?'), ('A', 'A', 'ഡൊമെയ്നും കോഡും അഡ്മിൻ ആക്സസും പൂർണ്ണമായും നിങ്ങളുടെ പേരിൽ തന്നെ ആയിരിക്കണം.'), ('V', 'wide', 'അല്ലാത്തപക്ഷം പിന്നീട് വലിയ പ്രശ്നങ്ങൾ ഉണ്ടായേക്കാം.')],
 'സ്വന്തം ഡൊമെയ്ൻ\nഎപ്പോഴും സ്വന്തം പേരിൽ', topics.CTAS['web'][0], theme='new',
 cap_ml='വെബ്സൈറ്റും ഡൊമെയ്നും നിങ്ങളുടെ സ്വന്തം പേരിൽ ആയിരിക്കേണ്ടത് എന്ത്കൊണ്ട് പ്രധാനമാണ്? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Why your website domain and code must always be registered in your business name. Send this to your business friends.',
 cap_mg='Website-um domain-um ningalude peru thanne aayirikkanathu enthukondu pradhanam aanu? Ayachukodukku.')

