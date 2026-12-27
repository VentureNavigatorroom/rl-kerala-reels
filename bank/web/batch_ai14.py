# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd193', 'no_website', 'A', 'office', 'ഇൻസ്റ്റാഗ്രാം മാത്രം പോരാ\nസ്വന്തമായി വെബ്സൈറ്റ് വേണം', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രമാണ് ബിസിനസിന് ഉള്ളത്.'), ('V', 'V', 'നേഹ, അത് പൂട്ടിയാൽ പിന്നെ കസ്റ്റമേഴ്സിനെ എങ്ങനെ കിട്ടും?'), ('A', 'A', 'ഇൻസ്റ്റാഗ്രാം പേജ് നഷ്ടപ്പെട്ടേക്കാം, എന്നാൽ വെബ്സൈറ്റ് നിങ്ങളുടെ സ്വന്തമാണ്.'), ('V', 'wide', 'ബിസിനസിന് എപ്പോഴും സ്വന്തമായി ഒരു വെബ്സൈറ്റ് ഉണ്ടായിരിക്കണം.')],
 'സ്വന്തം ഡൊമൈൻ വേണം\nപേജ് മാത്രം പോരാ', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം നമ്പാക്കി ബിസിനസ് നടത്തുന്നവർ അറിയാൻ.',
 cap_en='Why an Instagram page alone is not enough for your business.',
 cap_mg='Instagram page mathram alla, swantham website venam businessinu.')

duo('wbt194', 'online_shop', 'B', 'home', '3 കാര്യം:\nഓൺലൈൻ പേയ്മെന്റ് തുടങ്ങും മുമ്പ്', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ സെറ്റ് ചെയ്യുകയാണ്.'), ('V', 'V', 'സ്നേഹേ, ഇതിന് എന്തൊക്കെയാണ് വെബ്സൈറ്റിൽ വേണ്ടത്?'), ('A', 'A', 'കെവൈസി സമയത്ത് വെബ്സൈറ്റും ആപ്പ് വിവരങ്ങളും ചോദിക്കാറുണ്ട്.'), ('V', 'wide', 'പേയ്മെന്റ് തുടങ്ങും മുമ്പ് വിവരങ്ങൾ കൃത്യമാക്കുക.')],
 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക്\nവെബ്സൈറ്റ് വിവരങ്ങൾ വേണം', topics.CTAS['web'][0], theme='tip',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് തുടങ്ങുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='Things to check before setting up online payments on your website.',
 cap_mg='Online payment thudangunnu mumb websiteil ennalum venam.')

duo('wbd195', 'app_idea', 'A', 'rooftop', 'ആപ്പ് ഐഡിയ ഉണ്ടോ?\nആദ്യം എന്താണ് ചെയ്യേണ്ടത്?', [('A', 'wide', 'ശ്യാമേ, വലിയൊരു ആപ്പ് ഉണ്ടാക്കാനാണ് പ്ലാൻ.'), ('V', 'V', 'ആര്യേ, തുടക്കത്തിൽ തന്നെ മുഴുവൻ ഫീച്ചറും വേണോ?'), ('A', 'A', 'ഏറ്റവും ചെറിയ വേർഷൻ ആയ എംവിപി ആദ്യം ഇറക്കാം.'), ('V', 'wide', 'പ്രധാന പ്രശ്നം പരിഹരിക്കുന്നതാണ് എംവിപി.')],
 'ചെറിയ എംവിപിയുമായി\nതുടക്കം കുറിക്കൂ', topics.CTAS['web'][1], theme='faq',
 cap_ml='പുതിയ ആപ്പ് ഐഡിയ ഉള്ളവർ അറിഞ്ഞിരിക്കേണ്ട MVP പ്രിൻസിപ്പൽ.',
 cap_en='Why you should start with an MVP for your new app idea.',
 cap_mg='App idea undel adhyam MVP thudanguka.')

duo('wbd196', 'ops_software', 'A', 'metro', 'ഓർഡറുകൾ എല്ലാം ഇപ്പോഴും\nഡയറിയിൽ എഴുതുകയാണോ?', [('A', 'wide', 'കിരണേ, സ്റ്റോക്കും ഓർഡറുകളും മാനേജ് ചെയ്യാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'അഞ്ജലീ, ഇതിനായി ഒരു സോഫ്റ്റ്\u200cവെയർ ഉപയോഗിച്ചാലോ?'), ('A', 'A', 'ടീമിനായി സോഫ്റ്റ്\u200cവെയർ ഉണ്ടെങ്കിൽ ജോലി എളുപ്പമാകും.'), ('V', 'wide', 'ഓട്ടോമേഷൻ വഴി ബിസിനസ് വേഗത്തിലാക്കാം.')],
 'ടീം സോഫ്റ്റ്\u200cവെയർ വഴി\nജോലികൾ എളുപ്പമാക്കൂ', topics.CTAS['web'][1], theme='new',
 cap_ml='ബിസിനസ് ഓപ്പറേഷൻസ് എളുപ്പമാക്കാൻ സോഫ്റ്റ്\u200cവെയർ ഉപയോഗിക്കാം.',
 cap_en='How business software helps manage orders and team operations.',
 cap_mg='Team software use cheythu business operations easy aakkuka.')

duo('wbd197', 'service_business', 'B', 'metro', 'വെബ്സൈറ്റിന്റെ അഡ്രസ്\nനിങ്ങളുടെ പേരിൽ ആണോ?', [('A', 'wide', 'കിരണേ, ഡെവലപ്പർ ആണ് ഡൊമൈൻ രജിസ്റ്റർ ചെയ്തത്.'), ('V', 'V', 'അഞ്ജലീ, പിന്നീട് അഡ്രസ് മാറ്റാൻ പറ്റാതെ വന്നാലോ?'), ('A', 'A', 'ഡൊമൈനും അഡ്മിൻ ആക്സസും ബിസിനസിന്റെ പേരിൽ വേണം.'), ('V', 'wide', 'ഉടമസ്ഥത എപ്പോഴും നിങ്ങളുടെ കയ്യിൽ ആയിരിക്കണം.')],
 'ഡൊമൈൻ ഉടമസ്ഥത\nനിങ്ങളുടെ പേരിൽ തന്നെ', topics.CTAS['web'][0], theme='crm',
 cap_ml='വെബ്സൈറ്റ് ഡൊമൈൻ രജിസ്റ്റർ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യം.',
 cap_en='Make sure your website domain is registered in your business name.',
 cap_mg='Website domain swantham peril thanne register cheyyuka.')

duo('wbd198', 'mvp_founder', 'B', 'metro', 'ട്രസ്റ്റ് പേജുകൾ ഇല്ലെങ്കിൽ\nകസ്റ്റമർ വിശ്വസിക്കില്ല', [('A', 'wide', 'കിരണേ, വെബ്സൈറ്റിൽ പ്രൈവസി പോളിസി പേജ് ഇല്ല.'), ('V', 'V', 'അഞ്ജലീ, ഇത് കസ്റ്റമേഴ്സിൽ സംശയം ഉണ്ടാക്കില്ലേ?'), ('A', 'A', 'ടേംസ്, പ്രൈവസി, റിഫണ്ട് പേജുകൾ വിശ്വാസം കൂട്ടും.'), ('V', 'wide', 'ഓൺലൈൻ ബിസിനസിന് ഇവ വളരെ അത്യാവശ്യമാണ്.')],
 'ട്രസ്റ്റ് പേജുകൾ\nവിശ്വാസ്യത നൽകും', topics.CTAS['web'][1], theme='faq',
 cap_ml='വെബ്സൈറ്റിൽ ട്രസ്റ്റ് പേജുകൾ ഉണ്ടാകേണ്ടതിന്റെ പ്രാധാന്യം.',
 cap_en='Why privacy and terms pages build trust on your website.',
 cap_mg='Websiteil privacy pageum terms pageum nalla viswasam tharum.')

