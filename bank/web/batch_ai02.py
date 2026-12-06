# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('wbd139', 'mvp_founder', 'A', 'rooftop', 'ആപ്പിൽ ഇരുപത് ഫീച്ചർ വേണമെന്ന് ആഗ്രഹം', [('A', 'wide', 'ശ്യാമേ, ആദ്യം തന്നെ വലിയൊരു ആപ്പ് ഉണ്ടാക്കണം.'), ('V', 'V', 'ആര്യേ, എല്ലാ ഫീച്ചറുകളും ഒരുമിച്ച് വേണമെന്നാണോ?'), ('A', 'A', 'അല്ല, പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന ചെറിയ പതിപ്പാണ് ആദ്യം വേണ്ടത്.'), ('V', 'wide', 'ലളിതമായി തുടങ്ങി പതുപ്പേ വികസിപ്പിക്കുക.')],
 'ചെറിയ തുടക്കം\nമികച്ച വിജയം', topics.CTAS['web'][1], theme='crm',
 cap_ml='ആദ്യം തന്നെ എല്ലാ ഫീച്ചറുകളുമുള്ള വലിയ ആപ്പ് ഉണ്ടാക്കാൻ നോക്കരുത്. പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന ഏറ്റവും ലളിതമായ പതിപ്പാണ് ആദ്യം വേണ്ടത്.',
 cap_en='Do not try to build a huge app with all features on day one. Start with the smallest version that solves the main problem.',
 cap_mg='Aadhyam thanne ella features-um ulla valiya app undakkan nokkaruth. Pradhana prashnam pariharikkunna ettawum lalithamaya pathippanu adhyam vendathu.')

duo('wbd140', 'ops_software', 'B', 'metro', 'സ്റ്റാഫിനും കണക്കിനും ഒരേ ലോഗിൻ', [('A', 'wide', 'കിരണേ, എല്ലാ ജീവനക്കാരും ഒരേ അക്കൗണ്ടിലാണ് ലോഗിൻ ചെയ്യുന്നത്.'), ('V', 'V', 'അഞ്ജലീ, അതൊരു സുരക്ഷാ പ്രശ്നമല്ലേ സർ?'), ('A', 'A', 'ഓരോ സ്റ്റാഫിനും പ്രത്യേകം ലോഗിനും റോളുകളും വേണം.'), ('V', 'wide', 'ഉത്തരവാദിത്തം ഉറപ്പാക്കാൻ ഇത് അത്യാവശ്യമാണ്.')],
 'വ്യത്യസ്ത ലോഗിൻ\nസുരക്ഷിതം', topics.CTAS['web'][0], theme='faq',
 cap_ml='എല്ലാ സ്റ്റാഫുകൾക്കും ഒരേ ലോഗിൻ നൽകുന്നത് ബിസിനസ്സ് വിവരങ്ങളുടെ സുരക്ഷയ്ക്ക് നല്ലതല്ല. ഓരോരുത്തർക്കും അവരവരുടെ ചുമതലകൾക്കനുസരിച്ചുള്ള ആക്സസ് നൽകുക.',
 cap_en='Giving all staff the same login is bad for business security. Provide role-based access to each person.',
 cap_mg='Ella staff-ukalkkum ore login nalkunnathu business vivarangalude surakshakkum nallathalla. Oruvarthukkum avarude chumathalakkanusarichulla access nalkuka.')

duo('wbd141', 'old_website', 'B', 'library', 'മൊബൈലിൽ തുറക്കുമ്പോൾ അക്ഷരം കാണാനില്ല', [('A', 'wide', 'അനൂപേ, കമ്പ്യൂട്ടറിൽ സൈറ്റ് കാണാൻ നല്ല ഭംഗിയുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, പക്ഷേ ഫോണിൽ തുറന്നാൽ ഒന്നും വായിക്കാൻ പറ്റുന്നില്ല.'), ('A', 'A', 'ഇന്നത്തെ കാലത്ത് മിക്കവരും ഫോണിലാണ് സൈറ്റ് നോക്കുന്നത്.'), ('V', 'wide', 'സൈറ്റ് എപ്പോഴും മൊബൈൽ ഫ്രണ്ട്ലി ആയിരിക്കണം.')],
 'മൊബൈൽ ഫ്രണ്ട്ലി\nഅത്യാവശ്യം', topics.CTAS['web'][1], theme='new',
 cap_ml='കംപ്യൂട്ടറിൽ മാത്രമല്ല, മൊബൈലിലും വെബ്സൈറ്റ് വ്യക്തമായി കാണണം. ഇന്ന് ഭൂരിഭാഗം ആളുകളും ഫോണിലാണ് വിവരങ്ങൾ തിരയുന്നത്.',
 cap_en='Your website must look good on mobile, not just computers. Most people browse on their phones today.',
 cap_mg='Computer-il mathramalla, mobile-ilum website vyakthamayi kananam. Innu bhooribhagam aalukalum phone-ilanu vivarangal thirayunnathu.')

toon('wbx10', 'online_shop', 'B', {'A': 'റിയ', 'B': 'അമ്മൂമ്മ', 'C': 'സോണിയ'}, 'ഇൻസ്റ്റഗ്രാം പേജ് പൂട്ടിയാൽ\nബിസിനസ് പൂട്ടുമോ?', [('A', 'അമ്മൂമ്മേ, ഇൻസ്റ്റഗ്രാം പേജ് ഹാക്ക് ആയി കിട്ടിയില്ല!'), ('B', 'റിയാ, സോഷ്യൽ മീഡിയ പ്ലാറ്റ്\u200cഫോം നമ്മുടേത് അല്ല.'), ('A', 'പിന്നെ നമ്മൾ എന്ത് ചെയ്യും അമ്മൂമ്മേ?'), ('B', 'സ്വന്തം വെബ്സൈറ്റോ ആപ്പോ ആണെങ്കിൽ ആരും അത് കളയുകയോ പൂട്ടുകയോ ഇല്ല.')],
 {'title': 'ഉടമസ്ഥത', 'rows': [('സോഷ്യൽ മീഡിയ', 'മാറിപ്പോകാം'), ('വെബ്സൈറ്റ്', 'നമ്മുടേത് മാത്രം'), ('ആപ്പ്', 'സുരക്ഷിതം')], 'total': ('തീരുമാനം', 'സ്വന്തം പ്ലാറ്റ്\u200cഫോം വേണം')},
 ['സോഷ്യൽ മീഡിയ പേജ് എപ്പോൾ വേണമെങ്കിലും നഷ്ടപ്പെടാം.', 'വെബ്സൈറ്റും ആപ്പും നിങ്ങളുടെ സ്വന്തം മേൽവിലാസത്തിൽ സൂക്ഷിക്കുക.'],
 'സ്വന്തം വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ\nബിസിനസ് എപ്പോഴും സുരക്ഷിതം.', topics.CTAS['web'][1], mentor='B', series='റിയയുടെ ബുട്ടീക്', ep=10, next='അടുത്ത സീസൺ', scene='shop', theme='faq',
 cap_ml='റിയയുടെ ബുട്ടീക്, എപ്പിസോഡ് 10: സോഷ്യൽ മീഡിയ പേജ് മാത്രം ആശ്രയിച്ചാൽ അപകടമാണ്. സ്വന്തം വെബ്സൈറ്റ് എപ്പോഴും സുരക്ഷിതമാണ്. വെബ്സൈറ്റ് എങ്ങനെ ബിസിനസിന് സഹായകരമാകും? വെബ്പ്ലാൻ അറിയാൻ WEBPLAN എന്ന് കമന്റ് ചെയ്യൂ.\nതുടർന്നും ഇതുപോലുള്ള വിവരങ്ങൾ ലഭിക്കാൻ പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en="Reeya's Boutique, episode 10: Relying only on social media is risky. Own your platform. Comment WEBPLAN to know more.\nFollow the page for more business tips.",
 cap_mg="Reeya's Boutique, episode 10: Social media page matram depend cheyyaruthu. Own website nallatha. Comment WEBPLAN to know more.\nFollow cheyyu.")

toon('wbx11', 'old_website', 'B', {'A': 'റിയ', 'B': 'അമ്മൂമ്മ', 'C': 'സോണിയ'}, 'വെബ്സൈറ്റ് ഉണ്ട്.\nആരും ഫോണിൽ നോക്കുന്നില്ല!', [('A', 'സോണിയേ, നമ്മുടെ സൈറ്റിൽ ആരും ഒന്നും വാങ്ങുന്നില്ല.'), ('B', 'റിയാ, ഫോണിൽ നോക്കുമ്പോൾ സൈറ്റ് ശരിയായി തുറക്കുന്നുണ്ടോ?'), ('A', 'അത് ഞാൻ ശ്രദ്ധിച്ചില്ല സോണിയേ.'), ('B', 'മൊബൈൽ ഫ്രണ്ട്\u200cലി അല്ലെങ്കിലും വേഗത്തിൽ ലോഡ് ആയില്ലെങ്കിലും കസ്റ്റമർ പോകും.')],
 {'title': 'സൈറ്റ് ബേസിക്സ്', 'rows': [('മൊബൈൽ വ്യൂ', 'ശരിയായിരിക്കണം'), ('വേഗത', 'പെട്ടെന്ന് ലോഡ് ആവണം'), ('കോൺടാക്റ്റ്', 'വ്യക്തമായിരിക്കണം')], 'total': ('ശ്രദ്ധിക്കുക', 'ബേസിക്സ് പ്രധാനം')},
 ['വെബ്സൈറ്റ് മൊബൈൽ ഫ്രണ്ട്\u200cലി ആയിരിക്കണം.', 'പെട്ടെന്ന് ലോഡ് ആവുന്നതും വ്യക്തമായ കോൺടാക്റ്റ് വിവരങ്ങൾ ഉള്ളതുമായിരിക്കണം.'],
 'സൈറ്റിന്റെ വേഗതയും ഫോൺ വ്യൂവും\nവളരെ പ്രധാനമാണ്.', topics.CTAS['web'][1], mentor='B', series='റിയയുടെ ബുട്ടീക്', ep=11, next='അടുത്ത സീസൺ', scene='shop', theme='faq',
 cap_ml='റിയയുടെ ബുട്ടീക്, എപ്പിസോഡ് 11: വെബ്സൈറ്റ് ഉണ്ടെങ്കിൽ മാത്രം പോരാ, അത് മൊബൈൽ ഫ്രണ്ട്\u200cലി ആയിരിക്കണം. വെബ്സൈറ്റ് പ്ലാൻ ചെയ്യാൻ WEBPLAN എന്ന് കമന്റ് ചെയ്യൂ.\nതുടർന്നും ഇതുപോലുള്ള വിവരങ്ങൾ ലഭിക്കാൻ പേജ് ഫോളോ ചെയ്യൂ.',
 cap_en="Reeya's Boutique, episode 11: Having a website is not enough, it must be mobile friendly. Comment WEBPLAN to get a plan.\nFollow the page for more business tips.",
 cap_mg="Reeya's Boutique, episode 11: Website mathram pora, mobile friendly aayirikanam. Comment WEBPLAN to plan.\nFollow cheyyu.")

