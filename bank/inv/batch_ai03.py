# inv: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd070', 'founder_raising', 'B', 'office', 'പാർട്ണർഷിപ്പ് കമ്പനിയിൽ\nഇൻവെസ്റ്റർ ഓഹരി ചോദിച്ചാൽ?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ വന്നിട്ടുണ്ട്. പാർട്ണർഷിപ്പിൽ ഷെയർ കൊടുക്കാമോ?'), ('V', 'V', 'നേഹ, ഇല്ല. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഷെയർ നൽകാൻ കഴിയൂ.'), ('A', 'A', 'അപ്പോൾ പാർട്ണർഷിപ്പോ LLP യോ ആണെങ്കിലോ?'), ('V', 'wide', 'അവ പ്രൈവറ്റ് ലിമിറ്റഡ് ആയി മാറ്റിയ ശേഷമേ ഓഹരി നൽകാനാകൂ.')],
 'ഇക്വിറ്റി വേണമെങ്കിൽ\nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണം', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാർക്ക് ഓഹരി നൽകാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തന്നെ വേണം. പാർട്ണർഷിപ്പ് അല്ലെങ്കിൽ LLP ആണെങ്കിൽ ആദ്യം കമ്പനിയായി മാറ്റണം. നിയമപരമായ നടപടികൾ കൃത്യമായി പാലിക്കുക. നിങ്ങളുടെ ബിസിനസ് ഘടന ശരിയാണോ?',
 cap_en='Only a Private Limited Company can issue equity shares to investors. Partnerships and LLPs cannot issue shares without converting first. Are you structured correctly for fundraising?',
 cap_mg='Investor markku equity nalkaan Private Limited company thanne venam. Partnership allenkil LLP aanenkil aadyam company aayi maattanam. Ningalude business structure sariyaano?')

duo('vd071', 'founder_raising', 'B', 'rooftop', 'ടേം ഷീറ്റ് ഒപ്പുവെച്ചാൽ\nനിയമപരമായി ബാധ്യതയുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ടേം ഷീറ്റ് ഒപ്പിട്ടു. ഇനി അവർ പണം നിർബന്ധമായും തരുമോ?'), ('V', 'V', 'ആര്യേ, ഇല്ല. ടേം ഷീറ്റുകൾ ഭൂരിഭാഗവും നിയമപരമായി നിർബന്ധമില്ലാത്തവയാണ്.'), ('A', 'A', 'അപ്പോൾ ഒപ്പുവെച്ചതിൽ ഒരു കാര്യവുമില്ലേ?'), ('V', 'wide', 'രഹസ്യസ്വഭാവവും മറ്റു കമ്പനികളുമായി സംസാരിക്കാത്ത നിബന്ധനയും ബാധകമാണ്.')],
 'ടേം ഷീറ്റ് വ്യവസ്ഥകൾ\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ടേം ഷീറ്റിലെ ഭൂരിഭാഗം നിബന്ധനകളും നിർബന്ധമില്ലാത്തവയാണ്. എന്നാൽ രഹസ്യസ്വഭാവവും എക്സ്ക്ലൂസിവിറ്റിയും ഒപ്പിട്ട നിമിഷം മുതൽ ബാധകമാണ്. കരാറുകൾ ശ്രദ്ധിച്ച് വായിക്കുക. നിങ്ങളുടെ ടേം ഷീറ്റ് പരിശോധിച്ചോ?',
 cap_en='Most terms in a term sheet are non-binding. However, confidentiality and exclusivity clauses bind both parties upon signing. Have you reviewed your term sheet thoroughly?',
 cap_mg='Term sheet ile bhooribhagam niyamangalum non-binding aanu. Pakshe confidentiality, exclusivity niyamangal baadhakam aanu. Ningalude term sheet paripodichitto?')

duo('vd072', 'angel', 'B', 'library', 'ഇൻവെസ്റ്റർ കരാറുകളുടെ\nകൃത്യമായ ക്രമം അറിയാമോ?', [('A', 'wide', 'അനൂപേ, ഇൻവെസ്റ്റർ പണം തരുമ്പോൾ എന്തൊക്കെ പേപ്പറുകളാണ് ഒപ്പിടേണ്ടത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യം ടേം ഷീറ്റ്, പിന്നെ SSA, ഒടുവിൽ SHA തയ്യാറാക്കണം.'), ('A', 'A', 'SSA യും SHA യും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'പണം നൽകുന്ന കരാറാണ് SSA. ഓഹരി അവകാശങ്ങളുടെ കരാറാണ് SHA.')],
 'കരാറുകൾ കൃത്യമായ\nക്രമത്തിൽ ചെയ്യുക', topics.CTAS['inv'][1], theme='new',
 cap_ml='നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ പ്രക്രിയകൾ ക്രമമായി ചെയ്യണം. ആദ്യം ടേം ഷീറ്റ്, തുടർന്ന് Share Subscription Agreement (SSA), ഒടുവിൽ Shareholders Agreement (SHA). ഈ നടപടികൾ അറിയാമോ?',
 cap_en='standard deal flow involves Term Sheet followed by Share Subscription Agreement (SSA) and Shareholders Agreement (SHA). Do you know the right legal steps for investment?',
 cap_mg='Investment edukkumbol aadyam Term Sheet, pinne SSA, thodarnnu SHA ennathaanu niyama kramam. Ee kaaryangal ningalkku ariyaamo?')

duo('vd074', 'founder_raising', 'A', 'home', 'ബാങ്ക് അക്കൗണ്ടിൽ വന്ന\nപണം ഉടൻ ചെലവാക്കാമോ?', [('A', 'wide', 'അരുണേ, ഇൻവെസ്റ്ററുടെ പണം അക്കൗണ്ടിൽ വന്നു. ഉടൻ ചെലവഴിക്കാമോ?'), ('V', 'V', 'സ്നേഹേ, പാടില്ല. ഓഹരി നൽകി PAS-3 ഫോം ഫയൽ ചെയ്യുന്നതുവരെ ഉപയോഗിക്കരുത്.'), ('A', 'A', 'പണം വന്ന് എത്ര ദിവസത്തിനകം ഓഹരി നൽകണം?'), ('V', 'wide', '60 ദിവസത്തിനകം ഓഹരി നൽകണം. ഇല്ലെങ്കിൽ 15 ദിവസത്തിനകം തിരിച്ചുകൊടുക്കണം.')],
 'PAS-3 ഫയൽ ചെയ്ത്\nപണം ഉപയോഗിക്കൂ', topics.CTAS['inv'][0], theme='faq',
 cap_ml='പ്രൈവറ്റ് പ്ലേസ്മെന്റ് വഴി പണം ലഭിച്ചാൽ ഓഹരി നൽകി PAS-3 ഫയൽ ചെയ്യുന്നതുവരെ അത് ഉപയോഗിക്കരുത്. 60 ദിവസത്തിനകം ഓഹരി നൽകിയില്ലെങ്കിൽ തുക തിരികെ നൽകണം. ഈ നിയമങ്ങൾ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Money received from private placement cannot be used until shares are allotted and Form PAS-3 is filed. Allotment must happen within 60 days. Are you compliant with MCA rules?',
 cap_mg='Private placement vazhi vanna panam PAS-3 file cheyyunnathu vare upayogikkaruthu. 60 divasathineakam shares nalkanam. Ee kaaryam ariyaamo?')

duo('vd075', 'nri_investor', 'B', 'beach', 'ഗൾഫിൽ നിന്ന് നിക്ഷേപം\nഅക്കൗണ്ടിൽ വന്നാൽ എന്ത് ചെയ്യണം?', [('A', 'wide', 'നിഖിലേ, ദുബായിലുള്ള സുഹൃത്ത് നിക്ഷേപം തന്നു. ഇനി എന്താണ് ചെയ്യേണ്ടത്?'), ('V', 'V', 'ദിവ്യേ, മടക്കിക്കൊണ്ടുപോകുന്ന അടിസ്ഥാനത്തിലാണെങ്കിൽ FC-GPR ഫോം നൽകണം.'), ('A', 'A', 'എത്ര ദിവസത്തിനുള്ളിൽ റിപ്പോർട്ട് ചെയ്യണം?'), ('V', 'wide', 'ഓഹരി നൽകി 30 ദിവസത്തിനകം RBI യിൽ റിപ്പോർട്ട് സമർപ്പിക്കണം.')],
 'വിദേശ നിക്ഷേപം\nRBI യെ അറിയിക്കൂ', topics.CTAS['inv'][0], theme='new',
 cap_ml='ഗൾഫിൽ നിന്നോ വിദേശത്തു നിന്നോ ഉള്ള മടക്കിക്കൊണ്ടുപോകാവുന്ന നിക്ഷേപങ്ങൾക്ക് മൂല്യനിർണ്ണയ റിപ്പോർട്ടും FC-GPR ഫയലിംഗും നിർബന്ധമാണ്. 30 ദിവസത്തെ സമയം മറക്കരുത്. നിങ്ങളുടെ വിദേശ നിക്ഷേപങ്ങൾ കൃത്യമാണോ?',
 cap_en='Foreign or NRI investments on a repatriation basis require a valuation report and FC-GPR filing with RBI within 30 days of allotment. Is your foreign funding fully compliant?',
 cap_mg='Foreign allenkil NRI investment vannaal 30 divasathineakam RBI yude FC-GPR form file cheyyanam. Ningalude foreign funding niyamavidheyamaano?')

duo('vt076', 'family_money', 'B', 'gym', '3 കാര്യം:\nബന്ധുക്കളുടെ നിക്ഷേപം വാങ്ങുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ബന്ധുക്കളിൽ നിന്ന് വാങ്ങുന്ന പണത്തിനും കരാറുകൾ വേണമെന്നുണ്ടോ?'), ('V', 'V', 'റിയാ, അതെ, സാധാരണ നിക്ഷേപം പോലെ ഓഹരിയും കരാറുകളും നിർബന്ധമാണ്.'), ('A', 'A', 'ചെക്ക് വഴി തന്നാൽ പോരേ?'), ('V', 'wide', 'പോരാ, ബാങ്ക് അക്കൗണ്ട് വഴി വാങ്ങി കൃത്യമായ ഫോമുകൾ ഫയൽ ചെയ്യണം.')],
 'കുടുംബത്തിന്റെ പണത്തിനും\nനിയമം ബാധകമാണ്', topics.CTAS['inv'][0], theme='tip',
 cap_ml='സുഹൃത്തുക്കളിൽ നിന്നോ ബന്ധുക്കളിൽ നിന്നോ പണം വാങ്ങുമ്പോഴും അത് നിയമപരമായ നിക്ഷേപമാണ്. ഓഹരി നൽകലും കരാറുകളും ഫയലിംഗുകളും ഇതിനും ബാധകമാണ്. നിങ്ങളുടെ ഫണ്ടിംഗ് രേഖകൾ സുരക്ഷിതമാണോ?',
 cap_en='Money taken from friends and family is still a formal investment. Proper share allotment, agreements, and MCA filings are required. Are your internal investments documented?',
 cap_mg='Friends and family tharuva panavum niyamaparamaaya investment aanu. Shares, agreements, MCA filings ellam ithinum venam. Ningalude documents okke ready aano?')
