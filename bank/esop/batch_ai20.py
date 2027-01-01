# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd183', 'investor_pool', 'A', 'rooftop', 'നിക്ഷേപകർ കാണുന്നത്\nകാപ്പ് ടേബിൾ!', [('A', 'wide', 'ശ്യാമേ, ESOP പൂൾ മാറ്റിവെക്കുമ്പോൾ എന്താണ് സംഭവിക്കുന്നത്?'), ('V', 'V', 'ആര്യേ, സ്ഥാപകരുടെ ശതമാനം കുറയുമോ?'), ('A', 'A', 'അതെ, പൂൾ കാരണം നിങ്ങളുടെ ഓഹരി ശതമാനം കുറയും.'), ('V', 'wide', 'നിക്ഷേപകർ ഇത് പരിശോധിക്കും.')],
 'കാപ്പ് ടേബിൾ\nശ്രദ്ധിക്കുക', topics.CTAS['esop'][0], theme='new',
 cap_ml='നിക്ഷേപകർ കമ്പനിയിലെ കാപ്പ് ടേബിൾ പരിശോധിക്കുമ്പോൾ ഇഎസ്\u200cഒപി പൂൾ എങ്ങനെ ബാധിക്കുന്നു? സ്ഥാപകർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യം.',
 cap_en='How does an ESOP pool affect the cap table that investors check? Watch to know more.',
 cap_mg='Nishepakar companyയിലെ cap table parisodhikkumbol ESOP pool engane badhikkum? Ariyan veedu kaanu.')
