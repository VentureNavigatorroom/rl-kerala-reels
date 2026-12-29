# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbd257', 'insta_only', 'B', 'office', 'ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം മതിയോ\nബിസിനസിന്?\nപേജ് പൂട്ടിയാൽ?', [('A', 'wide', 'രാഹുലേ, ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം ഉണ്ടെങ്കിൽ അക്കൗണ്ട് ബാൻ ആയാൽ കച്ചവടം നിൽക്കും.'), ('V', 'V', 'നേഹ, അക്കൗണ്ട് പോയാൽ പിന്നെ എങ്ങനെ ഉപഭോക്താക്കളെ കിട്ടും?'), ('A', 'A', 'സ്വന്തം വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് ഉണ്ടെങ്കിൽ ആ പേയ്മെന്റും ഡാറ്റയും സേഫ് ആണ്.'), ('V', 'wide', 'ഡിജിറ്റൽ ലോകത്ത് സ്വന്തം വിലാസം വേണം.')],
 'സ്വന്തം വെബ്സൈറ്റ്\nഎപ്പോഴും കൂടെയുണ്ട്', topics.CTAS['web'][0], theme='crm',
 cap_ml='ഇൻസ്റ്റാഗ്രാം പേജ് മാത്രം ആശ്രയിച്ച് ബിസിനസ് നടത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യം.',
 cap_en='Why relying only on an Instagram page for business is risky.',
 cap_mg='Instagram page mathram asrayich business nadathumbol sradhikkenda karyam.')

duo('wbd258', 'old_website', 'B', 'library', 'വെബ്സൈറ്റ് ഫോണിൽ തുറക്കുമ്പോൾ\nഅക്ഷരങ്ങൾ കാണാൻ\nവളരെ ബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'അനൂപേ, പഴയ ഡിസൈൻ ഉള്ള സൈറ്റ് ഫോണിൽ തുറന്നാൽ അക്ഷരങ്ങൾ വളരെ ചെറുതായിരിക്കും.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഫോണിൽ നോക്കുന്നവർ പെട്ടെന്ന് തന്നെ സൈറ്റ് അടച്ചു പോകും.'), ('A', 'A', 'എല്ലാ ഫോണിലും ടാബ്ലറ്റിലും കമ്പ്യൂട്ടറിലും ഒരുപോലെ കാണുന്ന രീതി വേണം.'), ('V', 'wide', 'മൊബൈൽ ഫ്രണ്ട്ലി ഡിസൈൻ ഉപഭോക്താക്കൾക്ക് അത്യാവശ്യമാണ്.')],
 'ഫോണിൽ ശരിയായില്ലെങ്കിൽ\nകച്ചവടം പോയി', topics.CTAS['web'][1], theme='faq',
 cap_ml='നിങ്ങളുടെ വെബ്സൈറ്റ് മൊബൈൽ ഫോണിൽ എളുപ്പത്തിൽ ഉപയോഗിക്കാൻ പറ്റുന്നുണ്ടോ?',
 cap_en='Is your website easy to view and use on a mobile phone?',
 cap_mg='Ningalude website mobile phoneil eluppathil upayogikkan pattunundo?')

duo('wbd259', 'online_shop', 'B', 'rooftop', 'ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nതുടരാൻ വെബ്സൈറ്റിൽ\nഎന്ത് വേണം?', [('A', 'wide', 'ശ്യാമേ, ഓൺലൈൻ പേയ്മെന്റ് സ്വീകരിക്കുന്നതിന് മുമ്പ് പ്ലാറ്റ്\u200cഫോം ചില വിവരങ്ങൾ ചോദിക്കും.'), ('V', 'V', 'ആര്യേ, സൈറ്റിൽ കൃത്യമായ കോൺടാക്റ്റ് വിവരങ്ങളും നിയമങ്ങളും ഉണ്ടോ?'), ('A', 'A', 'ടേംസ്, പ്രൈവസി, റിഫണ്ട് പേജുകൾ വെബ്സൈറ്റിൽ നിർബന്ധമായും ചേർക്കണം.'), ('V', 'wide', 'ഇവ ഉപഭോക്താക്കൾക്ക് കമ്പനിയിൽ വിശ്വാസം ഉണ്ടാക്കും.')],
 'വിശ്വാസമാണ്\nഓൺലൈൻ വ്യാപാരത്തിന്റെ അടിത്തറ', topics.CTAS['web'][0], theme='new',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് തുടങ്ങും മുമ്പ് വെബ്സൈറ്റിൽ എന്തൊക്കെ നിയമങ്ങൾ പാലിക്കണം?',
 cap_en='Important pages to add on your website before starting online payments.',
 cap_mg='Online payment thudangum munbu websiteil entokke niyamangal palikkanam?')

duo('wbt260', 'service_business', 'B', 'home', '3 കാര്യം:\nവെബ്സൈറ്റ് പണികൾക്ക്\nമുമ്പ് ഇത് നോക്കൂ', [('A', 'wide', 'അരുണേ, ബിസിനസിന് വെബ്സൈറ്റ് ചെയ്യുമ്പോൾ ആദ്യം ഫീച്ചറുകൾ അല്ല നോക്കേണ്ടത്.'), ('V', 'V', 'സ്നേഹേ, ഏറ്റവും ലളിതമായ പതിപ്പ് ആദ്യം ഉണ്ടാക്കി കസ്റ്റമറുടെ മുന്നിൽ എത്തിക്കണം.'), ('A', 'A', 'ബിസിനസിന്റെ പേരിൽ തന്നെ ഡൊമെയ്ൻ അഡ്രസ് വാങ്ങിയിരിക്കണം.'), ('V', 'wide', 'ആദ്യം പ്രധാന പ്രശ്നം പരിഹരിക്കുന്ന ചെറിയ വെർഷൻ ചെയ്യുക.')],
 'ചെറിയ തുടക്കം\nവലിയ മാറ്റം തരും', topics.CTAS['web'][1], theme='tip',
 cap_ml='ബിസിനസിനായി ഒരു വെബ്സൈറ്റ് പണികൾ തുടങ്ങും മുമ്പ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.',
 cap_en='Key things to check before starting your business website development.',
 cap_mg='Businessinayi oru website panikal thudangum munbu arinjirikkenda pradhana karyangal.')

duo('wbd262', 'ops_software', 'A', 'classroom', 'സ്റ്റാഫുകൾക്കും ഓർഡറുകൾക്കും\nഒരു സോഫ്റ്റ്\u200cവെയർ\nഎപ്പോൾ വേണം?', [('A', 'wide', 'ആദർശേ, ഓർഡറുകളും സ്റ്റോക്കും ബുക്കുകളിൽ എഴുതി വെച്ച് മടുത്തോ?'), ('V', 'V', 'നിമ്മീ, ഇതെല്ലാം മാനേജ് ചെയ്യാൻ സ്വന്തമായി ഒരു സോഫ്റ്റ്\u200cവെയർ വേണം.'), ('A', 'A', 'ബിസിനസ് വളരുമ്പോൾ ബുക്കിംഗും ഓർഡറുകളും ഓർമ്മയിൽ വെക്കാൻ പറ്റില്ല.'), ('V', 'wide', 'കൃത്യമായ ഓട്ടോമേഷൻ വഴി സമയം ലാഭിക്കാം.')],
 'കണക്കുകൾ കൃത്യമായാൽ\nബിസിനസ് സുഗമമാകും', topics.CTAS['web'][1], theme='faq',
 cap_ml='ബിസിനസ് പ്രവർത്തനങ്ങൾക്കായി സ്വന്തമായി ഒരു സോഫ്റ്റ്\u200cവെയർ എപ്പോഴാണ് ആവശ്യംവരുന്നത്?',
 cap_en='When does your growing business need custom software for operations?',
 cap_mg='Business പ്രവർത്തനങ്ങൾക്കായി സ്വന്തമായി ഒരു software എപ്പോഴാണ് ആവശ്യംവരുന്നത്?')

duo('wbd263', 'no_website', 'B', 'office', 'ബിസിനസിന് സ്വന്തമായി\nവെബ്സൈറ്റ് വേണം\nആദ്യം ആർക്കൊക്കെ?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് പുതിയതായി തുടങ്ങുന്ന സുഹൃത്തുക്കൾ പലപ്പോഴും വെബ്സൈറ്റ് വൈകിപ്പിക്കാറുണ്ട്.'), ('V', 'V', 'നേഹ, എന്നാൽ ഗൂഗിളിൽ തിരയുമ്പോൾ സ്വന്തം പേരിൽ ഒരു ഡൊമെയ്ൻ ഉണ്ടായിരിക്കണം.'), ('A', 'A', 'കസ്റ്റമേഴ്സ് നേരിട്ട് ബന്ധപ്പെടാൻ കൃത്യമായ കോൺടാക്റ്റ് വിവരങ്ങൾ വേണം.'), ('V', 'wide', 'ഇത് ബിസിനസിന്റെ വിശ്വാസ്യത വർദ്ധിപ്പിക്കും.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് ഇത് അയച്ചു\nകൊടുക്കൂ', topics.CTAS['web'][0], theme='new',
 cap_ml='പുതിയതായി ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്ക് ഈ വിവരം അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this with a friend who is starting a new business.',
 cap_mg='Puthiyatayi business thudanguna koottukarkku ee vivaram ayachu kodukku.')

