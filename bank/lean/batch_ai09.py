# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd056', 'interview_mistake', 'B', 'rooftop', 'കസ്റ്റമറോട് ചോദിക്കുമ്പോൾ ചെയ്യുന്ന\nതെറ്റ്', [('A', 'wide', 'ശ്യാമേ, നിങ്ങൾ ഇത് വാങ്ങുമോ എന്ന് ചോദിച്ചു.'), ('V', 'V', 'ആര്യേ, അവർ വാങ്ങുമെന്ന് പറഞ്ഞു.'), ('A', 'A', 'പക്ഷേ ആരും പണം തന്നില്ല.'), ('V', 'wide', 'പഴയ കാര്യങ്ങളും നൽകിയ പണവും ചോദിക്കുക.')],
 'വാക്കുകൾ വിശ്വസിക്കരുത്\nയഥാർത്ഥ പണം നോക്കുക', topics.CTAS['lean'][1], theme='faq',
 cap_ml='കസ്റ്റമറോട് ഭാവിയിൽ വാങ്ങുമോ എന്ന് ചോദിക്കരുത്. മുൻപ് ചെയ്ത കാര്യങ്ങൾ ചോദിക്കുക. PIVOT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Do not ask customers if they will buy in the future. Ask about their past actions. Comment PIVOT.',
 cap_mg='Customerodu vaangumo ennu chodikkaruthu. Munpu cheytha karyangal chodikkuka. Comment PIVOT.')

duo('lnd058', 'preorder_test', 'B', 'metro', 'പ്രീ-ഓർഡർ എടുത്തു. പിന്നെ എന്താണ്\nശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'കിരണേ, പണം മുൻകൂട്ടി വാങ്ങി.'), ('V', 'V', 'അഞ്ജലീ, ഇനി ഡെലിവറി നടത്തണം.'), ('A', 'A', 'വ്യക്തമായ റീഫണ്ട് നിബന്ധനകൾ വേണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് സാധനം എത്തിക്കുക.')],
 'കൃത്യമായ ഡെലിവറി വേണം\nഉടൻ ഈ റീൽ സുഹൃത്തിന് അയക്കൂ', topics.CTAS['lean'][0], theme='crm',
 cap_ml='പ്രീ-ഓർഡർ എടുക്കുമ്പോൾ വ്യക്തമായ റീഫണ്ട് നിബന്ധനകളും കൃത്യമായ ഡെലിവറി തീയതിയും നൽകുക. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഈ റീൽ അയക്കൂ.',
 cap_en='Give clear refund terms and honest delivery dates for pre-orders. Send this reel to a friend starting a business.',
 cap_mg='Pre-order edukumbol clear refund terms venam. Business thudangunna koottukaran ee reel ayakku.')

