# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('est122', 'investor_pool', 'B', 'classroom', '3 കാര്യം: ESOP പൂളും നിക്ഷേപകരും.', [('A', 'wide', 'ആദർശേ, സ്റ്റാർട്ടപ്പിൽ ESOP പൂൾ ഉണ്ടാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, ഇത് ഫൗണ്ടർമാരുടെ ഓഹരി ശതമാനത്തെ കുറയ്ക്കാം.'), ('A', 'A', 'നിക്ഷേപകർ ക്യാപ് ടേബിളിൽ ഇത് പരിശോധിക്കും.'), ('V', 'wide', 'ആസൂത്രണം ഇല്ലാതെ പൂൾ ഉണ്ടാക്കിയാൽ കണക്കുകൾ മാറും.')],
 'പൂൾ ഉണ്ടാക്കുമ്പോൾ\nക്യാപ് ടേബിൾ ശ്രദ്ധിക്കുക.', topics.CTAS['esop'][0], theme='tip',
 cap_ml='ESOP പൂൾ ഉണ്ടാക്കുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കുക. ഇത് നിങ്ങളുടെ ശതമാനത്തെ ബാധിക്കും. നിക്ഷേപകർ ഇത് ക്യാപ് ടേബിളിൽ പരിശോധിക്കും.',
 cap_en='3 things about ESOP pools: they reduce founder percentage and appear in cap tables that investors check.',
 cap_mg='3 karyam: ESOP pool undakkumbol founder-ude percentage kurayum. Investor-kal cap table-il ithu parishodikkum.')
