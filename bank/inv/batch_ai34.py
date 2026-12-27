# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd188', 'family_money', 'A', 'home', 'വീട്ടിൽ നിന്ന് പണം വാങ്ങി ബിസിനസ്സ്\nതുടങ്ങി.', [('A', 'wide', 'അരുണേ, കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങി സ്റ്റാർട്ടപ്പ് തുടങ്ങി.'), ('V', 'V', 'സ്നേഹേ, ഇതിന് പേപ്പറുകൾ ഒന്നും വേണ്ടാത്തതാണോ?'), ('A', 'A', 'അല്ല, കുടുംബത്തിന്റെ പണമായാലും നിക്ഷേപമായി കാണണം.'), ('V', 'wide', 'അതിനും ഷെയറും കൃത്യമായ കരാറുകളും ആവശ്യമാണ്.')],
 'കുടുംബത്തിന്റെ പണമായാലും,\nകരാർ നിർബന്ധമാണ്.', topics.CTAS['inv'][0], theme='crm',
 cap_ml='കുടുംബത്തിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ പണം വാങ്ങുമ്പോൾ രേഖകൾ ഒന്നും സൂക്ഷിക്കാറില്ലേ? അത് വലിയ നിയമപരമായ കുരുക്കുകൾ ഉണ്ടാക്കാം.\nബന്ധുക്കളിൽ നിന്ന് പണം വാങ്ങുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത് എന്തൊക്കെയാണ്?',
 cap_en='Taking money from family is still an investment that requires proper agreements and share allocation.',
 cap_mg='Family-ൽ നിന്ന് money വാങ്ങി business തുടങ്ങുമ്പോൾ agreement വേണം. Shares കൊടുക്കുന്നതാണ് നിയമം.')

duo('vd189', 'nri_investor', 'B', 'rooftop', 'ദുബായിൽ നിന്ന് പണം അയച്ചു തന്നു.', [('A', 'wide', 'ശ്യാമേ, ഗൾഫിൽ നിന്ന് സുഹൃത്ത് ബിസിനസ്സിലേക്ക് പണം തന്നു.'), ('V', 'V', 'ആര്യേ, ഇതിന് റിസർവ് ബാങ്കിന്റെ അനുമതി വേണമോ?'), ('A', 'A', 'ആദ്യം വാല്ുവേഷൻ റിപ്പോർട്ട് എടുക്കണം.'), ('V', 'wide', '30 ദിവസത്തിനകം ആർബിഐ പോർട്ടലിൽ റിപ്പോർട്ട് ചെയ്യണം.')],
 'വിദേശ നിക്ഷേപമാണെങ്കിൽ,\nകൃത്യസമയത്ത് റിപ്പോർട്ട്\nചെയ്യുക.', topics.CTAS['inv'][1], theme='new',
 cap_ml='വിദേശത്ത് നിന്ന് ബിസിനസ്സിലേക്ക് നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ വാല്ുവേഷൻ റിപ്പോർട്ടും ആർബിഐ റിപ്പോർട്ടിംഗും നിർബന്ധമാണ്. ഇത് തെറ്റിയാൽ പ്രശ്നങ്ങൾ ഉണ്ടാകാം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Foreign investments require valuation reports and reporting to the RBI within specific timelines.',
 cap_mg='NRI investor-ൽ നിന്ന് money വാങ്ങുമ്പോൾ valuation report ഉം RBI reporting ഉം വേണം.')

duo('vd191', 'cofounder_split', 'A', 'metro', 'ടേം ഷീറ്റ് ഒപ്പിട്ടു, പണം വന്നില്ല.', [('A', 'wide', 'കിരണേ, ഇൻവെസ്റ്ററുമായി ടേം ഷീറ്റ് ഒപ്പിട്ടു.'), ('V', 'V', 'അഞ്ജലീ, പക്ഷേ അക്കൗണ്ടിലേക്ക് പണം വന്നില്ല.'), ('A', 'A', 'ടേം ഷീറ്റ് സാധാരണയായി നിയമപരമായി ബാധകമല്ല.'), ('V', 'wide', 'കോൺഫിഡൻഷ്യാലിറ്റി പോലുള്ള കാര്യങ്ങൾ മാത്രമാണ് ഉറപ്പുള്ളത്.')],
 'ടേം ഷീറ്റ് ഒപ്പിട്ടാൽ മാത്രം,\nപണം എത്തിയെന്ന് കരുതരുത്.', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ടേം ഷീറ്റിൽ ഒപ്പിട്ട ഉടൻ പണം വരും എന്ന് കരുതുന്നവരുണ്ട്. എന്നാൽ ഇതിന്റെ നിയമപരമായ വശങ്ങൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ?\nഇതുപോലെ എന്തെങ്കിലും അനുഭവം ഉണ്ടായിട്ടുണ്ടോ?',
 cap_en='A term sheet is mostly non-binding except for specific clauses like confidentiality and exclusivity.',
 cap_mg='Term sheet sign ചെയ്തതുകൊണ്ട് മാത്രം money account-ൽ വരണമെന്നില്ല. അത് non-binding ആണ്.')

duo('vt192', 'founder_raising', 'B', 'gym', '3 കാര്യം: നിക്ഷേപം എടുക്കും മുൻപ്\nഅറിഞ്ഞിരിക്കേണ്ടത്.', [('A', 'wide', 'ജസ്റ്റിനേ, ബിസിനസ്സിലേക്ക് ഫണ്ട് എടുക്കാൻ പദ്ധതിയുണ്ടോ?'), ('V', 'V', 'റിയാ, അതിന് പ്രധാനമായും മൂന്ന് രേഖകൾ ആവശ്യമാണ്.'), ('A', 'A', 'ടേം ഷീറ്റും എസ്എസ്എയും ഷെയർഹോൾഡേഴ്സ് കരാറും വേണം.'), ('V', 'wide', 'ഇവയെല്ലാം കൃത്യമായി മനസ്സിലാക്കി മാത്രം മുന്നോട്ട് പോവുക.')],
 'കരാറുകൾ വായിച്ചു നോക്കുക,\nനിയമങ്ങൾ പാലിക്കുക.', topics.CTAS['inv'][1], theme='tip',
 cap_ml='ബിസിനസ്സിലേക്ക് നിക്ഷേപം സ്വീകരിക്കുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട നിയമപരമായ രേഖകൾ ഏതൊക്കെയാണെന്ന് അറിയാമോ?\nഈ വിവരങ്ങൾ നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things to know before raising funds: term sheets, subscription agreements, and shareholder contracts.',
 cap_mg='Investment എടുക്കും മുൻപ് term sheet, SSA, SHA എന്നിവയെക്കുറിച്ച് അറിഞ്ഞിരിക്കണം.')

desk('vk008', 'angel', 'A', 'ഇക്വിറ്റി നിക്ഷേപം എടുക്കാൻ\nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണോ?', [('W', 'wide', 'സത്യം പറ, വീണ പാർട്ണർഷിപ്പിൽ ഫണ്ട് എടുത്താൽ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി പറ്റൂ.'), ('W', 'close', 'അപ്പോൾ എൽ.എൽ.പിയിൽ ഷെയർ കൊടുക്കാൻ പറ്റില്ലേ?'), ('K', 'panel:docs', 'അവൾ പ്രൈവറ്റ് ലിമിറ്റഡ് ആക്കി മാറ്റി.'), ('K', 'panel:bank', 'ഓഫർ ലെറ്റർ നൽകി പണം സ്വീകരിച്ചു.'), ('W', 'think:calendar', '60 ദിവസത്തിനകം അലോട്ട് ചെയ്യണോ?'), ('K', 'panel:tick', 'അതെ, പണം ലഭിച്ച് 60 ദിവസത്തിനകം ഷെയർ നൽകണം.'), ('K', 'panel:certificate', '15 ദിവസത്തിനകം പി.എ എസ്-ത്രി ഫയൽ ചെയ്യണം.'), ('W', 'gag:papers', 'നിയമങ്ങൾ കർശനമാണല്ലോ.'), ('K', 'react:laugh', 'ശരിയായി ചെയ്താൽ സുരക്ഷിതമാണ്.'), ('W', 'close', 'വ്യക്തത വന്നു.'), ('K', 'wide', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')],
 'ഇക്വിറ്റി നിക്ഷേപത്തിന്\nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണം', topics.CTAS['inv'][0], example='വീണ', theme='faq', opener='office',
 cap_ml='ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി നിർബന്ധമാണ്. നിയമപരമായ നടപടികൾ അറിയുക.',
 cap_en='Private limited company structure is mandatory to accept equity investments. Learn the correct process.',
 cap_mg='Equity നിക്ഷേപം സ്വീകരിക്കാൻ Pvt Ltd കമ്പനി വേണം.')

