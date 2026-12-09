# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd072', 'packaged_food', 'B', 'library', 'പാക്കറ്റ് ഫുഡിൽ FSSAI നമ്പർ ഇല്ലേ?', [('A', 'wide', 'അനൂപേ, പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ നമ്പർ വെക്കണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പതിനാലക്ക നമ്പർ ലേബലിൽ നിർബന്ധമാണ്.'), ('A', 'A', 'നമ്പർ ഇല്ലെങ്കിൽ വലിയ പിഴ വരാം.'), ('V', 'wide', 'ഡെലിവറി ആപ്പുകളും ഈ നമ്പർ ചോദിക്കും.')],
 'പതിനാലക്ക നമ്പർ\nപാക്കറ്റിൽ വേണം.', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='പാക്കറ്റ് ഫുഡ് വിൽക്കുമ്പോൾ 14 അക്ക FSSAI നമ്പർ ലേബലിൽ കൃത്യമായി നൽകിയിരിക്കണം. നമ്പർ ഇല്ലാതെ വിറ്റാൽ കനത്ത പിഴയും നിയമപ്രശ്നങ്ങളും വരാം. നിങ്ങളുടെ പാക്കറ്റുകളിൽ നമ്പർ ഉണ്ടോ? FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Pre-packaged food must display the 14-digit FSSAI number on the label. Selling without it attracts heavy penalties. Comment FSSAI.',
 cap_mg='Packaged food vilkkumbol 14-digit FSSAI number label-il venam. Comment FSSAI.')

duo('fsd074', 'cloud_kitchen', 'A', 'classroom', 'ലൈസൻസ് മാറ്റിയപ്പോൾ നമ്പർ മാറുമോ?', [('A', 'wide', 'ആദർശേ, വലിയ കിച്ചണിൽ നിന്ന് ചെറിയ വിഭാഗത്തിലേക്ക് മാറിയി.'), ('V', 'V', 'നിമ്മീ, ഇനി രജിസ്ട്രേഷൻ എടുത്താൽ മതിയോ?'), ('A', 'A', 'ഫോസ്കോസ് വഴി സെൽഫ് ഡിക്ലറേഷൻ ചെയ്യാം.'), ('V', 'wide', 'പഴയ ലൈസൻസ് നമ്പർ തന്നെ തുടരും.')],
 'നമ്പർ മാറില്ല\nപോർട്ടലിൽ മാറ്റാം.', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ബിസിനസ് മാറുമ്പോൾ താഴ്ന്ന വിഭാഗത്തിലേക്ക് വരികയാണെങ്കിൽ ലൈസൻസ് സറഡർ ചെയ്ത് രജിസ്ട്രേഷൻ എടുക്കാം. നമ്പർ മാറില്ല. നിങ്ങളുടെ ലൈസൻസ് വിവരങ്ങൾ മാറ്റിയോ? FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='If your category changes, you can migrate on FoSCoS using self-declaration while keeping the same number. Comment FSSAI.',
 cap_mg='Category marumbol FoSCoS vazhi self-declaration cheythu same number nilanirtham. Comment FSSAI.')

duo('fst075', 'home_baker', 'A', 'beach', '3 കാര്യം: FSSAI ലൈസൻസിൽ അറിയേണ്ടത്.', [('A', 'wide', 'നിഖിലേ, ടേൺഓവർ അനുസരിച്ചാണ് ലൈസൻസ് തിരഞ്ഞെടുക്കേണ്ടത്.'), ('V', 'V', 'ദിവ്യേ, സ്ഥാപനത്തിന്റെ ലേബലിൽ നമ്പർ കൃത്യമായി വെക്കണം.'), ('A', 'A', 'ഓരോ യൂണിറ്റിനും പ്രത്യേകം രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'നിയമങ്ങൾ അറിഞ്ഞ് ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകൂ.')],
 'ശരിയായ ലൈസൻസ്\nബിസിനസിന് സുരക്ഷിതം.', topics.CTAS['fssai'][1], theme='tip',
 cap_ml='വീട്ടിൽ ഭക്ഷണസാധനങ്ങൾ ഉണ്ടാക്കി വിൽക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ. FSSAI ലൈസൻസും രജിസ്ട്രേഷനും സംബന്ധിച്ച് അറിയേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ റീൽ ആർക്കെങ്കിലും ഉപകാരപ്പെടുമോ? ഈ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who is starting a home food business, so they know about basic FSSAI rules. Send it to that friend now.',
 cap_mg='Home food business thudangunna koottukaranu ithu ayachukodukku. Send this to that friend.')

toon('fsy19', 'home_baker', 'B', {'A': 'സുമ', 'B': 'അമ്മൂമ്മ', 'C': 'ജിഷ'}, 'ചേരുവകളിൽ ഉപയോഗിക്കുന്ന വെള്ളം\nഎങ്ങനെ പരിശോധിക്കണം?', [('A', 'അമ്മൂമ്മേ, കേക്കിനുള്ള വെള്ളം പരിശോധിക്കേണ്ടത് എപ്പോഴൊക്കെയാ?'), ('B', 'അനഘേ, ചേരുവയായി ഉപയോഗിക്കുന്ന വെള്ളം വർഷത്തിൽ ഒരിക്കൽ പരിശോധിക്കണം.'), ('A', 'ഏത് സ്റ്റാൻഡേർഡ് അനുസരിച്ചാണ് പരിശോധിക്കേണ്ടത്?'), ('B', 'ബി ഐ എസ് ഐ എസ് 10500 പ്രകാരവും മുനിസിപ്പൽ ബില്ലുകൾ ഉണ്ടെങ്കിലും മതി.')],
 {'title': 'വെള്ളം പരിശോധന', 'rows': [('മാനദണ്ഡം', 'ബി ഐ എസ് ഐ എസ് 10500'), ('കാലാവധി', 'വർഷത്തിൽ ഒരിക്കൽ'), ('ഇളവ്', 'മുനിസിപ്പൽ സപ്ലൈ ബിൽ')], 'total': ('ശ്രദ്ധിക്കുക', 'ശുദ്ധജലം മാത്രം')},
 ['ചേരുവയായി ഉപയോഗിക്കുന്ന വെള്ളം വർഷത്തിൽ ഒരിക്കൽ പരിശോധിക്കണം.', 'മുനിസിപ്പൽ സപ്ലൈ ബില്ലുകൾ സൂക്ഷിച്ചാൽ സെപ്പറേറ്റ് ടെസ്റ്റ് വേണ്ട.'],
 'വെള്ളം കൃത്യമായി പരിശോധിക്കുക\nഗുണനിലവാരം ഉറപ്പാക്കുക', topics.CTAS['fssai'][1], mentor='B', series='സുമയുടെ ഹോം ബേക്കറി', ep=19, next='അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ എങ്ങനെ ലേബലിൽ കാണിക്കും?', scene='shop', theme='faq',
 cap_ml='സുമയുടെ ഹോം ബേക്കറി, എപ്പിസോഡ് 19: ഫുഡ് ബിസിനസിൽ വെള്ളം പരിശോധിക്കേണ്ടത് എങ്ങനെയെന്ന് അമ്മൂമ്മ പറയുന്നു. കൂടുതൽ അറിയാൻ വീഡിയോ കാണൂ.\n\nFOOD എന്ന് കമന്റ് ചെയ്യൂ!',
 cap_en="Suma's Home Bakery, episode 19: Ammumma explains how water used as an ingredient must be tested. Watch to know more.\n\nComment FOOD!",
 cap_mg="Suma's Home Bakery, episode 19: Ammumma paranja karyangal kanaan video kaanu.\n\nComment FOOD!")

