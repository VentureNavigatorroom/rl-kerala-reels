# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd148', 'selling_business', 'A', 'gym', 'ബിസിനസ് വിൽക്കാൻ ആലോചന,\nആദ്യം ചോദിച്ചത് എന്ത്?', [('A', 'wide', 'ജസ്റ്റിനേ, ബിസിനസ് വിൽക്കാൻ വെച്ചപ്പോൾ\nവാങ്ങുന്നയാൾ ആദ്യം ചോദിച്ചത്?'), ('V', 'V', 'റിയാ, വിലയോ ലാഭമോ അല്ല,\nഡാറ്റ റൂം ലിങ്ക് ആണ്.'), ('A', 'A', 'കമ്പനിയുടെ ആസ്തിയും കരാറുകളും\nഅവർ പരിശോധിക്കണം.'), ('V', 'wide', 'വ്യക്തമായ രേഖകൾ ഇല്ലാതെ\nകച്ചവടം നടക്കില്ല.')],
 'ബിസിനസ് വിൽപ്പനയ്ക്ക്\nരേഖകൾ വേണം', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ബിസിനസ് വിൽക്കുമ്പോൾ ആദ്യം ചോദിക്കുന്നത് എന്താണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='What is asked first when selling a business? Comment below.',
 cap_mg='Business vilkkumbol aadyam chodikkunnathu enthanu? Comment cheyyoo.')
