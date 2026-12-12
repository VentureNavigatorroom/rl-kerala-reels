# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd030', 'returnee', 'B', 'rooftop', 'കയ്യിലെ പണം തീർന്നു പോകുന്നുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് തുടങ്ങുമ്പോൾ പണം പെട്ടെന്ന് തീരും.'), ('V', 'V', 'ആര്യേ, എത്ര ദിവസത്തെ ക്യാഷ് ബഫർ കയ്യിലുണ്ട്?'), ('A', 'A', 'പല ചെറിയ സ്ഥാപനങ്ങളും കുറഞ്ഞ ദിവസത്തെ പണം മാത്രമാണ് കരുതുന്നത്.'), ('V', 'wide', 'കയ്യിൽ എപ്പോഴും കരുതൽ ധനം വേണം.')],
 'ക്യാഷ് ബഫർ സൂക്ഷിക്കൂ\nസുരക്ഷിതമായി മുന്നോട്ട് പോകൂ', topics.CTAS['hacks'][1], theme='new',
 cap_ml='സ്ഥാപനങ്ങളിൽ കരുതൽ ധനം കുറവാണെന്ന് പല പഠനങ്ങളും വ്യക്തമാക്കുന്നു. ചെറിയ സംരംഭങ്ങൾ ഇത് ഗൗരവമായി കാണുക. നിങ്ങളുടെ സ്ഥാപനത്തിൽ ക്യാഷ് ഫ്ലോ എങ്ങനെയാണ്?',
 cap_en='Many small businesses operate with very limited cash reserves, leading to severe risks. Keeping a safety buffer is crucial. How do you manage your cash flow?',
 cap_mg='കയ്യിൽ പണമില്ലാതെ ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാൻ ബുദ്ധിമുട്ടാണ്. ഒരു കരുതൽ ധനം എപ്പോഴും വേണം. ഇതുപോലെ പ്ലാൻ ചെയ്യാറുള്ളത് എങ്ങനെയാണ്?')

duo('hkd032', 'student_founder', 'B', 'library', 'വ്യക്തിഗത അക്കൗണ്ടിലാണോ ബിസിനസ് പണം?', [('A', 'wide', 'അനൂപേ, ബിസിനസ് അക്കൗണ്ടും സ്വന്തം അക്കൗണ്ടും ഒന്നാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, രണ്ടും ഒന്നായാൽ കണക്കുകൾ തെറ്റില്ലേ?'), ('A', 'A', 'ബിസിനസിനായി പ്രത്യേകം ബാങ്ക് അക്കൗണ്ട് തുടങ്ങുന്നത് നല്ലതാണ്.'), ('V', 'wide', 'കണക്കുകൾ സൂക്ഷിക്കാൻ ഇത് സഹായിക്കും.')],
 'പ്രത്യേകം അക്കൗണ്ട് തുടങ്ങൂ\nകണക്കുകൾ ക്ലിയറാക്കൂ', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='വ്യക്തിഗത അക്കൗണ്ടും ബിസിനസ് അക്കൗണ്ടും വെവ്വേറെ സൂക്ഷിക്കുന്നത് ടാക്സ് സമയത്ത് ഏറെ ഉപകരിക്കും. പുതിയ സംരംഭകർ ഈ രീതി പിന്തുടരുക. നിങ്ങളുടെ അക്കൗണ്ടുകൾ എങ്ങനെയാണ് കൈകാര്യം ചെയ്യുന്നത്?',
 cap_en='Keeping a separate business bank account keeps your financial records clean for taxes and compliance. Every new founder should follow this. Do you use a separate account?',
 cap_mg='ബിസിനസ് പണം സ്വന്തം അക്കൗണ്ടിൽ ഇടുന്നത് ഒഴിവാക്കണം. പ്രത്യേകം അക്കൗണ്ട് ഉള്ളതാണ് നല്ലത്. നിങ്ങളുടെ ബിസിനസിനായി അക്കൗണ്ട് എടുത്തു കഴിഞ്ഞോ?')
