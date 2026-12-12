# gtm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd060', 'first_customers', 'A', 'office', 'സെയിൽസ് ടീമിനെ വെക്കുന്നതിന്\nമുമ്പ് ഇത് ചെയ്യൂ', [('A', 'wide', 'രാഹുലേ, പുതിയ പ്രൊഡക്റ്റിന് സെയിൽസ് ടീമിനെ വെക്കാൻ പോകുകയാണ്.'), ('V', 'V', 'നേഹ, ആദ്യം സ്ഥാപകൻ തന്നെ നേരിട്ട് വിറ്റ് നോക്കിയോ?'), ('A', 'A', 'ഇല്ല, തുടക്കത്തിലേ ആളെ വെച്ചാൽ എളുപ്പമല്ലേ?'), ('V', 'wide', 'തുടക്കത്തിൽ നേരിട്ട് വിറ്റാലേ ആളുകളുടെ സംശയങ്ങൾ മനസിലാകൂ.')],
 'ആദ്യം നേരിട്ട് വിൽക്കൂ\nഎന്നിട്ട് ആളുകളെ വെക്കൂ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='പുതിയൊരു ഉൽപ്പന്നം വിപണിയിൽ എത്തിക്കുമ്പോൾ സ്ഥാപകൻ തന്നെ ആദ്യ വിൽപ്പന നടത്തുന്നതാണ് നല്ലത്. ഉപഭോക്താക്കളുടെ സംശയങ്ങളും എതിർപ്പുകളും നേരിട്ട് മനസ്സിലാക്കാൻ ഇത് സഹായിക്കും. ഈ വിവരങ്ങൾ വെച്ചാണ് പിന്നീട് മികച്ചൊരു സെയിൽസ് സ്ക്രിപ്റ്റ് ഉണ്ടാക്കേണ്ടത്. നിങ്ങളുടെ ആദ്യ കസ്റ്റമറെ എങ്ങനെ കണ്ടെത്തി?',
 cap_en='As a founder, lead your first sales directly before hiring a sales team. This helps you understand real customer objections and build a solid sales script. How did you get your first customer?',
 cap_mg='Pudhiya product ethikkumbol founder thanne aadhya sales nadathunnadhaanu nalladhu. Customer objection manassilaakkan idhu sahaayikkum. Ningalude aadhya customere engane kandethi?')

duo('jmd061', 'local_shop_gtm', 'B', 'home', 'ലോക്കൽ കടയ്ക്ക് കടലാസ്\nപരസ്യം മാത്രം മതിയോ?', [('A', 'wide', 'അരുണേ, പുതിയ കടയുടെ നോട്ടീസ് സമീപത്തെ വീടുകളിൽ കൊടുത്തു.'), ('V', 'V', 'സ്നേഹേ, ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ എടുത്തു വെച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'നാട്ടുകാർ കടയിൽ നേരിട്ട് വരില്ലേ, എന്തിനാണ് ഗൂഗിൾ?'), ('V', 'wide', 'ഇന്നത്തെ കാലത്ത് ആളുകൾ ഗൂഗിളിൽ തിരഞ്ഞാണ് എത്തുന്നത്.')],
 'ഗൂഗിൾ പ്രൊഫൈൽ തുടങ്ങൂ\nലോക്കൽ കസ്റ്റമറെ പിടിക്കൂ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ഒരു പുതിയ പ്രാദേശിക ബിസിനസ്സ് തുടങ്ങുമ്പോൾ ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ കൃത്യമായി ക്രമീകരിക്കേണ്ടത് അത്യാവശ്യമാണ്. ഗൂഗിളിൽ തിരയുന്നവർക്ക് നിങ്ങളുടെ വിലാസവും ഫോൺ നമ്പറും എളുപ്പത്തിൽ ലഭിക്കാൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ കട ഗൂഗിളിൽ മാപ്പ് ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Setting up a Google Business Profile is key for any new local shop to attract nearby customers searching online. Is your local shop listed on Google Maps?',
 cap_mg='Pudhiya kadakku Google Business Profile ethrayum pettennu thudangoo. Local customersine kandethan idhu sahaayikkum. Ningalude kada Googleil undo?')

duo('jmd063', 'b2b_service_gtm', 'B', 'metro', 'ബിസിനസ് പ്ലാനിൽ GTM\nവേണമെന്ന് ബാങ്ക് പറഞ്ഞോ?', [('A', 'wide', 'കിരണേ, പ്രോജക്ട് റിപ്പോർട്ടിൽ സാമ്പത്തിക വിവരങ്ങൾ മാത്രം നൽകി.'), ('V', 'V', 'അഞ്ജലീ, കസ്റ്റമറെ കണ്ടെത്തുന്ന പ്ലാൻ റിപ്പോർട്ടിൽ ഉൾപ്പെടുത്തിയോ?'), ('A', 'A', 'അത് ബാങ്കുകാർക്ക് നിർബന്ധമുള്ള കാര്യമാണോ?'), ('V', 'wide', 'കസ്റ്റമറെ എങ്ങനെ പിടിക്കുമെന്ന് അറിയാൻ അവർക്ക് ആഗ്രഹമുണ്ട്.')],
 'മാർക്കറ്റിംഗ് പ്ലാൻ കൂടെ വെക്കൂ\nറിപ്പോർട്ട് ഉറപ്പാക്കൂ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='പ്രോജക്ട് റിപ്പോർട്ടുകളിലും പിച്ച് ഡെക്കുകളിലും ബാങ്കുകളും ഇൻവെസ്റ്റർമാരും GTM പ്ലാൻ പ്രതീക്ഷിക്കുന്നുണ്ട്. നിങ്ങളുടെ കസ്റ്റമർ ആരാണെന്നും അവരെ എങ്ങനെ കണ്ടെത്തുമെന്നും വ്യക്തമാക്കുന്നത് സഹായകരമാകും. നിങ്ങളുടെ ബിസിനസ് പ്ലാൻ തയ്യാറാണോ?',
 cap_en='Banks and investors look for a clear GTM plan in project reports and pitch decks to understand customer acquisition. Have you prepared your project report?',
 cap_mg='Project reportil GTM section koodi ulppeduthukayaanu nalladhu. Customer acquisition plan clear aakkanam. Ningalude project report thayaaraano?')

duo('jmd064', 'first_customers', 'B', 'beach', 'കട തുടങ്ങുന്ന സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'നിഖിലേ, എന്റെ ബിസിനസ്സ് എല്ലാവർക്കും ഉപകാരപ്പെടുന്ന ഒന്നാണ്.'), ('V', 'V', 'ദിവ്യേ, കൃത്യമായി ആർക്ക് വേണ്ടിയുള്ളതാണെന്ന് ഉറപ്പിച്ചോ?'), ('A', 'A', 'എല്ലാവരെയും ലക്ഷ്യം വെച്ചാൽ കച്ചവടം കൂടില്ലേ?'), ('V', 'wide', 'ഒരു പ്രത്യേക കൂട്ട ആളുകളെ ലക്ഷ്യമിട്ടാൽ വിജയം വേഗത്തിലാകും.')],
 'ഈ വീഡിയോ പുതിയ ബിസിനസ്\nതുടങ്ങുന്ന കൂട്ടുകാരന് അയക്കൂ', topics.CTAS['gtm'][0], theme='new',
 cap_ml='എല്ലാവർക്കും വേണ്ടിയുള്ളതാണ് എന്ന് പറയുന്നതിന് പകരം ഒരു പ്രത്യേക വിഭാഗം ആളുകളെ ലക്ഷ്യമിട്ട് ബിസിനസ്സ് തുടങ്ങുക. ഒരു നാട്ടിലെ അല്ലെങ്കിൽ ഒരു മേഖലയിലെ ആൾക്കാരെ കണ്ടെത്തി അവരുടെ പ്രശ്നം പരിഹരിക്കുക. ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Instead of trying to target everyone, focus on one specific niche and sole problem when starting out. Send this to a friend starting a business.',
 cap_mg='Ellavareyum target cheyyaadhe oru specific niche select cheyyoo. Ningalude business thudangan agrahikkunna koottukaaranu idhu ayachu kodukkoo.')

duo('jmt065', 'd2c_launch', 'A', 'classroom', '3 കാര്യം: പുതിയ\nലോഞ്ചിന് ശ്രദ്ധിക്കേണ്ടവ', [('A', 'wide', 'ആദർശേ, ലോഞ്ചിന് മുമ്പ് എന്തൊക്കെ കാര്യങ്ങളാണ് ഉറപ്പാക്കേണ്ടത്?'), ('V', 'V', 'നിമ്മീ, ആദ്യം ഒരു പ്രത്യേക വിഭാഗം ആളുകളെ നിശ്ചയിക്കുക.'), ('A', 'A', 'അടുത്തത് അവർ ഉള്ള ഒരു പ്രധാന ചാനൽ മാത്രം തിരഞ്ഞെടുക്കുക.'), ('V', 'wide', 'എന്നിട്ട് ഒരു ചെറിയ പ്രദേശത്ത് മാത്രം വിറ്റ് തുടങ്ങുക.')],
 'ചെറുതായി തുടങ്ങൂ\nവലുതായി വളരൂ', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='വലിയ തുക പരസ്യങ്ങൾക്ക് ചെലവാക്കുന്നതിന് മുമ്പ് ചെറിയ രീതിയിൽ വിപണിയിൽ ഇറങ്ങി പരീക്ഷിക്കുക. ഒരു നിശ്ചിത കസ്റ്റമർ ഗ്രൂപ്പിൽ നിന്ന് തുടങ്ങി വിജയം ഉറപ്പാക്കിയ ശേഷം അടുത്ത തലത്തിലേക്ക് വളരുക. നിങ്ങളുടെ ലോഞ്ച് പ്ലാൻ എന്താണ്?',
 cap_en='Launch small in one targeted area before spending heavily on nationwide ads. Test your strategy and iterate based on real feedback. What is your launch plan?',
 cap_mg='Kurachu aalkkaarayil aadhyam test cheydhu thudangoo. Valiya ad expenses thudakkathil thavirkoo. Ningalude launch plan ready aano?')
