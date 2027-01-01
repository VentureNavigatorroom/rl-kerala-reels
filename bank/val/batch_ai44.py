# val: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd209', 'raising_round', 'A', 'office', 'ഇൻവെസ്റ്റ്മെന്റ് വാങ്ങാൻ വാല്യുവേഷൻ\nറിപ്പോർട്ട് ആര് തരും?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റ്മെന്റ് വാങ്ങാൻ വാല്യുവേഷൻ റിപ്പോർട്ട് വേണം.'), ('V', 'V', 'നേഹ, ആരിൽ നിന്നാണ് ഇത് വാങ്ങേണ്ടത്?'), ('A', 'A', 'സന്ദർഭം അനുസരിച്ച് CA, രജിസ്റ്റേർഡ് വാല്യുവർ, അല്ലെങ്കിൽ SEBI മർച്ചന്റ് ബാങ്കർ നൽകണം.'), ('V', 'wide', 'കൃത്യമായ ആളിൽ നിന്ന് വാങ്ങിയാൽ നിയമപരമായ പ്രശ്നം ഒഴിവാക്കാം.')],
 'ശരിയായ ആളിൽ നിന്ന്\nറിപ്പോർട്ട് വാങ്ങൂ', topics.CTAS['val'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റ്മെന്റ് വാങ്ങുമ്പോൾ വാല്യുവേഷൻ റിപ്പോർട്ട് ആര് നൽകണം എന്ന് അറിയേണ്ടതുണ്ട്. സന്ദർഭം അനുസരിച്ച് രജിസ്റ്റേർഡ് വാല്യുവർ അല്ലെങ്കിൽ CA ആണ് റിപ്പോർട്ട് തരേണ്ടത്. ഇത് മുൻകൂട്ടി മനസ്സിലാക്കുന്നത് ഉപകരിക്കും. നിങ്ങളുടെ ബിസിനസിൽ ഈ സംശയം ഉണ്ടോ?',
 cap_en='Who should issue the valuation report when raising investment? Depending on the context, a CA, registered valuer, or SEBI merchant banker must certify it. Understanding this early helps avoid regulatory issues. Have you checked your compliance requirements?',
 cap_mg='Investment vaangumbol valuation report aaru tharanam? Context anusarichu CA, registered valuer athava SEBI merchant banker tharanam. Ithu mumpottu ull compliance easy aakkum. Ningalkku ithil enthane samsayam?')

duo('qvd210', 'esop_plan', 'A', 'classroom', 'ഇസോപ്പ് കൊടുക്കാൻ\nകമ്പനി വാല്യുവേഷൻ ചെയ്യണോ?', [('A', 'wide', 'ആദർശേ, ജീവനക്കാർക്ക് ESOP കൊടുക്കാൻ തീരുമാനിച്ചു.'), ('V', 'V', 'നിമ്മീ, അതിന് വാല്യുവേഷൻ റിപ്പോർട്ട് നിർബന്ധമാണോ?'), ('A', 'A', 'അതെ, ഫെയർ വാല്യു അറിയാൻ അംഗീകൃത വാല്യുവേഷൻ റിപ്പോർട്ട് വേണം.'), ('V', 'wide', 'കൃത്യമായ കണക്ക് ഇല്ലാതെ ESOP നൽകാറില്ല.')],
 'ESOP നൽകും മുൻപ്\nവാല്യുവേഷൻ ചെയ്യൂ', topics.CTAS['val'][1], theme='crm',
 cap_ml='ജീവനക്കാർക്ക് ESOP നൽകുന്നതിന് മുൻപ് കമ്പനിയുടെ വാല്യുവേഷൻ ചെയ്യേണ്ടതുണ്ട്. ഫെയർ വാല്യു നിശ്ചയിക്കാൻ അംഗീകൃത വാല്യുവേഷൻ റിപ്പോർട്ട് അത്യാവശ്യമാണ്. ശരിയായ രീതിയിൽ ESOP പ്ലാൻ തയ്യാറാക്കുക. നിങ്ങളുടെ ടീമിൽ ആർക്കെങ്കിലും ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Valuation is required before issuing ESOPs to employees. An accepted valuation report is needed to arrive at the fair value of shares. Share this with a founder friend who is planning an ESOP pool.',
 cap_mg='Employeesnnu ESOP kodukkum munpu valuation cheyyanam. Fair value ariyaan accepted valuation report aavasyamaan. ESOP plan cheyyunna koottukaaranu ithu ayachu kodukkoo.')

duo('qvd211', 'nri_share_issue', 'A', 'rooftop', 'NRI നിക്ഷേപത്തിന്\nവാല്യുവേഷൻ നിർബന്ധമാണോ?', [('A', 'wide', 'ശ്യാമേ, ഗൾഫിൽ നിന്ന് സുഹൃത്ത് ഷെയർ വാങ്ങാൻ വരുന്നു.'), ('V', 'V', 'ആര്യേ, വാല്യുവേഷനിൽ പ്രത്യേക നിബന്ധന ഉണ്ടോ?'), ('A', 'A', 'അതെ, ഫെയർ വാല്യുവിൽ കുറഞ്ഞ വിലയിൽ ഷെയർ നൽകാൻ കഴിയില്ല.'), ('V', 'wide', 'CA അല്ലെങ്കിൽ മർച്ചന്റ് ബാങ്കർ റിപ്പോർട്ട് ഇതിന് വേണം.')],
 'NRI നിക്ഷേപത്തിൽ\nഫെയർ വാല്യു പ്രധാനം', topics.CTAS['val'][0], theme='new',
 cap_ml='NRI നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ ഫെയർ വാല്യുവിൽ കുറഞ്ഞ നിരക്കിൽ ഷെയറുകൾ നൽകാൻ കഴിയില്ല. ഇതിനായി CA അല്ലെങ്കിൽ മർച്ചന്റ് ബാങ്കറുടെ വാല്യുവേഷൻ റിപ്പോർട്ട് അത്യാവശ്യമാണ്. നിയമപരമായ നടപടികൾ പാലിക്കുന്നത് ഭാവിയിലെ പ്രശ്നങ്ങൾ ഒഴിവാക്കും. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കുറിക്കൂ.',
 cap_en='When taking foreign or NRI investment, shares cannot be issued below fair value. A certified valuation report from a CA or SEBI registered merchant banker is required. Are you planning foreign investment?',
 cap_mg='NRI investment edukkumbol fair value-il kuranju share kodukkaan pattilla. CA athava merchant banker report ithinu aavasyamaan. Ningalkku ithil enghane samsayamund?')

duo('qvd212', 'partner_exit', 'B', 'library', 'പാർട്ണർ പിരിയുമ്പോൾ\nവാല്യുവേഷൻ എങ്ങനെ ചെയ്യും?', [('A', 'wide', 'അനൂപേ, പാർട്ണർ കമ്പനിയിൽ നിന്ന് പിരിയാൻ പോകുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇറങ്ങുമ്പോൾ എത്ര തുക നൽകണമെന്ന് എങ്ങനെ അറിയും?'), ('A', 'A', 'നിർദ്ദിഷ്ട തീയതിയിലെ വാല്യുവേഷൻ റിപ്പോർട്ട് അടിസ്ഥാനമാക്കാം.'), ('V', 'wide', 'ഡിസിഎഫ് അല്ലെങ്കിൽ നെറ്റ് അസറ്റ് വഴി ഇത് ചെയ്യാം.')],
 'പങ്കാളി പിരിയുമ്പോൾ\nകൃത്യമായ വാല്യുവേഷൻ', topics.CTAS['val'][1], theme='crm',
 cap_ml='ഒരു പാർട്ണർ കമ്പനിയിൽ നിന്ന് പിരിയുമ്പോൾ കൃത്യമായ വാല്യുവേഷൻ നടത്തേണ്ടതുണ്ട്. ഡിസിഎഫ് അല്ലെങ്കിൽ നെറ്റ് അസറ്റ് വാല്യു രീതികൾ ഇതിനായി ഉപയോഗിക്കാം. തർക്കങ്ങൾ ഒഴിവാക്കാൻ റിപ്പോർട്ട് സഹായിക്കും. ഇതിൽ കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='When a partner exits a company, valuation on a specific date is crucial. Methods like DCF or Net Asset Value are commonly used. Proper valuation prevents future conflicts. What is your experience with partner exits?',
 cap_mg='Partner exit aavumbol specific date-le valuation report aavasyamaan. DCF athava Net Asset Value vazhi ithu cheyyaam. Ningalude samsayangal comment cheyyoo.')
