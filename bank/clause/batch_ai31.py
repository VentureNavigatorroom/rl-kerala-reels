# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld168', 'late_payment', 'A', 'library', 'പണം നൽകാൻ വൈകിയാൽ\nഅധിക തുക കിട്ടുമോ?', [('A', 'wide', 'അനൂപേ, നാല് മാസമായി പണം കിട്ടിയില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, കരാറിൽ തീയതി ഇല്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'ചെറുകിട സപ്ലയർമാർക്ക് നിശ്ചിത ദിവസത്തിനകം പണം നൽകണം.'), ('V', 'wide', 'കരാറിൽ കൃത്യമായ തീയതിയും വ്യവസ്ഥകളും ചേർക്കുക.')],
 'വൈകുന്ന പണത്തിന്\nനിയമമുണ്ട്.', topics.CTAS['clause'][1], theme='crm',
 cap_ml='ചെറുകിട ബിസിനസുകൾക്ക് പണം നൽകേണ്ട സമയപരിധിയെക്കുറിച്ച് അറിയാമോ? കരാറുകളിൽ കൃത്യമായ തീയതികളും വ്യവസ്ഥകളും ഉൾപ്പെടുത്തുക. കൂടുതൽ വിവരങ്ങൾക്ക് REDFLAG എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn about payment timelines and supplier protection rules for small businesses. Always include clear dates in your agreements. Comment REDFLAG to get more details.',
 cap_mg='ബിസിനസ് കരാറുകളിൽ പണം നൽകേണ്ട തീയതി കൃത്യമായി എഴുതണം. REDFLAG എന്ന് കമന്റ് ചെയ്യൂ.')

desk('clk020', 'dev_contract', 'A', 'സോഴ്സ് കോഡ് ആരുടെ കൈയിൽ?', [('W', 'wide', 'സോഫ്റ്റ്വെയർ കരാറിൽ സോഴ്സ് കോഡ് ആരുടെ കൈയിലാണ്, ഞാൻ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ രശ്മി ചെയ്തതുപോലെ പണം നൽകുമ്പോൾ കോഡ് നിന്റെ പേരിൽ ആക്കണം.'), ('W', 'close', 'കരാറിൽ സോഴ്സ് കോഡിനെക്കുറിച്ച് എഴുതിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('K', 'panel:docs', 'ഡെവലപ്പർ അല്ലെങ്കിൽ വെണ്ടർ കോഡിന്റെ അവകാശം കൈവശം വെക്കാൻ സാധ്യതയുണ്ട്.'), ('K', 'panel:tick', 'പൂർണ്ണമായ തുക നൽകിക്കഴിഞ്ഞാൽ സോഴ്സ് കോഡും ഐപിയും കമ്പനിക്ക് മാറ്റണം.'), ('W', 'think:idea', 'എല്ലാ കരാറിലും ഇത് കൃത്യമായി എഴുതി ചേർക്കേണ്ടതുണ്ടോ?'), ('K', 'panel:signature', 'ഡെലിവറി സമയത്ത് കോഡിന്റെ അവകാശം എഴുതി വാങ്ങാൻ മറക്കരുത്.'), ('K', 'panel:shield', 'ബിസിനസ് സുരക്ഷിതമാക്കാൻ ഈ നിയമങ്ങൾ അറിഞ്ഞിരിക്കണം.'), ('W', 'gag:shake', 'ഇത് വലിയൊരു പാഠമാണല്ലോ.'), ('K', 'react:laugh', 'അതെ, ഓരോ കാര്യവും കരാറിൽ കൃത്യമായി പറയുക.')],
 'സോഴ്സ് കോഡ് പ്രധാനം\nഅവകാശം എഴുതുക', topics.CTAS['clause'][1], example='രശ്മി', theme='faq', opener='laptop',
 cap_ml='സോഫ്റ്റ്വെയർ ഡെവലപ്മെന്റ് കരാറുകളിൽ സോഴ്സ് കോഡ് ആരുടെ കൈവശം ആയിരിക്കണം എന്ന് അറിയാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Know who owns the source code in software development contracts.',
 cap_mg='REDFLAG')

