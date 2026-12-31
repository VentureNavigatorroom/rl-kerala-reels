# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld116', 'late_payment', 'A', 'library', 'നാല് മാസമായി\nപണം കിട്ടിയില്ല.\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'അനൂപേ, സപ്ലയർക്ക് മാസങ്ങളായി പണം കിട്ടിയില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, കരാറിൽ തീയതികൾ ഒന്നും ഇല്ലായിരുന്നു.'), ('A', 'A', 'ചെറുകിട സ്ഥാപനങ്ങൾക്ക് പ്രത്യേക നിയമമുണ്ട്.'), ('V', 'wide', 'കൃത്യസമയത്ത് പണം നൽകേണ്ടതുണ്ട്.')],
 'വൈകിയാൽ പലിശ\nനൽകേണ്ടി വരും.', topics.CTAS['clause'][0], theme='crm',
 cap_ml='സപ്ലയർക്ക് മാസങ്ങളായി പണം കിട്ടാതെ വരുമ്പോൾ വലിയ പ്രതിസന്ധിയാകും. രജിസ്റ്റർ ചെയ്ത ചെറുകിട സ്ഥാപനങ്ങൾക്ക് പണം നൽകേണ്ട നിയമങ്ങൾ അറിഞ്ഞിരിക്കുക. ഈ കാര്യം സുഹൃത്തുക്കളുമായി പങ്കിടൂ. CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Delayed payments can severely impact small businesses. Understanding payment timelines and regulations is crucial for smooth operations.',
 cap_mg='Supplierukku masangalai panam kittathe varumbol valiya crisis akum. Registar cheitha cherukida sthapanangalkku panam nalkenda niyamangal arinjirikku. CLAUSE ennu comment cheyyoo.')

duo('clt117', 'about_to_sign', 'B', 'rooftop', '3 കാര്യം:\nകരാറിൽ ഒപ്പിടും മുൻപ്\nഇത് നോക്കൂ.', [('A', 'wide', 'ശ്യാമേ, കരാർ ഒപ്പിടുന്നതിന് മുൻപ് പരിശോധിക്കണം.'), ('V', 'V', 'ആര്യേ, തെറ്റായ വ്യവസ്ഥകൾ വലിയ ബാധ്യതയാകും.'), ('A', 'A', 'ഒഴിവാക്കേണ്ട കാര്യങ്ങൾ വ്യക്തമായി അറിയുക.'), ('V', 'wide', 'നിയമപരമായ വശങ്ങൾ പരിശോധിക്കുക.')],
 'ചെറിയൊരു അശ്രദ്ധ\nവലിയ നഷ്ടമാകും.', topics.CTAS['clause'][0], theme='tip',
 cap_ml='ബിസിനസ് കരാറുകളിൽ ഒപ്പിടും മുൻപ് പ്രധാനപ്പെട്ട ചില കാര്യങ്ങൾ പരിശോധിക്കേണ്ടതുണ്ട്. ചെറിയൊരു വാക്ക് പോലും വലിയ പ്രശ്നങ്ങൾക്ക് കാരണമാകാം. ഇത് ശ്രദ്ധിക്കുക. CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Before signing any business agreement, review the critical clauses carefully to avoid future disputes and financial liabilities.',
 cap_mg='Business kararukalil oppidum munpu pradhanappetta sila karyangal parishodikkendathundu. Cheryoru vaakku polum valiya prashnangalkku karanamakam. CLAUSE ennu comment cheyyoo.')

desk('clk012', 'dev_contract', 'A', 'സോഴ്സ് കോഡ് ആരാണ്?', [('W', 'wide', 'സത്യം പറ, സോഴ്സ് കോഡ് സിമിക്ക് കിട്ടുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പണം കൊടുത്താൽ അവൾക്ക് മാറ്റിക്കൊടുക്കണം.'), ('W', 'close', 'കരാറിൽ എഴുതിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('K', 'panel:docs', 'ഡെവലപ്പർമാർ പലപ്പോഴും സോഴ്സ് കോഡ് സ്വന്തമായി വെക്കും.'), ('K', 'panel:tick', 'പൂർണ്ണമായ പേയ്മെന്റ് നൽകിയാൽ കമ്പനിക്ക് കൈമാറണം.'), ('W', 'think:idea', 'ഇത് കരാറിൽ കൃത്യമായി ചേർക്കേണ്ടി വരുമല്ലേ?'), ('K', 'panel:approved', 'അതെ, നിർമ്മിക്കുമ്പോൾ തന്നെ ഐപി അവകാശങ്ങൾ എഴുതണം.'), ('K', 'panel:shield', 'അല്ലെങ്കിൽ ഭാവിയിൽ വലിയ തർക്കങ്ങൾക്ക് കാരണമാകും.'), ('W', 'gag:shake', 'ഞാൻ കൊടുത്ത പ്രോജക്ട് കരാറുകൾ ഒന്ന് നോക്കണം!'), ('K', 'react:laugh', 'മുൻകൂട്ടി കരാർ വ്യവസ്ഥകൾ പരിശോധിക്കുന്നത് നല്ലത്.'), ('W', 'close', 'ശരിയാണ്, ഇനി മുതൽ ശ്രദ്ധിക്കാം.')],
 'സോഴ്സ് കോഡ് ഉടമസ്ഥത\nകരാറിൽ വ്യക്തമാക്കുക.', topics.CTAS['clause'][0], example='സിമി', theme='faq', opener='laptop',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ അല്ലെങ്കിൽ ആപ്പ് നിർമ്മിച്ചു നൽകുമ്പോൾ സോഴ്സ് കോഡ് ആരുടെ കൈവശം ഇരിക്കണം എന്നത് പ്രധാനമാണ്. സിമിക്ക് ഉണ്ടായ അനുഭവം ഒഴിവാക്കാൻ കരാർ ശ്രദ്ധിക്കുക.',
 cap_en='When building software or apps, source code ownership must be clearly defined in the contract to avoid future disputes like Simi faced.',
 cap_mg='വ്യവസ്ഥകളെ കുറിച്ച് അറിയാൻ CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.')

