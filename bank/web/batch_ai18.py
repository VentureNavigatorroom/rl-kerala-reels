# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd213', 'no_website', 'A', 'office', 'ഇൻസ്റ്റാഗ്രാം മാത്രം പോരെ ബിസിനസിന്?', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രമാണ് കച്ചവടത്തിന് ഉള്ളത്.'), ('V', 'V', 'നേഹ, അത് പെട്ടെന്ന് ബ്ലോക്ക് ആയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'പേജ് പൂട്ടിയാൽ പിന്നെ കസ്റ്റമേഴ്സ് ആ വഴി വരില്ല.'), ('V', 'wide', 'സ്വന്തം വെബ്\u200cസൈറ്റ് ഉണ്ടെങ്കിൽ കച്ചവടം സുരക്ഷിതം.')],
 'ഡിജിറ്റൽ കച്ചവടത്തിന്\nസ്വന്തം മേൽവിലാസം വേണം', topics.CTAS['web'][0], theme='crm',
 cap_ml='സോഷ്യൽ മീഡിയ അക്കൗണ്ട് നഷ്ടപ്പെട്ടാൽ ബിസിനസ്സ് തകരാതിരിക്കാൻ സ്വന്തം വെബ്\u200cസൈറ്റ് വേണം. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Protect your business from social media account losses with your own website. Share this with your friends.',
 cap_mg='Social media account poyal business riskil aakathirikkan website venam. ithu koottukarkku ayachu kodukku.')

duo('wbd214', 'online_shop', 'A', 'home', 'ഓൺലൈൻ പേയ്മെന്റിന് എന്തൊക്കെ വേണം?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ എളുപ്പമാണോ?'), ('V', 'V', 'സ്നേഹേ, അവർ സൈറ്റിൽ കൃത്യമായ വിവരങ്ങൾ ചോദിക്കാറുണ്ട്.'), ('A', 'A', 'കെവൈസി സമയത്ത് വെബ്\u200cസൈറ്റ് വിവരങ്ങൾ നൽകണം.'), ('V', 'wide', 'വിശ്വാസ്യതക്കായി ടേംസ് പേജും നിർബന്ധമാണ്.')],
 'പേയ്മെന്റ് സെറ്റപ്പുകൾക്ക്\nകൃത്യമായ സൈറ്റ് വേണം', topics.CTAS['web'][1], theme='faq',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ വെബ്\u200cസൈറ്റിൽ എന്തൊക്കെ വിവരങ്ങൾ വേണമെന്ന് നോക്കാം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Know what details your website needs before setting up online payments. Comment your doubts below.',
 cap_mg='Online payment gateway edukkumbol websiteil enthenkilum veno? ningalude doubts thazhe comment cheyyoo.')

duo('wbd216', 'old_website', 'B', 'library', 'ഫോണിൽ വെബ്\u200cസൈറ്റ് ശരിയായി\nകാണുന്നില്ലേ?', [('A', 'wide', 'അനൂപേ, കമ്പ്യൂട്ടറിൽ സൈറ്റ് കാണാൻ നല്ല ഭംഗിയാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നാൽ ഫോണിൽ തുറന്നാൽ അക്ഷരങ്ങൾ കാണാൻ പറ്റുന്നില്ല.'), ('A', 'A', 'മൊബൈൽ ഫ്രണ്ട്\u200cലി അല്ലാത്ത സൈറ്റുകൾക്ക് ആളുകൾ പോകും.'), ('V', 'wide', 'ഫോണിലും ഭംഗിയായി പ്രവർത്തിക്കുന്ന സൈറ്റ് വേണം.')],
 'മൊബൈൽ ഫ്രണ്ട്\u200cലി സൈറ്റ്\nകച്ചവടത്തിന് അത്യാവശ്യം', topics.CTAS['web'][0], theme='new',
 cap_ml='ഫോണിൽ കൃത്യമായി പ്രവർത്തിക്കാത്ത വെബ്\u200cസൈറ്റുകൾ ബിസിനസിനെ ബാധിക്കും. നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='Websites that do not work well on phones affect business. Comment your thoughts below.',
 cap_mg='Phonesil work aakathirikkunna websites businessne baadhikkum. Ningalude abhiprayam comment cheyyoo.')

duo('wbd217', 'ops_software', 'B', 'metro', 'ഓർഡറുകൾ ഡയറിയിൽ എഴുതി വെക്കാറുണ്ടോ?', [('A', 'wide', 'കിരണേ, ഓർഡറുകളും സ്റ്റോക്കും ഡയറിയിൽ നോക്കിയാണ് ചെയ്യുന്നത്.'), ('V', 'V', 'അഞ്ജലീ, ബിസിനസ് വളരുമ്പോൾ ഇതൊക്കെ ബുദ്ധിമുട്ടാകില്ലേ?'), ('A', 'A', 'ടീമിനായി ചെറിയൊരു സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കിക്കൂടേ?'), ('V', 'wide', 'സ്റ്റോക്കും ബുക്കിംഗും എല്ലാം അതിൽ നടക്കും.')],
 'ഓപ്പറേഷൻസ് ഓട്ടോമേറ്റ് ചെയ്താൽ\nസമയം ലാഭിക്കാം', topics.CTAS['web'][1], theme='crm',
 cap_ml='ബിസിനസ് പ്രവർത്തനങ്ങൾ എളുപ്പമാക്കാൻ സോഫ്റ്റ്\u200cവെയർ ഉപയോഗിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. അഭിപ്രായങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='See how software can make business operations easier. Comment your thoughts below.',
 cap_mg='Business activities eluppamakkan software use cheyyunnathu engane ennu nokku. Abhiprayangal comment cheyyoo.')

duo('wbd218', 'service_business', 'B', 'gym', 'ഡൊമെയ്ൻ പേര് ആരുടെ പേരിൽ വേണം?', [('A', 'wide', 'ജസ്റ്റിനേ, വെബ്\u200cസൈറ്റ് ഡൊമെയ്ൻ ആരുടെ പേരിലാണ് എടുത്തത്?'), ('V', 'V', 'റിയാ, ഡെവലപ്പറുടെ പേരിലാണോ അതോ കമ്പനിയുടെ പേരിലാണോ?'), ('A', 'A', 'സ്വന്തം പേരിൽ അല്ലെങ്കിൽ പിന്നീട് വലിയ പ്രശ്നമാകും.'), ('V', 'wide', 'ഡൊമെയ്ൻ ലൈസൻസും അക്കൗണ്ടും നമ്മുടേതായിരിക്കണം.')],
 'ഡൊമെയ്ൻ സ്വന്തം പേരിൽ\nമാത്രം വാങ്ങി വെക്കുക', topics.CTAS['web'][0], theme='faq',
 cap_ml='വെബ്\u200cസൈറ്റ് ഡൊമെയ്ൻ സ്വന്തം ബിസിനസ്സിന്റെ പേരിൽ തന്നെ രജിസ്റ്റർ ചെയ്യാൻ ശ്രദ്ധിക്കുക. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Make sure to register your website domain in your business name. Comment your doubts.',
 cap_mg='Website domain thante business nameil thanne register cheyyan sradhikkuka. Doubts comment cheyyoo.')

duo('wbd219', 'app_idea', 'B', 'gym', 'വെബ്\u200cസൈറ്റിൽ ട്രസ്റ്റ് പേജ് വേണോ?', [('A', 'wide', 'ജസ്റ്റിനേ, കസ്റ്റമേഴ്സ് സൈറ്റിൽ വരുമ്പോൾ എന്ത് നോക്കും?'), ('V', 'V', 'റിയാ, പ്രൈവസി പോളിസിയും ടേംസ് പേജും കാണാറുണ്ടോ?'), ('A', 'A', 'ഇതൊക്കെ ഉണ്ടെങ്കിൽ ഉപഭോക്താക്കൾക്ക് വിശ്വാസം കൂടും.'), ('V', 'wide', 'നിയമപരമായ കാര്യങ്ങളും ഇതിൽ വരും.')],
 'വിശ്വാസ്യത നൽകാൻ\nട്രസ്റ്റ് പേജുകൾ വേണം', topics.CTAS['web'][1], theme='new',
 cap_ml='വെബ്\u200cസൈറ്റിൽ പ്രൈവസി പോളിസി പേജുകൾ എന്തിനാണ് പ്രധാനമെന്ന് അറിയാമോ? നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know why privacy policy pages are important on a website? Comment your doubts below.',
 cap_mg='Websiteil privacy policy pages enthanu important ennu ariyamo? Ningalude doubts thazhe comment cheyyoo.')

