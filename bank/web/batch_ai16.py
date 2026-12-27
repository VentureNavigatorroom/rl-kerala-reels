# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd200', 'online_shop', 'B', 'home', 'ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക്\nസൈറ്റ് വേണം', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ പേയ്മെന്റ് ബട്ടൺ ഇടാൻ നോക്കിയപ്പോൾ ആപ്പ് ചോദിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, പണം വാങ്ങാൻ എന്തിനാണ് വെബ്സൈറ്റും ആപ്പും ഒക്കെ?'), ('A', 'A', 'പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കെവൈസി സമയത്ത് ബിസിനസ് വിവരങ്ങൾ പരിശോധിക്കും.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങളുള്ള സൈറ്റ് ഉണ്ടെങ്കിൽ തടസ്സമില്ലാതെ പണം വാങ്ങാം.')],
 'പേയ്മെന്റ് ലൈവ് ആകാൻ\nവിവരങ്ങൾ കൃത്യമാക്കണം', topics.CTAS['web'][1], theme='faq',
 cap_ml='ഓൺലൈൻ പണം സ്വീകരിക്കാൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ സെറ്റ് ചെയ്യുമ്പോൾ അവർ വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് വിവരങ്ങൾ ചോദിക്കും. കെവൈസി പൂർത്തിയാക്കാൻ ഇത് അത്യാവശ്യമാണ്.',
 cap_en='When setting up online payments, gateways ask for your website or app details during KYC verification. Clear business pages build trust and compliance.',
 cap_mg='Online payment edkkumbol gateways website details chothikkum. KYC complete cheyyan ithu romba mukhyamanu.')

duo('wbd202', 'old_website', 'B', 'library', 'ഫോണിൽ തുറന്നാൽ വെബ്സൈറ്റ് കാണാൻ\nപറ്റുന്നില്ലേ?', [('A', 'wide', 'അനൂപേ, കമ്പ്യൂട്ടറിൽ സൈറ്റ് കാണാം, പക്ഷേ ഫോണിൽ തുറന്നാൽ വഷളാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇതുകൊണ്ട് എന്താണ് കുഴപ്പം, ആളുകൾ നോക്കില്ലേ?'), ('A', 'A', 'മിക്കവരും ഫോണിലാണ് സൈറ്റ് നോക്കുന്നത്, മൊബൈൽ ഫ്രെಂಡ್ലി അല്ലെങ്കിൽ പോകും.'), ('V', 'wide', 'ഫോണിലും വേഗത്തിൽ തുറക്കുന്ന വെബ്സൈറ്റ് വേണം.')],
 'ഫോണിൽ ശരിയായി കാണാത്ത\nസൈറ്റ് മാറ്റണം', topics.CTAS['web'][0], theme='crm',
 cap_ml='കമ്പ്യൂട്ടറിൽ നന്നായി കാണുന്ന വെബ്സൈറ്റ് മൊബൈലിൽ തുറക്കുമ്പോൾ ശരിയായി കാണുന്നില്ലെങ്കിൽ കസ്റ്റമേഴ്സ് മടങ്ങിപ്പോകും. സൈറ്റ് എല്ലാ ഫോണിലും ഒരേപോലെ പ്രവർത്തിക്കണം.',
 cap_en="If your website doesn't load properly on mobile phones, you will lose visitors. Ensure your site is mobile-friendly and fast.",
 cap_mg='Computeril nannaayi kannunna website mobileil thurakkumbol shariyayi kanunnillel customers pokum. Mobile friendly aayirikkണം.')

duo('wbd203', 'service_business', 'A', 'metro', 'വെബ്സൈറ്റിന്റെ ഡൊമൈൻ ആരുടെ പേരിൽ?', [('A', 'wide', 'കിരണേ, വെബ്സൈറ്റിന്റെ അഡ്രസ് ഡെവലപ്പറുടെ അക്കൗണ്ടിലാണോ രജിസ്റ്റർ ചെയ്തത്?'), ('V', 'V', 'അഞ്ജലീ, അതുകൊണ്ട് എന്താ കുഴപ്പം, ഡെവലപ്പർ നോക്കിക്കൊള്ളുമല്ലോ?'), ('A', 'A', 'നാളെ ഡെവലപ്പറുമായി പ്രശ്നമുണ്ടായാൽ സൈറ്റും അഡ്രസും നഷ്ടപ്പെടാം.'), ('V', 'wide', 'ഡൊമൈനും അഡ്മിൻ ആക്സസും എപ്പോഴും സ്വന്തം പേരിൽ തന്നെ ആയിരിക്കണം.')],
 'സൈറ്റിന്റെ പൂർണ്ണ നിയന്ത്രണം\nനിങ്ങളുടെ കൈയിൽ വേണം', topics.CTAS['web'][1], theme='faq',
 cap_ml='വെബ്സൈറ്റ് ഡൊമൈൻ നെയിം എപ്പോഴും നിങ്ങളുടെയോ ബിസിനസിന്റെയോ പേരിൽ മാത്രം രജിസ്റ്റർ ചെയ്യുക. ഡെവലപ്പറെ പൂർണ്ണമായി ആശ്രയിച്ച് അഡ്രസ് അവരുടെ പേരിൽ എടുത്താൽ പിന്നീട് ബുദ്ധിമുട്ടാകും.',
 cap_en="Always register your website domain name in your own or your business's name. Never let the developer keep ownership of your address.",
 cap_mg='Website domain name ennum swantham peril thanne register cheyyuka. Developerude peril eduthal pinne panikkavum.')

duo('wbd204', 'ops_software', 'B', 'hospital', 'സ്റ്റോക്കും ഓർഡറും ഡയറിയിൽ\nഎഴുതുകയാണോ?', [('A', 'wide', 'ജോസഫേ, ഓർഡറുകളും സ്റ്റോക്കും ഇപ്പോഴും ബുക്കിലും ഡയറിയിലുമാണോ നോക്കുന്നത്?'), ('V', 'V', 'ലക്ഷ്മീ, പിന്നെ എങ്ങനെയാണ് ശരിയാക്കേണ്ടത്, സോഫ്റ്റ്\u200cവെയർ വേണമോ?'), ('A', 'A', 'ടീമിനായി ചെറിയൊരു സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കിയാൽ ജോലികൾ എളുപ്പമാകും.'), ('V', 'wide', 'സ്റ്റോക്കും ഓർഡറും ഒരിടത്ത് തന്നെ കൃത്യമായി മാനേജ് ചെയ്യാം.')],
 'കൃത്യമായ സോഫ്റ്റ്\u200cവെയർ\nകൂടെയുണ്ടെങ്കിൽ പണികൾ\nവേഗത്തിലാക്കാം', topics.CTAS['web'][0], theme='new',
 cap_ml='വ്യാപാരത്തിൽ സ്റ്റോക്കും ഓർഡറുകളും മാനേജ് ചെയ്യാൻ ബുദ്ധിമുട്ടുണ്ടോ? ടീമിനായി ഒരു ചെറിയ സോഫ്റ്റ്\u200cവെയർ ഉണ്ടെങ്കിൽ ഡയറി നോക്കി സമയം കളയേണ്ടി വരില്ല.',
 cap_en='Struggling to manage stock and orders in notebooks? A simple software for your team can track everything in one place efficiently.',
 cap_mg='Stockum ordersum dairyil ezhuthi vekkunnathinu pakaram oru chinna software use cheyyunnathaanu nallathu.')

duo('wbd205', 'app_idea', 'B', 'gym', 'ആപ്പ് ഐഡിയ ഉണ്ടോ? ആദ്യം ഇത് ചെയ്യൂ', [('A', 'wide', 'ജസ്റ്റിനേ, മനസിൽ ഒരു സൂപ്പർ ആപ്പ് ഐഡിയ ഉണ്ട്, ഉടൻ ഡെവലപ്പറെ കാണാമോ?'), ('V', 'V', 'റിയാ, ആദ്യം ഫീച്ചറുകൾ ഒക്കെ എഴുതി വെക്കേണ്ടേ?'), ('A', 'A', 'ആദ്യം കസ്റ്റമറുടെ പ്രശ്നം എന്താണെന്ന് കൃത്യമായി മനസ്സിലാക്കുക.'), ('V', 'wide', 'ആവശ്യമില്ലാത്ത ഫീച്ചറുകൾ ഒഴിവാക്കി പ്രധാന പ്രശ്നത്തിന് പരിഹാരം കാണുക.')],
 'ആശയത്തിന് വ്യക്തത വന്നാൽ\nബിസിനസ് എളുപ്പമാകും', topics.CTAS['web'][1], theme='crm',
 cap_ml='പുതിയൊരു ആപ്പ് അല്ലെങ്കിൽ വെബ്സൈറ്റ് തുടങ്ങും മുമ്പ് കസ്റ്റമറുടെ യഥാർത്ഥ പ്രശ്നം എന്താണെന്ന് വ്യക്തമായി മനസ്സിലാക്കുക. അനാവശ്യ ഫീച്ചറുകൾ ഒഴിവാക്കി കൃത്യമായ പ്ലാൻ ഉണ്ടാക്കുക.',
 cap_en='Before building an app, clearly define the core problem you are solving. Focus on what moves the business rather than adding too many features.',
 cap_mg='Puthiya app thudangumbol enthukondu ithu thevamenru ariyuka. Basic problem solve cheyyunna reethiyil plan cheyyuka.')

