# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd363', 'marketplace_idea', 'A', 'home', 'മാർക്കറ്റ്പ്ലേസ് ഐഡിയക്ക്\nതുടക്കത്തിൽ ആപ്പ്\nആവശ്യമില്ല.', [('A', 'wide', 'അരുണേ, ആപ്പ് ഉണ്ടാക്കാൻ വലിയ തുക ചിലവാക്കേണ്ടി വരും.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എങ്ങനെ ആദ്യത്തെ കസ്റ്റമേഴ്സിനെ കണ്ടെത്താം?'), ('A', 'A', 'വാട്സ്ആപ്പ് വഴി ഓർഡറുകൾ മാനേജ് ചെയ്താൽ മതി.'), ('V', 'wide', 'ആദ്യം ഓർഡറുകൾ വരാൻ നോക്കൂ.')],
 'ആപ്പ് അല്ല,\nഓർഡറുകൾ ആണ് പ്രധാനം.', topics.CTAS['idea'][0], theme='faq',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ഐഡിയ ഉണ്ടോ? ആപ്പ് ഉണ്ടാക്കും മുൻപ് ഇത് ചെയ്യൂ. ഈ വീഡിയോ എങ്ങനെയുണ്ട്?',
 cap_en='Have a marketplace idea? Do this before building an app. How is this video?',
 cap_mg='Marketplace idea undo? App undakkum munpu ithu cheyyoo. Ee video enganeyundu?')

duo('ivd364', 'build_first', 'B', 'metro', 'ആപ്പ് പണിയും മുൻപ്\nഈ ഒരു കാര്യം\nചെയ്യണം.', [('A', 'wide', 'കിരണേ, പലരും ആദ്യം ആപ്പും വെബ്സൈറ്റും ഉണ്ടാക്കും.'), ('V', 'V', 'അഞ്ജലീ, കസ്റ്റമർ ഇല്ലെങ്കിൽ പിന്നെ എന്ത് ചെയ്യും?'), ('A', 'A', 'കൈകൊണ്ട് ഓർഡറുകൾ കണക്ട് ചെയ്ത് നോക്കൂ.'), ('V', 'wide', 'ആദ്യം ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്യണം.')],
 'യഥാർത്ഥ ഓർഡറുകൾ\nകണ്ടെത്തൂ.', topics.CTAS['idea'][1], theme='new',
 cap_ml='ആപ്പ് നിർമ്മിക്കും മുൻപ് വിപണിയിൽ ഡിമാൻഡ് ഉണ്ടോ എന്ന് നോക്കൂ. നിങ്ങളുടെ ബിസിനസ് ഐഡിയ എന്താണ്?',
 cap_en='Check if there is market demand before building an app. What is your business idea?',
 cap_mg='App nirmikkum munpu vipaniyil demand undo ennu nokkam. Ningalude business idea enthanu?')

duo('ivd368', 'marketplace_idea', 'B', 'hospital', 'ആപ്പ് ഇല്ലെങ്കിൽ പിന്നെ\nഎങ്ങനെ ബിസിനസ്\nനടത്തും?', [('A', 'wide', 'ജോസഫേ, പലരും ആപ്പില്ലാതെ കച്ചവടം നടക്കില്ല എന്ന് കരുതുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, വാട്സ്ആപ്പും സോഷ്യൽ മീഡിയയും ഉപയോഗിച്ചാലോ?'), ('A', 'A', 'ആദ്യം കസ്റ്റമറെ കണ്ടെത്തുക എന്നതാണ് പ്രധാനം.'), ('V', 'wide', 'ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന ഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')],
 'ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന\nഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.', topics.CTAS['idea'][1], theme='new',
 cap_ml='ആപ്പ് ഇല്ലാതെയും ബിസിനസ് തുടങ്ങാം. ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന ഈ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='You can start a business without an app. Send this to a friend who wants to start a business.',
 cap_mg='App illatheyum business thudangam. Business thudangan agrahikkuna ee suhruthinu ayachu kodukku.')

desk('ivk003', 'build_first', 'A', 'ഐഡിയ വാലിഡേഷൻ എങ്ങനെ?', [('W', 'wide', 'ഐഡിയ കിട്ടിയ ഉടനെ ആപ്പ് ഉണ്ടാക്കണോ? ഫിലിപ്പ് ചോദിക്കുന്നു.'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഫിലിപ്പ് ആദ്യം ഒരു നിഷ് മാത്രം തിരഞ്ഞെടുക്കണം.'), ('W', 'close', 'എന്തുകൊണ്ടാണ് ആപ്പ് പെട്ടെന്ന് ഉണ്ടാക്കാൻ പാടില്ലാത്തത്?'), ('K', 'panel:shield', 'തുടക്കത്തിൽ സൗജന്യ ഉദ്യം രജിസ്ട്രേഷൻ മാത്രം മതി.'), ('K', 'panel:office', 'എന്നാൽ പ്രൊപ്റൈറ്റർഷിപ്പിൽ വ്യക്തിഗത ബാധ്യതകളും ബിസിനസും ഒന്നാണ്.'), ('W', 'think:search', 'നിക്ഷേപകർ വരുമ്പോൾ എന്ത് ചെയ്യണം?'), ('K', 'panel:scale', 'പിന്നീട് പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയാക്കി മാറ്റാം.'), ('K', 'panel:certificate', 'വാല്യുവേഷൻ ആവശ്യങ്ങൾക്ക് പ്രൊജക്ഷനുകളും മാർക്കറ്റും പ്രധാനമാണ്.'), ('W', 'gag:shake', 'ആദ്യം തന്നെ വലിയ മുതൽമുടക്ക് വേണ്ടിവരില്ല അല്ലേ!'), ('K', 'wide', 'യഥാർത്ഥ ഓർഡറുകൾ വെച്ച് ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാം.'), ('W', 'close', 'ശരിയാണ്, ഇത് വളരെ ഉപകാരപ്രദമാണ്.')],
 'ആപ്പ് പണിയും മുമ്പ്\nഐഡിയ വാലിഡേറ്റ് ചെയ്യൂ', topics.CTAS['idea'][1], example='ഫിലിപ്പ്', theme='faq', opener='docs',
 cap_ml='ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് ഐഡിയ എങ്ങനെ വാലിഡേറ്റ് ചെയ്യണം എന്ന് അറിയുക. ഉദ്യം രജിസ്ട്രേഷനും സ്റ്റേജ് വഴിയുള്ള വളർച്ചയും. IDEA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Validate your business idea before building an app. Learn about Udyam registration and staged growth. Comment IDEA.',
 cap_mg='ആപ്പ് പണിയും മുമ്പ് ഐഡിയ വാലിഡേറ്റ് ചെയ്യൂ.')

