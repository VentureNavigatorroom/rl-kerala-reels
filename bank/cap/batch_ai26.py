# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd242', 'share_transfer', 'B', 'rooftop', 'ഷെയർ കൈമാറ്റം ചെയ്തു\nപിന്നെ ROC അറിയേണ്ടേ?', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയുടെ ഓഹരികൾ കൈമാറ്റം ചെയ്തുകഴിഞ്ഞു.'), ('V', 'V', 'ആര്യേ, ഇത് ആരെങ്കിലും അറിയിക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'കമ്പനിയുടെ രേഖകളിലും ROC ഫയലിംഗിലും ഇത് കാണിക്കണം.'), ('V', 'wide', 'അറിയിച്ചില്ലെങ്കിൽ പിന്നീട് വലിയ പിഴ വരാം.')],
 'കൈമാറ്റം കഴിഞ്ഞാൽ\nഉടൻ ഫയൽ ചെയ്യൂ', topics.CTAS['cap'][0], theme='new',
 cap_ml='ഓഹരികൾ കൈമാറ്റം ചെയ്യുമ്പോൾ അത് കമ്പനിയുടെ രേഖകളിൽ മാറ്റം വരുത്തുകയും ROC യിൽ അറിയിക്കുകയും വേണം. ഈ നിയമം ശ്രദ്ധിച്ചോ?',
 cap_en='When shares are transferred, it must be updated in company records and filed with the ROC. Did you follow this compliance?',
 cap_mg='Oharikal kaimātam cheyyumbol athu kampaniyude rekhakalil māttam varuthukayum ROCyil ariyikkukayum vēnam. ఈ niyamam shraddhichō?')
