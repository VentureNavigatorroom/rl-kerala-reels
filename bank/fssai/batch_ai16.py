# fssai: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd103', 'cloud_kitchen', 'B', 'metro', 'രണ്ട് കിച്ചൺ\nഒരു ലൈസൻസ് മതിയോ?', [('A', 'wide', 'കിരണേ, എന്റെ ക്ലൗഡ് കിച്ചണിന് ഒരു ലൈസൻസ് ഉണ്ട്, പുതിയ ബ്രാഞ്ചിന് അത് മതിയോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, ഓരോ ലൊക്കേഷനും പ്രത്യേകം ലൈസൻസ് അല്ലെങ്കിൽ രജിസ്ട്രേഷൻ വേണം.'), ('A', 'A', 'അപ്പോൾ രണ്ട് സ്ഥലത്തും ഒരേ നമ്പർ ഉപയോഗിക്കാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പറ്റില്ല, ഓരോ അഡ്രസ്സിലും പ്രത്യേകം നമ്പർ ഡിസ്പ്ലേ ചെയ്തിരിക്കണം.')],
 'ഓരോ യൂണിറ്റിനും\nപ്രത്യേകം FSSAI', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ക്ലൗഡ് കിച്ചൺ തുടങ്ങുന്നവർ ശ്രദ്ധിക്കാൻ. ഓരോ ബ്രാഞ്ചിനും പ്രത്യേകം FSSAI നമ്പർ നിർബന്ധമാണ്. നിങ്ങളുടെ രണ്ടാമത്തെ യൂണിറ്റിന് ലൈസൻസ് ഉണ്ടോ?',
 cap_en='Cloud kitchen owners take note. A separate FSSAI number is mandatory for every branch. Does your second unit have a license?',
 cap_mg='Cloud kitchen thudangunnavar sradhikkan. Oro branchnum prathyekam FSSAI number nirbandhamanu. Ningalude randamathe unitinu licence undo?')

duo('fsd105', 'cafe_owner', 'A', 'rooftop', 'ഹോട്ടലിലെ വെള്ളം\nടെസ്റ്റ് ചെയ്യണോ?', [('A', 'wide', 'ശ്യാമേ, കഫേയിലെ വെള്ളം എല്ലാ വർഷവും ലാബിൽ ടെസ്റ്റ് ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'V', 'ആര്യേ, സ്വകാര്യ സ്രോതസ്സിൽ നിന്നുള്ള വെള്ളമാണെങ്കിൽ ഒരു വർഷത്തിനുള്ളിലെ റിപ്പോർട്ട് വേണം.'), ('A', 'A', 'മുനിസിപ്പൽ കണക്ഷൻ ആണെങ്കിലും ഈ റിപ്പോർട്ട് വേണോ?'), ('V', 'wide', 'വേണ്ട, മുനിസിപ്പൽ വാട്ടർ ബില്ലുകൾ കൃത്യമായി സൂക്ഷിച്ചാൽ മതിയാകും.')],
 'വെള്ളത്തിന്റെ ഗുണനിലവാരം\nരേഖകൾ കൃത്യമാക്കൂ', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ഭക്ഷണം പാകം ചെയ്യാൻ ഉപയോഗിക്കുന്ന വെള്ളത്തിന് കൃത്യമായ പരിശോധന ആവശ്യമാണ്. സ്വകാര്യ സപ്ലൈ ആണെങ്കിൽ റിപ്പോർട്ട് കയ്യിലുണ്ടോ?',
 cap_en='Water used for cooking needs proper testing. Do you have the report if it is a private supply?',
 cap_mg='Bakshanam paakam cheyyaan upayogikkunna vellathinu krithyamaaya parishodhana avashyamanu. Private supply aanengil report kayyilundo?')


