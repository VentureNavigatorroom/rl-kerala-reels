# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd029', 'home_baker', 'B', 'rooftop', 'ഹോം ബേക്കിംഗ് ടേൺഓവർ ഒന്നരക്കോടി വരെ?', [('A', 'wide', 'ശ്യാമേ, ടേൺഓവർ ഒന്നരക്കോടി താഴെയാണോ?'), ('V', 'V', 'ആര്യേ, എങ്കിൽ ഏത് രജിസ്ട്രേഷനാണ് വേണ്ടത്?'), ('A', 'A', 'അടിസ്ഥാന രജിസ്ട്രേഷൻ എടുത്താൽ മതി.'), ('V', 'wide', 'വിപുലീകരിക്കുമ്പോൾ ലൈസൻസിലേക്ക് മാറാം.')],
 'വലിയ ടേൺഓവർ ആകുമ്പോൾ\nലൈസൻസ് എടുത്താൽ മതി.', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഹോം ബേക്കിംഗ് നടത്തുമ്പോൾ ടേൺഓവർ നോക്കി രജിസ്ട്രേഷൻ തിരഞ്ഞെടുക്കാം. ഒന്നരക്കോടി വരെ അടിസ്ഥാന രജിസ്ട്രേഷൻ മതിയാകും. കൂടുതൽ വിവരങ്ങൾക്ക് FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Choose the right FSSAI registration based on your turnover. Basic registration works up to 1.5 crore. Comment FSSAI to know more.',
 cap_mg='Home baking cheyyumbo turnover nokki registration edukkam. 1.5 crore vare basic registration mathiyakum. Details arayan FSSAI enn comment cheyyu.')

duo('fsd030', 'cloud_kitchen', 'B', 'office', 'ഒന്നരക്കോടി കഴിഞ്ഞാൽ ഏത് ലൈസൻസ്?', [('A', 'wide', 'രാഹുലേ, ടേൺഓവർ ഒന്നരക്കോടി കവിഞ്ഞാലോ?'), ('V', 'V', 'നേഹ, അപ്പോൾ ഏത് ലൈസൻസ് എടുക്കണം?'), ('A', 'A', 'സ്റ്റേറ്റ് ലൈസൻസിലേക്ക് അപേക്ഷിക്കണം.'), ('V', 'wide', 'അമ്പത് കോടി വരെ ഇത് ബാധകമാണ്.')],
 'അമ്പത് കോടി വരെ\nസ്റ്റേറ്റ് ലൈസൻസ് മതിയേ.', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ബിസിനസ് വളരുമ്പോൾ ലൈസൻസ് മാറ്റേണ്ടി വരാം. ഒന്നരക്കോടിക്ക് മുകളിൽ ടേൺഓവർ ഉള്ളവർ സ്റ്റേറ്റ് ലൈസൻസിലേക്ക് മാറണം. കൂടുതൽ വിവരങ്ങൾക്ക് FSSAI എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Scale your FSSAI licence as business grows. State licence applies above 1.5 crore turnover. Comment FSSAI to know more.',
 cap_mg='Business valarumbo licence marendi varum. 1.5 crorekk mukalil turnover ulloor state licenceilekk maranam. Details arayan FSSAI enn comment cheyyu.')

toon('fsy16', 'home_baker', 'B', {'A': 'സുമ', 'B': 'അമ്മൂമ്മ', 'C': 'ജിഷ'}, 'വെള്ളം പരിശോധന റിപ്പോർട്ട്\nഒരു വർഷം പഴയത്', [('A', 'അമ്മൂമ്മേ, കേക്കിൽ വെള്ളം ചേരുന്നുണ്ട്. അത് പരിശോധിക്കേണ്ടതുണ്ടോ?'), ('B', 'വേണം. കുടിവെള്ള മാനദണ്ഡം IS 10500 പ്രകാരം ഓരോ സാമ്പത്തിക വർഷവും ഒരിക്കൽ.'), ('A', 'ഞങ്ങൾ നഗരസഭാ വെള്ളമല്ലേ ഉപയോഗിക്കുന്നത്? ബിൽ ഉണ്ട്.'), ('B', 'ബിൽ സൂക്ഷിച്ചാൽ പ്രത്യേക പരിശോധന വേണ്ട. സ്വകാര്യ ടാങ്കറാണെങ്കിൽ റിപ്പോർട്ട് ഒരു വർഷത്തിൽ പഴയതാകരുത്.')],
 {'title': 'വെള്ളം: വർഷത്തിൽ ഒരിക്കൽ', 'rows': [('എന്ത്', 'ചേരുവയായി ഉപയോഗിക്കുന്ന വെള്ളം'), ('മാനദണ്ഡം', 'കുടിവെള്ള ഗുണനിലവാരം IS 10500'), ('ആവർത്തനം', 'ഓരോ സാമ്പത്തിക വർഷവും ഒരിക്കൽ')], 'total': ('ഓർക്കണം', 'നഗരസഭാ ബിൽ സൂക്ഷിച്ചാൽ പരിശോധന വേണ്ട')},
 ['ചേരുവയായി വെള്ളം ഉപയോഗിക്കുന്നുണ്ടെങ്കിൽ വർഷത്തിൽ ഒരിക്കൽ പരിശോധിക്കണം.', 'നഗരസഭാ വെള്ളത്തിന്റെ ബിൽ സൂക്ഷിച്ചാൽ പ്രത്യേക പരിശോധന വേണ്ട.'],
 'വെള്ളവും ഒരു ചേരുവയാണ്.\nവർഷത്തിൽ ഒരിക്കൽ പരിശോധിക്കുക.', topics.CTAS['fssai'][0], mentor='B', series='സുമയുടെ ഹോം ബേക്കറി', ep=16, next='ലേബലിൽ പച്ചയോ തവിട്ടോ? ഡേറ്റ് എങ്ങനെ എഴുതും?', scene='shop', theme='faq',
 cap_ml='സുമയുടെ ഹോം ബേക്കറി, എപ്പിസോഡ് 16: കേക്കിൽ ചേരുന്ന വെള്ളം വർഷത്തിൽ ഒരിക്കൽ പരിശോധിക്കണം, IS 10500 മാനദണ്ഡം പ്രകാരം. നഗരസഭാ വെള്ളമാണെങ്കിൽ ബിൽ സൂക്ഷിച്ചാൽ മതി. നിങ്ങളുടെ ബേക്കറിയിൽ വെള്ളം എവിടെ നിന്നാണ്?',
 cap_en="Suma's Home Bakery, episode 16: water used as an ingredient must be tested once every financial year against the IS 10500 drinking water standard. With municipal supply, keeping the bills is enough. Where does the water in your kitchen come from?",
 cap_mg='Sumayude Home Bakery, episode 16: cake-il chേരുന്ന vellam varshathil orikkal test cheyyanam, IS 10500 standard prakaram. Municipality vellam aanenkil bill sookshichal mathi. Ningalude kitchen-il vellam evide ninnanu?')

