# dr: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd168', 'investor_asked', 'B', 'home', 'ഡാറ്റ റൂമിൽ ഈ 3\nകാര്യങ്ങൾ മറക്കരുത്', [('A', 'wide', 'അരുണേ, ഡാറ്റ റൂമിൽ ട്രേഡ്മാർക്കും ബൗദ്ധിക സ്വത്ത് രേഖകളും വേണം.'), ('V', 'V', 'സ്നേഹേ, ബ്രാൻഡ് സുരക്ഷിതമാക്കുന്ന രേഖകൾ ഇതിൽ വെയ്ക്കണോ?'), ('A', 'A', 'അതെ, ആപ്പ് വിവരങ്ങളും ജീവനക്കാരുടെ കരാറുകളും ചേർക്കണം.'), ('V', 'wide', 'തുടക്കത്തിലേ നിയമപരമായ രേഖകൾ തയാറാക്കിയാൽ ആശങ്ക വേണ്ട.')],
 'ഡാറ്റ റൂമിൽ IP\nരേഖകളും വേണം', topics.CTAS['dr'][1], theme='new',
 cap_ml='ഡാറ്റ റൂമിൽ കമ്പനിയുടെ ട്രേഡ്മാർക്ക്, ബൗദ്ധിക സ്വത്ത് (IP) രേഖകൾ, പ്രധാന ജീവനക്കാരുടെ കരാറുകൾ എന്നിവ ഉൾപ്പെടുത്തണം. ഇത് ബിസിനസ്സിന്റെ മൂല്യം വർദ്ധിപ്പിക്കും. ബിസിനസ് സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ വീഡിയോ ചെയ്യാം.',
 cap_en='Including trademarks, IP details, and key employee agreements in your data room adds strong credibility during diligence. Clear documentation builds investor confidence. Comment your business doubts below for our next video!',
 cap_mg='Data room-il trademark, IP papers, team agreements ellam mandatory aanu. Ningalude doubt enthanennu comment cheyyoo, nalla chodyangalkku njangal reel cheyyam.')
