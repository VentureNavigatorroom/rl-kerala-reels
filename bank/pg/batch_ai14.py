# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd073', 'proprietor_pg', 'A', 'gym', 'ഒറ്റയ്ക്കുള്ള ബിസിനസ് ഗേറ്റ്\u200cവേ KYC', [('A', 'wide', 'ജസ്റ്റിനേ, ഒരു പ്രൊപ്രൈറ്റർഷിപ്പ് സ്ഥാപനമുണ്ട്.'), ('V', 'V', 'റിയാ, ഗേറ്റ്\u200cവേ കിട്ടാൻ എന്ത് രേഖകൾ വേണം?'), ('A', 'A', 'ഐഡന്റിറ്റി പ്രൂഫും ബിസിനസ് പ്രൂഫും ബാങ്ക് വിവരങ്ങളും വേണം.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും കൃത്യമായി നൽകുക.')],
 'ആവശ്യമായ രേഖകൾ\nകൃത്യമായി നൽകുക', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ഗേറ്റ് വേ കെവൈസി ചെയ്യാൻ ആവശ്യമായ രേഖകളെക്കുറിച്ചറിയാൻ പേയ്മെന്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know the required documents for proprietor gateway KYC by commenting below.',
 cap_mg='പ്രൊപ്രൈറ്റർഷിപ്പ് ബിസിനസിന് ഗേറ്റ്\u200cവേ എടുക്കാൻ ആവശ്യമായ രേഖകൾ അറിയാൻ PAYMENT എന്ന് കമന്റ് ചെയ്യൂ.')
