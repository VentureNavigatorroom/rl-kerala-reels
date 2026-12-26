# hacks: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkt081', 'student_founder', 'A', 'classroom', '3 കാര്യം:\nബിസിനസ് തുടങ്ങുന്നവർക്ക്', [('A', 'wide', 'ആദർശേ, കോളേജിൽ പഠിക്കുമ്പോൾ തന്നെ ബിസിനസ് തുടങ്ങാൻ പേടിയാണ്.'), ('V', 'V', 'നിമ്മീ, ആദ്യം കസ്റ്റമേഴ്സിനോട് സംസാരിക്കുക, പിന്നെ പണം കൃത്യമായി ട്രാക്ക് ചെയ്യുക.'), ('A', 'A', 'ഒരു മാസത്തെ ചെലവിനുള്ള പണമെങ്കിലും എപ്പോഴും കയ്യിൽ കരുതണം.'), ('V', 'wide', 'ഈ കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ തുടക്കത്തിലെ വലിയ പരാജയങ്ങൾ ഒഴിവാക്കാം.')],
 'പ്ലാനിംഗ് ഉണ്ടെങ്കിൽ\nപേടി വേണ്ട', topics.CTAS['hacks'][1], theme='tip',
 cap_ml='ഒരു ബിസിനസ് തുടങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ജെപി മോർഗൻ സ്റ്റഡി പ്രകാരം പണമില്ലാതെ വരുന്നത് വലിയൊരു പ്രശ്നമാണ്. എപ്പോഴും ഒരു ക്യാഷ് ബഫർ സൂക്ഷിക്കുക. ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്ക് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Three things to keep in mind when starting a business. According to JPMorgan Chase research, running out of cash is a major risk. Always keep a cash buffer. Share this with aspiring founders.',
 cap_mg='Oru business thudangumpol shradhikkenda moonnu pradhaana kaaryangal. JPMorgan Chase study prakaaram panamillathe varunnath valiyoru prashnam aanu. Eppozhum oru cash buffer sookshikkuka. Share this with aspiring founders.')

duo('hkd082', 'proprietor', 'B', 'gym', 'ബിസിനസ് അക്കൗണ്ടും പേഴ്സണൽ\nഅക്കൗണ്ടും ഒന്നാണോ?', [('A', 'wide', 'ജസ്റ്റിനേ, ബിസിനസ് പണം എന്റെ പേഴ്സണൽ അക്കൗണ്ടിലാണ് വരുന്നത്.'), ('V', 'V', 'റിയാ, അത് വലിയ കുഴപ്പമാണ്, ബിസിനസ്സിന് വേറെ അക്കൗണ്ട് തന്നെ വേണം.'), ('A', 'A', 'ടാക്സ് ഫയൽ ചെയ്യാനും ലോണിന് അപേക്ഷിക്കാനും ഇത് അത്യാവശ്യമാണ്.'), ('V', 'wide', 'ബിസിനസ് പണം കൃത്യമായി അറിയാൻ ഇത് സഹായിക്കും.')],
 'അക്കൗണ്ടുകൾ വേർതിരിക്കൂ\nബിസിനസ് വളർത്തൂ', topics.CTAS['hacks'][1], theme='faq',
 cap_ml='വ്യക്തിഗത അക്കൗണ്ടും ബിസിനസ് അക്കൗണ്ടും എപ്പോഴും വെവ്വേറെ ആയിരിക്കണം. ഇത് നിങ്ങളുടെ സാമ്പത്തിക രേഖകൾ കൃത്യമായി സൂക്ഷിക്കാൻ സഹായിക്കും. ബിസിനസ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Always keep separate bank accounts for your business and personal expenses. This ensures clean records for taxes and loans. Send this to a friend who is planning to start a business.',
 cap_mg='Vyakthigatha accountum business accountum eppozhum vevvere aayirikkanam. Ith ningalude saambathika rekhakal krithyamaayi sookshikkaan sahaayikkum. Send this to a friend who is planning to start a business.')

