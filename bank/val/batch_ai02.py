# val: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd021', 'share_transfer', 'A', 'rooftop', 'പഴയ വാല്യുവേഷൻ \nറിപ്പോർട്ട് ഉപയോഗിച്ച് \nഷെയർ വിൽക്കാമോ?', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയുടെ ഷെയർ ട്രാൻസ്ഫർ ചെയ്യാൻ പഴയ റിപ്പോർട്ട് ഉപയോഗിക്കരുത്.'), ('V', 'V', 'ആര്യേ, ആറുമാസം മുമ്പ് എടുത്ത റിപ്പോർട്ട് കയ്യിലുണ്ട്, അത് പോരെ?'), ('A', 'A', 'ഇല്ല, വാല്യുവേഷൻ ഒരു നിശ്ചിത തീയതിയിലേക്കും ആവശ്യത്തിലേക്കും മാത്രമുള്ളതാണ്.'), ('V', 'wide', 'പുതിയ വാല്യുവേഷൻ റിപ്പോർട്ട് എടുത്തിട്ട് വേണം കൈമാറ്റം നടത്താൻ.')],
 'സമയവും കാരണവും \nപ്രധാനമാണ്', topics.CTAS['val'][0], theme='crm',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്യുമ്പോൾ പഴയ വാല്യുവേഷൻ റിപ്പോർട്ടുകൾ ഉപയോഗിക്കുന്നത് നിയമപരമായി നിലനിൽക്കില്ല. ഓരോ ട്രാൻസാക്ഷനും പുതിയ റിപ്പോർട്ട് ആവശ്യമായി വരാം. നിങ്ങളുടെ വാല്യുവേഷൻ റിപ്പോർട്ടിന്റെ കാലാവധി കഴിഞ്ഞോ?',
 cap_en='Using old valuation reports for new share transfers can lead to compliance issues. A valuation is specific to a date and purpose. Is your current valuation report still valid for your next move?',
 cap_mg='Share transfer cheyyan pazhaya valuation report upayogikkaruthu. Oro thavanayum puthiya report edukkanam. Ningalude valuation report-inte kaalavadhi kazhinjo?')

duo('qvd022', 'raising_round', 'A', 'home', 'വരുമാനം ഇല്ലാത്ത \nസ്റ്റാർട്ടപ്പിന് വാല്യുവേഷൻ \nസാധ്യമാണോ?', [('A', 'wide', 'അരുണേ, വരുമാനം തുടങ്ങാത്ത സ്റ്റാർട്ടപ്പിന്റെ വാല്യുവേഷൻ പ്രൊജക്ഷൻ വഴി ചെയ്യാം.'), ('V', 'V', 'സ്നേഹേ, കയ്യിൽ പണമില്ലാത്തപ്പോൾ എങ്ങനെയാണ് മൂല്യം തീരുമാനിക്കുക?'), ('A', 'A', 'മാർക്കറ്റ് പൊട്ടൻഷ്യലും ബിസിനസ് മോഡലും നോക്കിയാണ് ഇത് കണക്കാക്കുന്നത്.'), ('V', 'wide', 'ഇൻവെസ്റ്ററുമായി സംസാരിക്കാൻ ഒരു സിഎ റിപ്പോർട്ട് നിങ്ങളെ സഹായിക്കും.')],
 'ഐഡിയയുടെ മൂല്യം \nരേഖയിലാക്കാം', topics.CTAS['val'][1], theme='new',
 cap_ml='നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിൽ വരുമാനം വന്നു തുടങ്ങിയില്ലെങ്കിലും വാല്യുവേഷൻ നടത്താൻ സാധിക്കും. ബിസിനസ് മോഡലും ഭാവി സാധ്യതകളും നോക്കിയാണ് ഇത് ചെയ്യുന്നത്. നിങ്ങളുടെ ഐഡിയയുടെ മൂല്യം എത്രയാണെന്ന് അറിയാമോ?',
 cap_en="Even if your startup hasn't started generating revenue, a valuation is possible based on market potential and business model. This helps in early-stage investor pitches. Do you know your startup's potential value?",
 cap_mg='Revenue illatha startup-inum valuation cheyyam. Market potential-um business model-um aanu ithinu nokkuka. Ningalude idea-yude value ethrayaanennu ariyo?')
