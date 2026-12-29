# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd259', 'build_first', 'B', 'metro', 'ആദ്യം പ്രോഡക്റ്റ് ഉണ്ടാക്കി വെച്ചാൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'കിരണേ, ആളുകൾക്ക് ആവശ്യമില്ലാത്ത സാധനങ്ങൾ നിർമ്മിച്ച് പണം കളയാറുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, ആളുകൾ ഇത് വാങ്ങാൻ തയ്യാറാണോ എന്ന് ആദ്യം ചോദിച്ചു നോക്കൂ.'), ('A', 'A', 'സോഷ്യൽ മീഡിയയിലൂടെ ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്ത് നോക്കുക.'), ('V', 'wide', 'ആളുകൾ പണം തരുമ്പോൾ മാത്രം പ്രൊഡക്റ്റ് ഉണ്ടാക്കുക.')],
 'വിൽക്കാൻ നോക്കൂ\nഎന്നിട്ട് നിർമ്മിക്കൂ', topics.CTAS['idea'][0], theme='new',
 cap_ml='പ്രൊഡക്റ്റ് ഉണ്ടാക്കുന്നതിന് മുൻപ് വിപണിയിൽ ഡിമാൻഡ് ഉണ്ടോ എന്ന് നോക്കുക. നിങ്ങളുടെ സംശയം കമന്റ് ചെയ്യൂ.',
 cap_en='Check for demand in the market before making a product. Comment your doubt.',
 cap_mg='Product undakkunnathinu munpu vipaniyil demand undo ennu nokku. Ningalude samshayam comment cheyyoo.')

duo('ivt260', 'occasion_products', 'B', 'library', '3 കാര്യം: ഗിഫ്റ്റ് ബിസിനസ്\nതുടങ്ങുമ്പോൾ', [('A', 'wide', 'അനൂപേ, വിശേഷ ദിവസങ്ങളിലെ സാധനങ്ങൾ വിൽക്കാൻ തുടങ്ങുകയാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഓണത്തിനോ പെരുന്നാളിനോ മാത്രം വിറ്റാൽ പോരെ?'), ('A', 'A', 'സ്ഥിരമായി വാങ്ങുന്ന കസ്റ്റമേഴ്സ് ഉണ്ടോ എന്ന് ആദ്യം നോക്കണം.'), ('V', 'wide', 'സീസൺ കഴിഞ്ഞാലും ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാൻ നോക്കുക.')],
 'സീസണൽ ബിസിനസ്\nസ്ഥിരമായി വളർത്താം', topics.CTAS['idea'][1], theme='tip',
 cap_ml='ഗിഫ്റ്റ് ബിസിനസ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Things to keep in mind when starting a gift business. Share this info with others.',
 cap_mg='Gift business thudangumbol ശ്രദ്ധikkenda karyangal. Ee vivaram mattullavarilekku ethikkoo.')

duo('ivd263', 'side_project', 'A', 'gym', 'ഫ്രീ സാമ്പിൾ കൊടുത്താൽ ഡിമാൻഡ്\nഅറിയാൻ പറ്റുമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, പലരും സാമ്പിൾ ഫ്രീയായി വാങ്ങി പോകാറുണ്ടോ?'), ('V', 'V', 'റിയാ, ഫ്രീയായി കൊടുക്കുമ്പോൾ കിട്ടുന്ന റെസ്പോൺസ് യഥാർത്ഥ ഡിമാൻഡ് ആണോ?'), ('A', 'A', 'ആളുകൾ സ്വന്തം പൈസ കൊടുത്ത് വാങ്ങാൻ തയ്യാറാണോ എന്ന് നോക്കുക.'), ('V', 'wide', 'പണം തന്ന് വാങ്ങുന്ന കസ്റ്റമേഴ്സാണ് യഥാർത്ഥ വിജയം.')],
 'പണം തരുന്നവരാണ്\nയഥാർത്ഥ കസ്റ്റമർ', topics.CTAS['idea'][0], theme='new',
 cap_ml='ഫ്രീ സാമ്പിളും യഥാർത്ഥ ഓർഡറും തമ്മിലുള്ള വ്യത്യാസം. ഇത് നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Difference between free samples and real orders. Send this to your friend.',
 cap_mg='Free sampleum yatharthya orderum thammilulla vyathyasam. Ith nningalude kootukaaranu ayachu kodukkoo.')

