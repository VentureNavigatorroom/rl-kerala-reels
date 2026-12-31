# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd223', 'pre_round', 'A', 'office', 'ആര്ക്ക് എത്ര ഷെയർ ഉണ്ട് എന്ന്\nഅറിയാമോ?', [('A', 'wide', 'രാഹുലേ, ആർക്ക് എത്ര ഓഹരി ഉണ്ടെന്ന് കാപ് ടേബിളിൽ കാണാം.'), ('V', 'V', 'നേഹ, അതൊരു സിമ്പിൾ പട്ടികയല്ലേ?'), ('A', 'A', 'അല്ല, സ്ഥാപകരും നിക്ഷേപകരും ഇഎസ്ഒപി പൂളും അതിലുണ്ട്.'), ('V', 'wide', 'ഓരോ റൗണ്ടിനുശേഷവും ഈ കണക്കുകൾ മാറിക്കൊണ്ടിരിക്കും.')],
 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുക\nഓഹരി വിവരങ്ങൾ അറിയുക', topics.CTAS['cap'][0], theme='faq',
 cap_ml='കമ്പനിയുടെ ഓഹരി വിവരങ്ങൾ എങ്ങനെ സൂക്ഷിക്കണം എന്ന് നോക്കൂ. വിവരങ്ങൾ കൃത്യമായി അറിയാൻ ക്യാപ് ടേബിൾ സഹായിക്കും. ഈ വിഷയം കൂടുതൽ അറിയാൻ ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how to maintain company share records properly. A clear cap table helps keep track of ownership. Comment CAPTABLE to know more about this topic.',
 cap_mg='Kampaniyude ohari vivarangal engane sookshikkanam ennu nokkoo. Vivarangal krithyamayi ariyian cap table sahajikkum. Ee vishayam kooduthal ariyian CAPTABLE ennu comment cheyoo.')

duo('ctd228', 'pre_round', 'B', 'home', 'PAS-3 ഫയൽ ചെയ്യാൻ മറന്നുപോയോ?', [('A', 'wide', 'അരുണേ, ഓഹരികൾ നൽകിയ ശേഷം ആർഒസി ഓഫീസിൽ അറിയിക്കണം.'), ('V', 'V', 'സ്നേഹേ, ഫോം സമർപ്പിക്കാൻ വൈകിയാൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'അളവ് സംബന്ധിച്ച റിട്ടേൺ കൃത്യസമയത്ത് നൽകേണ്ടതാണ്.'), ('V', 'wide', 'ഇത് ചെയ്യാതിരുന്നാൽ പിന്നീട് വലിയ പ്രശ്നമാകും.')],
 'കൃത്യസമയത്ത് ഫയൽ ചെയ്യുക\nരേഖകൾ സൂക്ഷിക്കുക', topics.CTAS['cap'][1], theme='crm',
 cap_ml='ഓഹരികൾ നൽകിയ ശേഷമുള്ള ഫയലിംഗുകളെക്കുറിച്ച് അറിയുക. നിയമപരമായ നടപടികൾ കൃത്യമായി പാലിക്കുക. ഷെയർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn about the filings required after issuing shares. Follow legal procedures on time. Comment SHARES.',
 cap_mg='Oharikal nalkiya seshamulla filingukalekkuchurichu ariyuka. Niyamaparamaaya nadapadikal krithyamayi palikkuka. SHARES ennu comment cheyoo.')
