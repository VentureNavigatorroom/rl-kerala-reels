# kit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd058', 'retail_shop', 'A', 'rooftop', 'കട തുടങ്ങുമ്പോൾ എന്തൊക്കെ പേപ്പറുകൾ\nവേണം?', [('A', 'wide', 'ശ്യാമേ, കട തുടങ്ങുമ്പോൾ ആദ്യം എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'ആര്യേ, ബിസിനസ് ഘടനയും കറന്റ് അക്കൗണ്ടും ശരിയാക്കണം.'), ('A', 'A', 'പിന്നെ കേരള ഷോപ്പ്സ് രജിസ്ട്രേഷനും GST ലൈസൻസും വേണം.'), ('V', 'wide', 'കടയുടെ വലുപ്പവും ജീവനക്കാരുടെ എണ്ണവും പ്രധാനമാണ്.')],
 'ശരിയായ വഴിയിൽ\nകട തുടങ്ങാം', topics.CTAS['kit'][1], theme='faq',
 cap_ml='ഒരു പുതിയ കട തുടങ്ങുമ്പോൾ കറന്റ് അക്കൗണ്ട്, ഷോപ്പ്സ് രജിസ്ട്രേഷൻ, GST എന്നിവ കൃത്യമായി എടുക്കണം. കട തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Setting up a retail shop requires a clear structure, current account, and Shops & Establishments registration. Send this to a friend who is starting a shop.',
 cap_mg='Oru puthiya kada thudangumbol current account, Shops registration, GST ennivakrithyamayi edukanam. Kada thudangan aagrahikunna ningalude suhruthinithu ayachu kodukku.')

