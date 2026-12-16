# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgt090', 'new_company_pg', 'A', 'library', '3 കാര്യം: പുതിയ കമ്പനിക്ക് ഗേറ്റ്\u200cവേ', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനിക്ക് ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, തുടക്കത്തിൽ എന്തൊക്കെ രേഖകളാണ് പ്രധാനമായും വേണ്ടത്?'), ('A', 'A', 'കമ്പനിയുടെ പാനും ഇൻകോർപ്പറേഷൻ രേഖകളും വേണം.'), ('V', 'wide', 'കൂടാതെ ബാങ്ക് അക്കൗണ്ട് വിവരങ്ങളും നിർബന്ധമാണ്.')],
 'കമ്പനിക്ക് ഗേറ്റ്\u200cവേ?\nഈ രേഖകൾ വേണം', topics.CTAS['pg'][1], theme='tip',
 cap_ml='പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്കായി ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ കമ്പനി പാൻ, ഇൻകോർപ്പറേഷൻ രേഖകൾ, ബാങ്ക് വിവരങ്ങൾ എന്നിവ കരുതിവെയ്ക്കുക. കൂടുതൽ വിവരങ്ങൾക്ക് പേയ്മെന്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keep company PAN, incorporation records, and bank details ready when setting up a payment gateway for a new company. Comment PAYMENT for details.',
 cap_mg='Puthiya private limited company-kku payment gateway edukkumbol company PAN, incorporation records, bank details karuthivachu. Comment PAYMENT for details.')
