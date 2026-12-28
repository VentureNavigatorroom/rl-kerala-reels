# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd218', 'cloud_kitchen', 'A', 'office', 'രണ്ട് കിച്ചൺ നടത്തുമ്പോൾ\nഒരു ലൈസൻസ് മതിയോ?', [('A', 'wide', 'രാഹുലേ, രണ്ട് യൂണിറ്റുകൾക്ക് ഒരേ ലൈസൻസ് മതിയെന്ന് കരുതുന്നു.'), ('V', 'V', 'നേഹ, ഓരോ യൂണിറ്റിനും പ്രത്യേകം ലൈസൻസ് വേണോ?'), ('A', 'A', 'ഓരോ പ്രിമിസസിനും പ്രത്യേകം രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'ഒരു യൂണിറ്റ്, ഒരു ലൈസൻസ് ആണ് നിയമം.')],
 'വ്യത്യസ്ത യൂണിറ്റുകൾ,\nപ്രത്യേകം ലൈസൻസ്.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='ഓരോ പ്രിമിസസിനും പ്രത്യേകം FSSAI ലൈസൻസ് വേണം.',
 cap_en='Each separate kitchen premises needs its own FSSAI licence.',
 cap_mg='Oro premises-um separate FSSAI licence venam.')

duo('fst219', 'packaged_food', 'B', 'library', '3 കാര്യം:\nപാക്കറ്റ് ഫുഡ് ലേബലിൽ വേണ്ടത്', [('A', 'wide', 'അനൂപേ, പാക്കറ്റ് ഫുഡിൽ എന്തൊക്കെ എഴുതണമെന്ന് പലർക്കും സംശയമുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ബ്രാൻഡ് ഒനറുടെ പേരും മേൽവിലാസവും വേണമോ?'), ('A', 'A', 'നിർമാതാവിന്റെ നമ്പറും അലർജി വിവരങ്ങളും നിർബന്ധമാണ്.'), ('V', 'wide', 'കൃത്യമായ ലേബലിങ് നിയമങ്ങൾ പാലിക്കുക.')],
 'ലേബൽ വിവരങ്ങൾ\nകൃത്യമായി നൽകുക.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='പാക്കറ്റ് ഫുഡ് ലേബലിൽ നിർബന്ധമായും ചേർക്കേണ്ട വിവരങ്ങൾ.',
 cap_en='Mandatory details to include on packaged food labels.',
 cap_mg='Packaged food label-il mandatory details endokke aanu.')

duo('fsd220', 'home_baker', 'B', 'home', 'വീട്ടിൽ കേക്ക് ഉണ്ടാക്കിയാൽ\nFSSAI രജിസ്ട്രേഷൻ വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ ചെറിയ തോതിൽ പലഹാരങ്ങൾ ഉണ്ടാക്കി വിൽക്കുന്നുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഇതിനും ലൈസൻസ് അല്ലെങ്കിൽ രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ?'), ('A', 'A', 'വരുമാന പരിധി നോക്കി രജിസ്ട്രേഷൻ എടുക്കണം.'), ('V', 'wide', 'ചെറിയ ബിസിനസിനും അടിസ്ഥാന രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.')],
 'ചെറിയ യൂണിറ്റുകൾക്കും\nരജിസ്ട്രേഷൻ വേണം.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='വീട്ടിൽ ഭക്ഷണസാധനങ്ങൾ ഉണ്ടാക്കി വിൽക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ടത്.',
 cap_en='What home-based food makers need to know about registration.',
 cap_mg='Home-based food makers ariyendiya FSSAI details.')

duo('fsd222', 'cloud_kitchen', 'B', 'hospital', 'ഓൺലൈൻ ഡെലിവറി ആപ്പിൽ\nFSSAI നമ്പർ നിർബന്ധമാണോ?', [('A', 'wide', 'ജോസഫേ, ഫുഡ് ഡെലിവറി ആപ്പുകളിൽ ഭക്ഷണ സാധനങ്ങൾ ലിസ്റ്റ് ചെയ്യണം.'), ('V', 'V', 'ലക്ഷ്മീ, ലൈസൻസ് നമ്പർ ഇല്ലാതെ ഇത് നൽകാൻ പറ്റുമോ?'), ('A', 'A', 'ഡെലിവറി ആപ്പുകൾ സാധുവായ നമ്പർ ചോദിക്കും.'), ('V', 'wide', 'നമ്പർ ഇല്ലെങ്കിൽ ലിസ്റ്റ് ചെയ്യാൻ കഴിയില്ല.')],
 'സാധുവായ നമ്പർ\nനിർബന്ധമായും വേണം.', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഓൺലൈൻ ഫുഡ് ഡെലിവറി ആപ്പുകളിൽ FSSAI നമ്പർ എന്തിന് വേണം?',
 cap_en='Why FSSAI registration is mandatory for online food delivery apps.',
 cap_mg='Online food delivery apps-il FSSAI number endukondu venam.')

