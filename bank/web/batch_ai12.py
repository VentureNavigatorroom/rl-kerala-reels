# web: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wbt187', 'mvp_founder', 'B', 'rooftop', '3 കാര്യം: ആദ്യ ആപ്പ് ഉണ്ടാക്കും മുമ്പ്', [('A', 'wide', 'ശ്യാമേ, ആപ്പിന് വലിയ ഫീച്ചറുകൾ വേണമെന്ന് എല്ലാവരും പറയും.'), ('V', 'V', 'ആര്യേ, ആദ്യം എല്ലാ ഫീച്ചറും വേണമെന്നത് വലിയൊരു അബദ്ധമാണ്.'), ('A', 'A', 'ഏറ്റവും അത്യാവശ്യമുള്ള ഒരു പ്രധാന പ്രശ്നം മാത്രം പരിഹരിക്കുക.'), ('V', 'wide', 'ചെറിയ രീതിയിൽ തുടങ്ങി പതുക്കെ ഫീച്ചറുകൾ കൂട്ടുക.')],
 'ആദ്യം ചെറിയ പതിപ്പ്\nപിന്നെ വലിയ മാറ്റം', topics.CTAS['web'][1], theme='tip',
 cap_ml='ആദ്യമായി ആപ്പ് അല്ലെങ്കിൽ വെബ്സൈറ്റ് ഉണ്ടാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഏറ്റവും ചെറിയ പതിപ്പിൽ തുടങ്ങേണ്ടത് എങ്ങനെയെന്ന് അറിയാം.',
 cap_en='Three things to keep in mind before building your first app or website. Start with the smallest version that solves the core problem.',
 cap_mg='First app build cheyyumbol sradhikkenda three karyangal. Small version-il thudanguka. Webplan enn comment cheyyu.')
