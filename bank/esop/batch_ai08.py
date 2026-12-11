# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd132', 'first_hires', 'A', 'office', 'ഓപ്ഷൻ വാങ്ങിയ ഉടൻ ഷെയർ ഉടമയാകുമോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാഫിന് ESOP കൊടുത്തെന്ന് കരുതി ഉടൻ ഷെയർ കിട്ടുമോ?'), ('V', 'V', 'നേഹ, ഇല്ലല്ലോ, പിന്നെ എപ്പോഴാ ഷെയർ കിട്ടുക?'), ('A', 'A', 'ഒരു വർഷത്തിന് ശേഷം വെസ്റ്റിംഗ് കഴിഞ്ഞ് എക്സർസൈസ് ചെയ്യണം.'), ('V', 'wide', 'ഓപ്ഷൻ കൈയിൽ ഉള്ളതും ഷെയർ കിട്ടുന്നതും രണ്ടാണത്.')],
 'വെസ്റ്റിംഗ് കഴിഞ്ഞിട്ടേ\nഎക്സർസൈസ് ചെയ്യാവൂ.', topics.CTAS['esop'][0], theme='faq',
 cap_ml='ഓപ്ഷനും ഷെയറും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് അറിയാമോ? വീഡിയോ മുഴുവൻ കണ്ടു നോക്കൂ.',
 cap_en='Do you know the difference between an option and a share? Watch the full video to understand.',
 cap_mg='Optionum shareum thammilulla vyathyasam entannu ariyamo? Video muzhuvan kandu nokku.')
