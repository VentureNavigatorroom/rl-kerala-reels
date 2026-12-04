# inv: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd057', 'founder_raising', 'A', 'office', 'എൽഎൽപി ആണ്.\nഇൻവെസ്റ്റർക്ക് ഓഹരി കൊടുക്കാമോ?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങളുടെ എൽഎൽപിയിൽ ഇൻവെസ്റ്റർക്ക് ഷെയർ വേണം.'), ('V', 'V', 'നേഹ, എൽഎൽപിയിൽ ഷെയർ നൽകാൻ കഴിയില്ലല്ലോ.'), ('A', 'A', 'ഒരു പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഓഹരി നൽകാൻ സാധിക്കൂ.'), ('V', 'wide', 'നിക്ഷേപം വാങ്ങാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് ആകണം.')],
 'ഇക്വിറ്റി വാങ്ങാൻ\nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണം', topics.CTAS['inv'][1], theme='faq',
 cap_ml='എൽഎൽപി അല്ലെങ്കിൽ പാർട്ണർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ഓഹരികൾ നൽകാൻ കഴിയില്ല. ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തന്നെ വേണം. ഇൻവെസ്റ്റർമാരെ സമീപിക്കുന്നതിന് മുൻപ് ലിമിറ്റഡ് കമ്പനിയായി മാറ്റുക. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ?',
 cap_en='Only a private limited company can issue equity shares to investors. LLPs and partnerships cannot issue shares. Make sure your business structure is right before raising funds. Have questions about structural changes?',
 cap_mg='LLP allengil partnership sthapanangalkku shares nalkan kazhiyilla. Equity investment sweekarikkan private limited company thanne venam. Business structure correct aano? Comment cheyyoo?')

duo('vd058', 'founder_raising', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ പണം തന്നു.\nഉടൻ ചെലവാക്കാമോ?', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്ററുടെ പണം വന്നു, ഞാൻ സാധനങ്ങൾ ഓർഡർ ചെയ്തു.'), ('V', 'V', 'ആര്യേ, അത് നിയമവിരുദ്ധമാണ്, ഇപ്പോൾ തുക ഉപയോഗിക്കരുത്.'), ('A', 'A', 'ഓഹരി നൽകി PAS-3 ഫയൽ ചെയ്ത ശേഷമേ പണം തൊടാവൂ.'), ('V', 'wide', 'റിപ്പോർട്ട് നൽകിയ ശേഷം മാത്രം ചെലവാക്കുക.')],
 'PAS-3 ഫയൽ ചെയ്യാതെ\nപണം ചെലവാക്കരുത്', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർ നൽകിയ പണം ബാങ്ക് അക്കൗണ്ടിൽ വന്നയുടൻ ഉപയോഗിക്കാൻ പാടില്ല. ഷെയറുകൾ അലോട്ട് ചെയ്ത് PAS-3 എന്ന ഫോം ROC യിൽ ഫയൽ ചെയ്ത ശേഷം മാത്രമേ ആ പണം ബിസിനസ് ആവശ്യത്തിന് എടുക്കാവൂ. ഇതുപോലെയുള്ള നിയമപരമായ കാര്യങ്ങൾ അറിയാമോ?',
 cap_en='You cannot use the investment money immediately after it hits your bank account. You must complete share allotment and file form PAS-3 within specified timelines. Need clarification on investment filings?',
 cap_mg='Investor thanna panam bankil vannal udan chilavakkan padilla. Share allot cheythu PAS-3 file cheytha sesham mathram upayogikkuka. Ithanujichulla doubts undo?')

duo('vd060', 'angel', 'B', 'metro', 'എയ്ഞ്ചൽ ടാക്സ് ബാധ്യത.\nഇപ്പോഴും നിലവിലുണ്ടോ?', [('A', 'wide', 'കിരണേ, എയ്ഞ്ചൽ ഇൻവെസ്റ്റർ പണം തന്നാൽ നികുതി അടയ്ക്കണോ?'), ('V', 'V', 'അഞ്ജലീ, ഇപ്പോൾ ആ പേടി വേണ്ട.'), ('A', 'A', '2024-25 വർഷം മുതൽ എയ്ഞ്ചൽ ടാക്സ് പൂർണ്ണമായി ഒഴിവാക്കി.'), ('V', 'wide', 'ധൈര്യമായി നിക്ഷേപം സ്വീകരിക്കാം.')],
 'എയ്ഞ്ചൽ ടാക്സ് പൂർണ്ണമായി\nഒഴിവാക്കിയിട്ടുണ്ട്', topics.CTAS['inv'][1], theme='new',
 cap_ml='എയ്ഞ്ചൽ നിക്ഷേപകർ നടത്തുന്ന നിക്ഷേപങ്ങൾക്ക് ഉണ്ടായിരുന്ന എയ്ഞ്ചൽ ടാക്സ് 2024-25 സാമ്പത്തിക വർഷം മുതൽ പൂർണ്ണമായും ഒഴിവാക്കിയിട്ടുണ്ട്. ഇത് സ്റ്റാർട്ടപ്പുകൾക്ക് വലിയ ആശ്വാസമാണ്. ഇതിനെക്കുറിച്ച് കൂടുതൽ വിവരങ്ങൾ വേണോ?',
 cap_en='Angel tax has been completely abolished for all investors starting from FY 2024-25. This allows founders to raise early-stage funds without tax friction. Want to know more about funding compliance?',
 cap_mg='Angel tax 2024-25 fiscal year thottu muzhuvanaayi ozhivakkiyittund. Fund raise cheyyan ulla nalla avasaram aanithu. Ithu kurichu kooduthal ariyanamo?')

duo('vd062', 'nri_investor', 'A', 'beach', 'ഗൾഫിൽ നിന്നും പണം.\nറിപ്പോർട്ട് നൽകണോ?', [('A', 'wide', 'നിഖിലേ, ദുബായിലുള്ള കൂട്ടുകാരൻ ഇക്വിറ്റി പണം അയച്ചു.'), ('V', 'V', 'ദിവ്യേ, മടക്കി അയക്കാവുന്ന രീതിയിൽ ആണോ പണം വന്നത്?'), ('A', 'A', 'അതെയാണെങ്കിൽ ഓഹരി നൽകി 30 ദിവസത്തിനകം FC-GPR ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'റിസർവ് ബാങ്കിന്റെ നിർദ്ദേശം കൃത്യമായി പാലിക്കുക.')],
 'വിദേശ നിക്ഷേപത്തിന്\nFC-GPR ഫയൽ ചെയ്യുക', topics.CTAS['inv'][0], theme='new',
 cap_ml='വിദേശത്തുനിന്നോ NRI യോ മടക്കി അയക്കാവുന്ന (repatriation) അടിസ്ഥാനത്തിൽ ഇക്വിറ്റി നിക്ഷേപം നടത്തിയാൽ, ഓഹരികൾ നൽകി 30 ദിവസത്തിനകം RBI ക്ക് FC-GPR റിപ്പോർട്ട് സമർപ്പിക്കണം. വലുവേഷൻ റിപ്പോർട്ടും നിർബന്ധമാണ്. വിദേശ നിക്ഷേപം വാങ്ങാൻ പദ്ധതിയുണ്ടോ?',
 cap_en='For foreign or NRI investments on a repatriation basis, you must report FC-GPR to the RBI within 30 days of share allotment along with a valuation report. Are you receiving funds from abroad?',
 cap_mg='Videshathunnu repatriation basisil fund vannal allotment kazhinju 30 divasathinnakam RBI kk FC-GPR report nalkanom. Ningalkku videsha nikshepam undo?')
