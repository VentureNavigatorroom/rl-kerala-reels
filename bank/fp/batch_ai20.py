# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd095', 'pre_revenue', 'A', 'classroom', 'കണക്കുകളിൽ ലാഭം കാണിക്കുന്നുണ്ട്.', [('A', 'wide', 'ആദർശേ, പ്രൊജക്ഷനിൽ ലാഭം കാണിച്ചിട്ടുണ്ട്.'), ('V', 'V', 'നിമ്മീ, എന്നാൽ കയ്യിൽ പണമില്ലെന്ന് തോന്നുന്നു.'), ('A', 'A', 'ലാഭവും ക്യാഷ് ഫ്ലോയും തമ്മിൽ വ്യത്യാസമുണ്ട്.'), ('V', 'wide', 'പണത്തിന്റെ വരവുംപോക്കും കൃത്യമായി നോക്കണം.')],
 'ക്യാഷ് ഫ്ലോ നോക്കുക,\nപ്രതിസന്ധി ഒഴിവാക്കുക.', topics.CTAS['fp'][1], theme='crm',
 cap_ml='ബിസിനസ് കണക്കുകളിൽ ലാഭം കാണുമ്പോഴും പണമില്ലാതെ വരുന്നതെന്തുകൊണ്ട്? ക്യാഷ് ഫ്ലോ മാനേജ്മെന്റിന്റെ പ്രാധാന്യമെന്താണ്?',
 cap_en='Why does a business face cash shortages even when showing profit in accounts? What is the importance of cash flow management?',
 cap_mg='Business kanakkalil labham kanumbolum panamillathe varunnathenthekkondu? Cash flow managementinte pradhanyamenthanu?')


