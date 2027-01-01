# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd157', 'dev_for_equity', 'B', 'office', 'ഷെയർ കൊടുത്തു കമ്പനി പൊളിയരുത്', [('A', 'wide', 'രാഹുലേ, പണിക്ക് പകരം ഷെയർ കൊടുക്കുമ്പോൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'നേഹ, പുറത്തുനിന്നുള്ള ഏജൻസിക്ക് ഇത് കൊടുക്കാമോ?'), ('A', 'A', 'ഇത് ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമാണ്.'), ('V', 'wide', 'നിയമപരമായി വലിയ വ്യവസ്ഥകൾ പാലിക്കണം.')],
 'കൃത്യമായ വഴി നോക്കുക.\nനിയമം അറിഞ്ഞു ചെയ്യുക.', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='കമ്പനിയിൽ ഷെയർ നൽകും മുൻപ് നിയമങ്ങൾ അറിയുക. പുറത്തുനിന്നുള്ള ഏജൻസികൾക്ക് ഇത് ബാധകമല്ല. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Know the rules before giving shares for work. Not for outside agencies. What doubts do you have on this?',
 cap_mg='Share kodukumbol niyamangal ariyuka. Purathuninnulla agencykkalla. Ningalude doubt enthanu?')

duo('swd158', 'agency_equity', 'B', 'library', 'വെണ്ടർക്ക് എന്തിന് ഷെയർ കൊടുക്കണം?', [('A', 'wide', 'അനൂപേ, ജോലി ചെയ്തതിന് പണത്തിന് പകരം ഷെയർ ചോദിക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് പിന്നീട് വലിയ പ്രശ്നമാകാറില്ലേ?'), ('A', 'A', 'ഇങ്ങനെ നൽകുന്നത് കമ്പനിക്ക് വലിയ ബാധ്യതയാകാം.'), ('V', 'wide', 'പണമായോ കരാർ അടിസ്ഥാനത്തിലോ നൽകുന്നതാണ് നല്ലത്.')],
 'തെറ്റായ വഴി ഒഴിവാക്കുക.\nകമ്പനി സുരക്ഷിതമാക്കുക.', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='വെണ്ടർമാർക്ക് ഷെയർ നൽകുന്നത് വലിയ ബാധ്യതയാകാം. കൃത്യമായ കരാറുകൾ ഉണ്ടാക്കുക. ഈ വിഷയം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Giving shares to vendors can be risky. Make proper agreements. Send this to someone who needs to see it.',
 cap_mg='Vendorukk share kodukunnathu risky anu. Sariyaaya agreements vekkuka. Ithu mattullavarkku ayachu kodukkuka.')

duo('swd160', 'tech_cofounder', 'A', 'gym', 'കോഡ് അവന്റെ കയ്യിലാണോ?', [('A', 'wide', 'ജസ്റ്റിനേ, ആപ്പും കോഡും ഡെവലപ്പറുടെ പേരിൽ ആണോ?'), ('V', 'V', 'റിയാ, ഇത് കമ്പനിയുടെ പേരിൽ അല്ലേ വേണ്ടത്?'), ('A', 'A', 'എല്ലാം കമ്പനിയുടെ പേരിൽ രജിസ്റ്റർ ചെയ്യണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ പിന്നീട് വലിയ പണിയാകും.')],
 'ഉടമസ്ഥത കമ്പനിക്ക് വേണം.\nതുടക്കത്തിൽ തന്നെ\nശ്രദ്ധിക്കുക.', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='കോഡും അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ തന്നെ ആയിരിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Code and accounts must be in the company name. What are your doubts on this?',
 cap_mg='Codeum accountsum company nameil thanne irikkanam. Ningalude doubt enthanu?')

duo('swd161', 'left_halfway', 'A', 'metro', 'പാതിവഴിയിൽ പോയാൽ ഷെയർ കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, പകുതിയിൽ ജോലി നിർത്തി പോകുന്നവർക്ക് ഷെയർ കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് കൃത്യമായ നിയമമില്ലേ?'), ('A', 'A', 'വെസ്റ്റിംഗ് ക്ലിഫ് വ്യവസ്ഥകൾ വെക്കണം.'), ('V', 'wide', 'ജോലി ചെയ്ത കാലയളവ് നോക്കി മാത്രം നൽകുക.')],
 'കൃത്യമായ കരാർ വേണം.\nനഷ്ടം ഒഴിവാക്കാം.', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='പകുതി വഴിയിൽ പോകുന്നവർക്കായി വെസ്റ്റിംഗ് വ്യവസ്ഥകൾ വെക്കുക. ഈ വിവരം ബിസിനസ് ചെയ്യുന്നവർക്ക് അയക്കൂ.',
 cap_en='Keep vesting rules for those who leave halfway. Send this to business founders.',
 cap_mg='Pathivazhiyil pokunnavarkkayi vesting rules vekkuka. Ithu business cheyyunnavarkku ayachu kodukkuka.')

duo('swd162', 'dev_for_equity', 'B', 'hospital', 'നികുതിയും നിയമങ്ങളും അറിയാതെ ഷെയർ\nനൽകരുത്', [('A', 'wide', 'ജോസഫേ, ഷെയർ വാങ്ങുന്നവർക്ക് നികുതി ബാധകമാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഇക്കാര്യം പലരും ശ്രദ്ധിക്കാറില്ല.'), ('A', 'A', 'ഫെമ നിയമങ്ങളും ഇവിടെ ബാധകമാണ്.'), ('V', 'wide', 'എല്ലാ നിയമങ്ങളും അറിഞ്ഞു മാത്രം ചെയ്യുക.')],
 'നിയമങ്ങൾ പാലിക്കുക.\nപ്രശ്നങ്ങൾ ഒഴിവാക്കുക.', topics.CTAS['sweat'][0], theme='new',
 cap_ml='ഷെയർ കൈമാറുമ്പോൾ നികുതിയും ചട്ടങ്ങളും അറിഞ്ഞിരിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Know tax and rules while transferring shares. What is your doubt on this?',
 cap_mg='Share കൈമാറുമ്പോൾ taxum rulesum arinjirikkanam. Ningalude doubt enthanu?')
