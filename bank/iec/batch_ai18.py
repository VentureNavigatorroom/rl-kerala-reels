# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied294', 'first_import', 'A', 'rooftop', 'ഐഇസി ഓരോ വർഷവും അപ്ഡേറ്റ് ചെയ്യണം', [('A', 'wide', 'ശ്യാമേ, നമ്പർ എടുത്താൽ മാത്രം പോരാ.'), ('V', 'V', 'ആര്യേ, എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ അപ്ഡേറ്റ് വേണം.'), ('A', 'A', 'ഇല്ലെങ്കിൽ കോഡ് പ്രവർത്തനരഹിതമാകും.'), ('V', 'wide', 'ഓൺലൈൻ വഴി ഇത് എളുപ്പം ചെയ്യാം.')],
 'കൃത്യമായി\nഅപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['iec'][1], theme='new',
 cap_ml='ഐഇസി എടുത്തതിനു ശേഷം അത് വർഷാവർഷം അപ്ഡേറ്റ് ചെയ്യേണ്ടതുണ്ട്. ഇത് എങ്ങനെയാണെന്ന് അറിയാൻ എക്സ്പോർട്ട് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='IEC needs to be updated every year between April and June. Comment EXPORT to know how.',
 cap_mg='IEC every year update cheyyanam. Comment EXPORT to know more.')

duo('ied295', 'spice_trade', 'A', 'metro', 'ഒരു പാനിൽ എത്ര ഐഇസി എടുക്കാം?', [('A', 'wide', 'കിരണേ, ഒരു പാൻ കാർഡിന് ഒരു ഐഇസി മാത്രമേ കിട്ടൂ.'), ('V', 'V', 'അഞ്ജലീ, വ്യത്യസ്ത ബിസിനസുകൾ ആണെങ്കിലും ഇത് ബാധകമാണ്.'), ('A', 'A', 'ബിസിനസ് പാൻ ഉപയോഗിച്ചാണ് ഇത് എടുക്കുന്നത്.'), ('V', 'wide', 'ഇത് ആജീവനാന്തം ഒരേ നമ്പരായിരിക്കും.')],
 'ഒരു പാൻ\nഒരു ഐഇസി', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ഒരു ബിസിനസ് പാൻ കാർഡിന് എത്ര ഐഇസി നമ്പറുകൾ ലഭിക്കും? ഈ സംശയം മാറാൻ ഈ റീൽ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='How many IEC numbers can you get per PAN? Share this reel with friends to clear doubts.',
 cap_mg='Oru PAN cardinu ethra IEC kittum? Ithu friendssinu ayachu kodukkuka.')

duo('ied297', 'service_export', 'B', 'hospital', 'സേവന കയറ്റുമതിക്ക് ഐഇസി എപ്പോൾ വേണം?', [('A', 'wide', 'ജോസഫേ, സേവനങ്ങൾ വിദേശത്തേക്ക് നൽകുമ്പോൾ ശ്രദ്ധിക്കുക.'), ('V', 'V', 'ലക്ഷ്മീ, ആനുകൂല്യങ്ങൾ നേടാൻ ഐഇസി മുൻകൂട്ടി വേണം.'), ('A', 'A', 'ബില്ല് ചെയ്യുന്നതിന് മുൻപ് തന്നെ കോഡ് എടുക്കണം.'), ('V', 'wide', 'പിന്നീട് അപേക്ഷിച്ചാൽ ആനുകൂല്യം കിട്ടില്ല.')],
 'മുൻകൂട്ടി\nഎടുക്കുക', topics.CTAS['iec'][0], theme='new',
 cap_ml='വിദേശത്തേക്ക് സേവനങ്ങൾ കയറ്റുമതി ചെയ്യുമ്പോൾ എപ്പോഴാണ് ഐഇസി എടുക്കേണ്ടത്? ഇത് മറ്റുള്ളവരിലേക്ക് കൂടി എത്തിക്കൂ.',
 cap_en='When should you get an IEC for service exports? Share this with others.',
 cap_mg='Service export cheyyumbol eppozhaanu IEC vendaathu? Share with friends.')

desk('iek009', 'first_exporter', 'A', 'IEC കോഡ് ഇല്ലെങ്കിൽ\nബിസിനസ് പൂട്ടേണ്ടി വരുമോ?', [('W', 'wide', 'സത്യം പറ, IEC കോഡ് ഇല്ലാതെ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ സാധനങ്ങൾ അയക്കാൻ ഈ കോഡ് നിർബന്ധമാണ്.'), ('W', 'close', 'എന്റെ ബിസിനസ് പാൻ കാർഡ് ഇതിന് ഉപയോഗിക്കാമോ?'), ('K', 'panel:bank', 'പാനുമായി ബന്ധിപ്പിച്ചാണ് DGFT ഈ കോഡ് നൽകുന്നത്.'), ('K', 'panel:certificate', 'ആഷിക് തന്റെ ബിസിനസ് തുടങ്ങിയപ്പോൾ ആദ്യം ഇത് എടുത്തു.'), ('W', 'think:calendar', 'ഇത് ഒരിക്കൽ എടുത്താൽ പിന്നെ പുതുക്കേണ്ടി വരില്ലേ?'), ('K', 'panel:phone', 'എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ അപ്ഡേറ്റ് ചെയ്യണം.'), ('K', 'panel:warning', 'അല്ലെങ്കിൽ നിന്റെ കോഡ് അവർ ഡിആക്ടിവേറ്റ് ചെയ്യും.'), ('W', 'gag:papers', 'അയ്യോ, അപ്പോൾ കസ്റ്റംസിൽ സാധനങ്ങൾ കുടുങ്ങുമല്ലോ!'), ('K', 'react:laugh', 'ഓൺലൈനായി ഇത് എളുപ്പത്തിൽ ചെയ്തു തീർക്കാവുന്നതേയുള്ളൂ.'), ('W', 'close', 'ശരി, ഞാൻ ഇപ്പോൾ തന്നെ ഇത് പരിശോധിക്കാം.')],
 'IEC അപ്ഡേറ്റ് ചെയ്യുക\nബിസിനസ് വളർത്താം', topics.CTAS['iec'][1], example='ആഷിക്', theme='faq', opener='docs',
 cap_ml='വിദേശത്തേക്ക് സാധനങ്ങൾ അയക്കാൻ IEC നിർബന്ധമാണ്. ബിസിനസ് പാനുമായി ബന്ധിപ്പിച്ചാണ് ഇത് നൽകുന്നത്. എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ ഇത് നിർബന്ധമായും ഓൺലൈൻ വഴി അപ്ഡേറ്റ് ചെയ്യണം. ഇല്ലെങ്കിൽ കോഡ് റദ്ദാകും.',
 cap_en='Is IEC mandatory for exports? It is linked to your PAN and must be updated online every year between April and June. Failure to update will lead to deactivation. Have you updated yours yet?',
 cap_mg='വിദേശത്തേക്ക് കയറ്റുമതി ചെയ്യാൻ IEC എടുക്കുന്നത് എങ്ങനെയെന്ന് അറിയാമോ?')

