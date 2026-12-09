# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd052', 'pre_revenue', 'B', 'home', 'ലഭിച്ച വരുമാനം മാത്രം പോരാ പ്രൊജക്ഷന്', [('A', 'wide', 'അരുണേ, പ്രീ റവന്യൂ സ്റ്റേജിൽ എങ്ങനെ ചെയ്യും?'), ('V', 'V', 'സ്നേഹേ, കസ്റ്റമർ വളർച്ചയുടെ കണക്ക് നൽകാം.'), ('A', 'A', 'ആദ്യ വർഷം ഓരോ മാസത്തെയും കണക്ക് വേണം.'), ('V', 'wide', 'റിയലിസ്റ്റിക് ആയ പ്ലാൻ തയ്യാറാക്കുക.')],
 'പ്രീ റവന്യൂ സ്റ്റേജിലും\nപ്രൊജക്ഷൻ അത്യാവശ്യം', topics.CTAS['fp'][0], theme='crm',
 cap_ml='വരുമാനമില്ലാത്ത ഘട്ടത്തിലും കസ്റ്റമർ ഗ്രോത്ത് വെച്ച് പ്രൊജക്ഷൻ ഉണ്ടാക്കാം.',
 cap_en='Even at pre-revenue stage, build your projection based on expected growth.',
 cap_mg='Varumanamillatha ghatathilum customer growth veച്ച് projection undakkam.')

duo('fpd054', 'investor_pitch', 'B', 'beach', 'ഇൻവെസ്റ്റർ ചോദിച്ച ചോദ്യം ഇത്', [('A', 'wide', 'നിഖിലേ, മൂന്ന് വർഷത്തെ കണക്ക് കാണിച്ചു.'), ('V', 'V', 'ദിവ്യേ, എല്ലാ മാസത്തെ ചെലവുകൾ എവിടെ?'), ('A', 'A', 'ആദ്യ വർഷം മാസം തോറുമുള്ള കണക്കുകൾ വേണം.'), ('V', 'wide', 'അപ്പഴേ ഇൻവെസ്റ്റർക്ക് തൃപ്തിയാകൂ.')],
 'മാസം തോറുമുള്ള കണക്ക്\nഇൻവെസ്റ്ററെ ആകർഷിക്കും', topics.CTAS['fp'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർമാർ ആദ്യ വർഷത്തെ ഓരോ മാസത്തെയും കണക്കുകൾ സൂക്ഷ്മമായി നോക്കും.',
 cap_en='Send this to your friend who is preparing a pitch deck for investors.',
 cap_mg='Investors aadyavarshathe oro maasatheyum kanakkukal nookum. Send this to a friend starting a business.')

