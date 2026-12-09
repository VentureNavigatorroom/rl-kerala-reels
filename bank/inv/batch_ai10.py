# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd102', 'family_money', 'B', 'home', 'ബന്ധുക്കളുടെ പണത്തിന്\nപേപ്പർ വേണ്ടെന്നുവെക്കരുത്.', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്ന് പണം വാങ്ങി, പിന്നെ എന്തിനാ അഗ്രിമെന്റ്?'), ('V', 'V', 'സ്നേഹേ, അതും ഒരു നിക്ഷേപം തന്നെയാണല്ലോ.'), ('A', 'A', 'സുഹൃത്തുക്കളിൽ നിന്നും ബന്ധുക്കളിൽ നിന്നും വാങ്ങുന്ന പണത്തിനും ഷെയറും രേഖകളും വേണം.'), ('V', 'wide', 'നാളെ തർക്കങ്ങൾ ഒഴിവാക്കാൻ നിയമപരമായ വഴികൾ പാലിക്കുക.')],
 'ബന്ധങ്ങൾ സുരക്ഷിതം,\nരേഖകൾ കൃത്യം.', topics.CTAS['inv'][0], theme='faq',
 cap_ml='കുടുംബാംഗങ്ങളിൽ നിന്നും സുഹൃത്തുക്കളിൽ നിന്നും വാങ്ങുന്ന പണവും നിക്ഷേപമായി കണക്കാക്കണം. അതിനും കൃത്യമായ ഷെയറും അഗ്രിമെന്റും ഫയലിംഗും ആവശ്യമാണ്.',
 cap_en='Money from friends and family is still an investment: shares, agreement and filings are needed the same way.',
 cap_mg='Friends-ilum family-ilum ninnu vangunna panam investment thanne aanu. Athinum sharesum agreementum filingsum aavashyam aanu.')

duo('vd103', 'nri_investor', 'A', 'rooftop', 'ഗൾഫിൽ നിന്ന് പണം വന്നു,\nആർ.ബി.ഐ റിപ്പോർട്ട് ചെയ്തുോ?', [('A', 'wide', 'ശ്യാമേ, ദുബായിൽ നിന്ന് നിക്ഷേപം അക്കൗണ്ടിൽ എത്തി.'), ('V', 'V', 'ആര്യേ, ഇനി എന്തെങ്കിലും ചെയ്യാനുണ്ടോ?'), ('A', 'A', 'റീപാട്രിയേഷൻ അടിസ്ഥാനത്തിലുള്ള വിദേശ നിക്ഷേപത്തിന് എഫ്.സി-ജി.പി.ആർ റിപ്പോർട്ട് ചെയ്യണം.'), ('V', 'wide', 'അലോട്ട്മെന്റ് കഴിഞ്ഞ് മുപ്പത് ദിവസത്തിനുള്ളിൽ ആർ.ബി.ഐയിൽ അറിയിക്കണം.')],
 'നിയമങ്ങൾ പാലിച്ചാൽ,\nനിക്ഷേപം സുരക്ഷിതം.', topics.CTAS['inv'][1], theme='new',
 cap_ml='എൻ.ആർ.ഐ അല്ലെങ്കിൽ വിദേശ നിക്ഷേപകൻ റീപാട്രിയേഷൻ അടിസ്ഥാനത്തിൽ പണം തരുമ്പോൾ fair value പ്രകാരമുള്ള വിലയായിരിക്കണം. അലോട്ട്മെന്റ് കഴിഞ്ഞ് 30 ദിവസത്തിനകം ആർ.ബി.ഐക്ക് എഫ്.സി-ജി.പി.ആർ റിപ്പോർട്ട് ചെയ്യണം.',
 cap_en='NRI or foreign investor on repatriation basis requires a valuation report and reporting FC-GPR to RBI within 30 days of allotment.',
 cap_mg='NRI foreign investor repatriation basis-il panam tharumbol valuation reportum 30 days-akathum RBI-kku FC-GPR reportum cheyyannam.')

duo('vt104', 'angel', 'B', 'metro', '3 കാര്യം:\nടേം ഷീറ്റ് ഒപ്പിടുമ്പോൾ ശ്രദ്ധിക്കുക.', [('A', 'wide', 'കിരണേ, ഇൻവെസ്റ്റർ തന്ന ടേം ഷീറ്റ് ഒപ്പിടാൻ നോക്കുകയാണ്.'), ('V', 'V', 'അഞ്ജലീ, ഇതൊക്കെ നിയമപരമായി ബാധകമാണോ?'), ('A', 'A', 'ഭൂരിഭാഗവും നോൺ-ബൈൻഡിങ് ആണ്, എങ്കിലും ചില വ്യവസ്ഥകൾ ബാധകമാകും.'), ('V', 'wide', 'രഹസ്യസ്വഭാവവും എക്സ്ക്ലൂസീവിറ്റിയും ഒപ്പിട്ട നിമിഷം മുതൽ ബാധകമാണ്.')],
 'വ്യവസ്ഥകൾ അറിയുക,\nമുന്നോട്ട് പോവുക.', topics.CTAS['inv'][1], theme='tip',
 cap_ml='ടേം ഷീറ്റിലെ ഭൂരിഭാഗം വ്യവസ്ഥകളും നോൺ-ബൈൻഡിങ് ആണ്. എന്നാൽ രഹസ്യസ്വഭാവം, എക്സ്ക്ലൂസീവിറ്റി, ചില ചെലവുകൾ എന്നിവ ഒപ്പിട്ടത് മുതൽ ബാധകമാകാറുണ്ട്.',
 cap_en='A term sheet is mostly non-binding, but clauses like confidentiality, exclusivity, costs and governing law usually bind from signing.',
 cap_mg='Term sheet bhuribagam non-binding aanu. Ennal confidentiality, exclusivity, costs thudangiyavai signing thottu badhakam aanu.')

duo('vd105', 'cofounder_split', 'A', 'library', 'ഷെയർ ട്രാൻസ്ഫർ നിയന്ത്രിക്കാൻ\nആർട്ടിക്കിൾസ് മാറ്റണം.', [('A', 'wide', 'അനൂപേ, ഷെയർഹോൾഡേഴ്സ് അഗ്രിമെന്റിൽ എല്ലാ നിബന്ധനകളും എഴുതിയിട്ടുണ്ടല്ലോ.'), ('V', 'V', 'ഗ്രീഷ്മേ, പിന്നെ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'ആ വ്യവസ്ഥകൾ കമ്പനിയെ ബാധിക്കണമെങ്കിൽ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ ഭേദഗതി വേണം.'), ('V', 'wide', 'അില്ലെങ്കിൽ കരാറിന് നിയമപരമായ പൂർണ്ണത കിട്ടില്ല.')],
 'കരാറും ചട്ടവും,\nഒരേ പാതയിൽ.', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ഷെയർഹോൾഡേഴ്സ് അഗ്രിമെന്റിലെ റൈറ്റ്സ് കമ്പനിയെ മാത്രം ബാധിക്കണമെങ്കിൽ അത് ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ എഴുതി ചേർക്കണം. അതിനായി ആർട്ടിക്കിൾസ് ഭേദഗതി ചെയ്യേണ്ടതുണ്ട്.',
 cap_en='SHA rights bind the company only if written into the Articles of Association by amending the AoA.',
 cap_mg='SHA rights company-kku badhakam aavanamengil Articles of Association-il ezhuthi cherthu amend cheyyannam.')

duo('vd106', 'founder_raising', 'B', 'classroom', 'പണം അക്കൗണ്ടിൽ എത്തി;\nപിന്നെ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ആദർശേ, നിക്ഷേപകന്റെ പണം അക്കൗണ്ടിൽ വന്നിട്ട് ദിവസങ്ങളായി.'), ('V', 'V', 'നിമ്മീ, ഇനി ഷെയർ നൽകാൻ വൈകിയാലോ?'), ('A', 'A', 'പണം ലഭിച്ച് അറുപത് ദിവസത്തിനകം ഷെയർ അലോട്ട് ചെയ്യണം.'), ('V', 'wide', 'അല്ലെങ്കിൽ അടുത്ത പതിനഞ്ച് ദിവസത്തിനകം പണം തിരികെ നൽകണം.')],
 'സമയം പാലിക്കുക,\nനടപടികൾ കൃത്യമാക്കുക.', topics.CTAS['inv'][1], theme='faq',
 cap_ml='പ്രൈവറ്റ് പ്ലേസ്മെന്റിൽ പണം ലഭിച്ച് 60 ദിവസത്തിനകം ഷെയർ അലോട്ട് ചെയ്യണം. ഇല്ലെങ്കിൽ അടുത്ത 15 ദിവസത്തിനകം പണം തിരികെ നൽകണം, അല്ലെങ്കിൽ പലിശ നൽകേണ്ടി വരും.',
 cap_en='Allot shares within 60 days of receiving private placement money or refund within the next 15 days to avoid interest.',
 cap_mg='Private placement panam labhichu 60 days-akathu share allot cheyyannam. Illengil 15 days-akathu thirike nalkanam.')
