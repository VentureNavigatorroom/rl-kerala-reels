# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd219', 'founder_raising', 'A', 'office', 'പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിൽ\nഇക്വിറ്റി നിക്ഷേപം എടുക്കാമോ?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ കടയിലേക്ക് പുതിയ ആൾക്ക് ഷെയർ കൊടുക്കാം.'), ('V', 'V', 'നേഹ, പാർട്ണർഷിപ്പ് അല്ലേ, കൊടുക്കാമല്ലോ?'), ('A', 'A', 'ഇല്ല, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി നിക്ഷേപം എടുക്കാൻ പറ്റൂ.'), ('V', 'wide', 'അപ്പോൾ ആദ്യം കമ്പനി രജിസ്റ്റർ ചെയ്യണം.')],
 'ഇക്വിറ്റി നിക്ഷേപത്തിന്\nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണം', topics.CTAS['inv'][0], theme='crm',
 cap_ml='പാർട്ണർഷിപ്പ് സ്ഥാപനങ്ങളിൽ ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ പറ്റില്ലെന്ന് അറിയാമോ? പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തന്നെ വേണം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Did you know partnership firms cannot accept equity investment? You need a private limited company for that. Comment your questions below.',
 cap_mg='Partnership firm-il equity nishedham swikarikkan pattummo? Private limited company venam. Ningalude sanchayangal comment cheyyoo.')

duo('vt223', 'cofounder_split', 'B', 'metro', '3 കാര്യം:\nഷെയർ ട്രാൻസ്ഫർ നിയന്ത്രിക്കാം.', [('A', 'wide', 'കിരണേ, ആർക്കും ഷെയർ കൊടുക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, പാർട്ണർമാർ തമ്മിൽ പ്രശ്നമായാലോ?'), ('A', 'A', 'ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ വ്യവസ്ഥകൾ എഴുതണം.'), ('V', 'wide', 'കൃത്യമായ കരാറുകൾ ഉണ്ടാവുക.')],
 'കരാറുകൾ വഴി\nനിയന്ത്രണം ഉറപ്പാക്കാം', topics.CTAS['inv'][0], theme='tip',
 cap_ml='ഷെയർ കൈമാറ്റങ്ങളും മറ്റ് നിബന്ധനകളും കമ്പനിയുടെ രേഖകളിൽ വ്യക്തമായി ഉൾപ്പെടുത്തണം. ഈ ടിപ്സ് ഉപകാരപ്രദമാകും.',
 cap_en='Share transfers and other conditions must be clearly included in company documents. These tips will be useful.',
 cap_mg='Share kaimattangalum matta nibandhanakalum company-ude rekhakalil vyakthamayi ulppaduthanam. Ee tips upakarapradamakum.')

duo('vd224', 'founder_raising', 'A', 'hospital', 'ടേം ഷീറ്റിലെ വ്യവസ്ഥകൾ\nഎല്ലാം ബാധകമാണോ?', [('A', 'wide', 'ജോസഫേ, ഒപ്പിട്ട ടേം ഷീറ്റിലെ എല്ലാ കാര്യങ്ങളും കമ്പനിക്ക് ബാധകമാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഒപ്പിട്ടതല്ലേ, എല്ലാം ബാധകമല്ലേ?'), ('A', 'A', 'രഹസ്യസ്വഭാവവും എക്സ്ക്ലൂസിവിറ്റിയും മാത്രമാണ് സാധാരണയായി ബാധകമാകുന്നത്.'), ('V', 'wide', 'ബാക്കി കാര്യങ്ങൾക്ക് കരാർ വേണം.')],
 'ടേം ഷീറ്റ് വ്യവസ്ഥകൾ\nശ്രദ്ധിച്ച് വായിക്കുക', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ടേം ഷീറ്റിലെ എല്ലാ നിബന്ധനകളും തുടക്കത്തിൽ തന്നെ ബാധകമാകണമെന്നില്ല. വിശദമായ നിയമവശങ്ങൾ മനസിലാക്കുക.',
 cap_en='Not all terms in a term sheet are binding initially. Understand the detailed legal aspects.',
 cap_mg='Term sheet-ile ella nibandhanakalum thudakkathil thanne badhakamakenamennilla. Vistaharamaaya niyamavashangal manassilakkuka.')
