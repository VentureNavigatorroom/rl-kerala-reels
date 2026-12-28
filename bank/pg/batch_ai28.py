# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd137', 'online_seller_pg', 'A', 'rooftop', 'ബാങ്ക് അക്കൗണ്ട് പേരും ബിസിനസ് പേരും', [('A', 'wide', 'ശ്യാമേ, രെജിസ്ട്രേഷനിലെ പേരും ബാങ്ക് അക്കൗണ്ട് പേരും വ്യത്യാസമാണോ?'), ('V', 'V', 'ആര്യേ, ഇത് ഗേറ്റ്\u200cവേ പരിശോധനയിൽ പ്രശ്നമാകുമോ?'), ('A', 'A', 'പേര് മൂന്ന് സ്ഥലത്തും ഒരേപോലെ ആയിരിക്കണം.'), ('V', 'wide', 'വ്യത്യാസം വന്നാൽ അക്കൗണ്ട് ആക്ടിവേഷൻ വൈകാം.')],
 'പേരുകൾ ഒപ്പത്തിനൊപ്പം\nതടസ്സങ്ങൾ മാറ്റാം', topics.CTAS['pg'][0], theme='new',
 cap_ml='ബിസിനസ് രേഖകളിലെയും ബാങ്ക് അക്കൗണ്ടിലെയും പേരുകൾ തമ്മിൽ വ്യത്യാസം ഉണ്ടായാൽ എന്ത് സംഭവിക്കും? അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Why name mismatch between bank account and business registration delays gateway activation.',
 cap_mg='Business rekhakalileum bank account-ileum perukal thammil vyathyaasam undayal enthu sambhavikkum? Ariyaan comment cheyyoo.')

duo('pgd138', 'service_pro_pg', 'A', 'home', 'വ്യക്തിഗത അക്കൗണ്ടിൽ ബിസിനസ് പണം\nസ്വീകരിക്കുന്നുവോ?', [('A', 'wide', 'അരുണേ, സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസിന്റെ പേരിൽ തന്നെ വേണം.'), ('V', 'V', 'സ്നേഹേ, വ്യക്തിയുടെ പേരുള്ള അക്കൗണ്ട് നൽകിയാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'സ്ഥാപനത്തിന്റെ പേരിൽ ഉള്ള ബാങ്ക് അക്കൗണ്ട് നിർബന്ധമാണ്.'), ('V', 'wide', 'പേര് മാറിയാൽ ഗേറ്റ്\u200cവേ അനുമതി വൈകാം.')],
 'അക്കൗണ്ട് പേര്\nബിസിനസിന്റേത് ആകട്ടെ', topics.CTAS['pg'][0], theme='crm',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ സെറ്റിൽമെന്റ് അക്കൗണ്ട് ഏത് പേരിൽ ആയിരിക്കണം? സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Why your gateway settlement account must be in the business name.',
 cap_mg='Payment gateway settlement account ethu peril ആയിരിക്കണം? Samshyangal comment cheyyoo.')
