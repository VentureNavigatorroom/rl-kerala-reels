# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd114', 'llp_owner', 'B', 'library', 'LLP ആണ് കമ്പനിയല്ല.\nപിന്നെ ഫയലിംഗ് വേണോ?', [('A', 'wide', 'അനൂപേ, ഞങ്ങളുടെ സ്ഥാപനം ഒരു എൽഎൽപിയാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് കമ്പനികളെ പോലെ ഫയലിംഗ് ഉണ്ടോ?'), ('A', 'A', 'തീർച്ചയായും, മെയ് മുപ്പതിനും ഒക്ടോബർ മുപ്പതിനും ഡ്യൂ ഉണ്ട്.'), ('V', 'wide', 'എൽഎൽപിക്കും കൃത്യമായി റിട്ടേൺ സമർപ്പിക്കണം.')],
 'എൽഎൽപി ഉടമകൾ\nതീയതികൾ ഓർക്കുക', topics.CTAS['roc'][1], theme='faq',
 cap_ml='എൽഎൽപി സ്ഥാപനങ്ങളും കൃത്യമായി വാർഷിക റിട്ടേണുകൾ സമർപ്പിക്കണം. സമയപരിധികൾ അറിയുക.\nFILING എന്ന് കമ്മെന്റ് ചെയ്യൂ.',
 cap_en='LLP businesses must also file their annual returns on time. Know the deadlines.\nComment FILING.',
 cap_mg='LLP stapanangalum krithyamai vaarshika returnukal samarpikkanam. Samayaparidhikal ariyuka.\nFILING enn comment cheyoo.')

duo('rcd115', 'nri_director', 'A', 'metro', 'ദുബായിൽ ഇരിക്കുന്ന ഡയറക്ടർക്ക്\nകെവൈസി എങ്ങനെ?', [('A', 'wide', 'കിരണേ, ഞങ്ങളുടെ കമ്പനിയുടെ ഡയറക്ടർ വിദേശത്താണ്.'), ('V', 'V', 'അഞ്ജലീ, അയാൾക്ക് ഇവിടെയുള്ള കെവൈസി ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'തീർച്ചയായും, സെപ്റ്റംബർ മുപ്പതിന് മുൻപ് ചെയ്യണം.'), ('V', 'wide', 'വിദേശത്തിരുന്നാലും ഈ നിയമം ബാധകമാണ്.')],
 'വിദേശത്തുള്ള ഡയറക്ടർമാരും\nകെവൈസി ചെയ്യണം', topics.CTAS['roc'][0], theme='crm',
 cap_ml='വിദേശത്ത് താമസിക്കുന്ന ഡയറക്ടർമാരും സമയബന്ധിതമായി കെവൈസി പൂർത്തിയാക്കണം.\nROC എന്ന് കമ്മെന്റ് ചെയ്യൂ.',
 cap_en='Directors living abroad must also complete their KYC on time.\nComment ROC.',
 cap_mg='Videshath thamasikkunna directormarum samayabandhithamai KYC poorthiyakkanam.\nROC enn comment cheyoo.')

duo('rcd116', 'new_company_roc', 'B', 'metro', 'ആദ്യ ഓഡിറ്റർ നിയമനം\nഎത്ര ദിവസത്തിനകം?', [('A', 'wide', 'കിരണേ, പുതിയ കമ്പനി തുടങ്ങി, ഓഡിറ്ററെ വെച്ചോ?'), ('V', 'V', 'അഞ്ജലീ, അത് കുറച്ചു കഴിഞ്ഞു വെച്ചാൽ മതിയോ?'), ('A', 'A', 'ഇല്ല, മുപ്പത് ദിവസത്തിനകം ഓഡിറ്ററെ നിയമിക്കണം.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ശ്രദ്ധിക്കേണ്ട കാര്യമാണിത്.')],
 'ആദ്യ നിയമനങ്ങൾ\nസമയത്ത് ചെയ്യുക', topics.CTAS['roc'][1], theme='faq',
 cap_ml='പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്ത് ആദ്യ മുപ്പത് ദിവസത്തിനകം ഓഡിറ്ററെ നിയമിക്കണം.\nFILING എന്ന് കമ്മെന്റ് ചെയ്യൂ.',
 cap_en='First auditor must be appointed within thirty days of company incorporation.\nComment FILING.',
 cap_mg='Puthiya kampani register cheythu aadhya 30 divasathinakam auditare niyamikkanam.\nFILING enn comment cheyoo.')

duo('rct117', 'late_filer', 'B', 'office', '3 കാര്യം:\nകമ്പനി ഫയലിംഗിൽ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, കമ്പനി വാർഷിക ഫയലിംഗ് മുടങ്ങാതിരിക്കാൻ.'), ('V', 'V', 'നേഹ, കൃത്യമായ തീയതികൾ കലണ്ടറിൽ കുറിച്ചിടുക.'), ('A', 'A', 'ഓഡിറ്ററുമായി മുൻകൂട്ടി സംസാരിച്ച് രേഖകൾ തയ്യാറാക്കുക.'), ('V', 'wide', 'അവസാന നിമിഷത്തെ തിരക്ക് ഒഴിവാക്കാം.')],
 'കൃത്യമായ പ്ലാനിംഗ്\nവലിയ പിഴ ഒഴിവാക്കും', topics.CTAS['roc'][0], theme='tip',
 cap_ml='കമ്പനി ഫയലിംഗ് എളുപ്പമാക്കാൻ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. കൃത്യത പാലിക്കുക.\nROC എന്ന് കമ്മെന്റ് ചെയ്യൂ.',
 cap_en='Three tips to make company filing smooth and penalty-free. Keep track.\nComment ROC.',
 cap_mg='Company filing eluppamakkan moonu karyangal shraddikkuka. Krithyatha palikkuka.\nROC enn comment cheyoo.')


