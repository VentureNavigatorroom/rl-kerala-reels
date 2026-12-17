# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd091', 'new_company_pg', 'B', 'office', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയുടെ\nഗേറ്റ്\u200cവേ KYC-ക്ക്\nഈ രേഖ നിർബന്ധം!', [('A', 'wide', 'രാഹുലേ, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയുടെ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ KYC അപേക്ഷ അയച്ചു.'), ('V', 'V', 'നേഹ, പഴയ രേഖകൾ മാത്രം കൊടുത്താൽ മതിയോ?'), ('A', 'A', '2026 മുതൽ MOA, AOA രേഖകൾ കൂടി ഗേറ്റ്\u200cവേകൾ ചോദിക്കുന്നുണ്ട്.'), ('V', 'wide', 'CIN, MOA, AOA കൂടാതെ ബോർഡ് പ്രമേയവും പത്ത് ശതമാനത്തിന് മുകളിൽ ഓഹരിയുള്ളവരുടെ രേഖകളും വേണം.')],
 'കമ്പനി ഗേറ്റ്\u200cവേയ്ക്ക്\nMOA, AOA നിർബന്ധം', topics.CTAS['pg'][0], theme='new',
 cap_ml='പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക് അപേക്ഷിക്കുമ്പോൾ CIN സർട്ടിഫിക്കറ്റിനൊപ്പം MOA, AOA രേഖകൾ നൽകേണ്ടതുണ്ട്. കൂടാതെ ഓഹരി ഉടമകളുടെ വിവരങ്ങളും ബോർഡ് പ്രമേയവും ആവശ്യമാണ്. നിങ്ങളുടെ കമ്പനിയുടെ ഫയലുകൾ തയ്യാറാണോ?',
 cap_en='Private Limited companies applying for a payment gateway need incorporation records like CIN, MOA, and AOA. Board resolutions and owner declarations are also required. Are your company documents ready?',
 cap_mg='Puthiya private limited company-kal payment gateway-kk shapeshikumbozh CIN certificate-noppam MOA, AOA rekhakal nalkendathund. Koodathe ohari udamakalude vivarangalum board resolution-um aavasyamand. Ningalude company-yude files thakaraano?')

duo('pgd092', 'service_pro_pg', 'A', 'library', 'പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ\nപോളിസി പേജുകൾ\nഇപ്പോൾ വേണമെന്നുണ്ടോ?', [('A', 'wide', 'അനൂപേ, സേവനങ്ങൾ വിൽക്കാൻ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷിക്കുകയാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, വെബ്\u200cസൈറ്റിൽ പോളിസി പേജുകൾ ഇല്ലാത്തത് പ്രശ്നമാകുമോ?'), ('A', 'A', 'ചില പ്രധാന ഗേറ്റ്\u200cവേകളിൽ അപേക്ഷിക്കുമ്പോൾ തന്നെ പോളിസി പേജ് നിർബന്ധമില്ല.'), ('V', 'wide', 'പക്ഷേ വെബ്\u200cസൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് വിവരങ്ങൾ അപേക്ഷയിൽ നൽകേണ്ടി വരും.')],
 'വെബ്\u200cസൈറ്റ് വിവരങ്ങൾ\nകൃത്യമായി നൽകാം', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ സമർപ്പിക്കുമ്പോൾ ചില സേവനദാതാക്കൾക്ക് പോളിസി പേജുകൾ തുടക്കത്തിൽ തന്നെ നിർബന്ധമില്ല. എന്നാൽ വെബ്\u200cസൈറ്റിന്റെയോ ആപ്പിന്റെയോ പൂർണ്ണ വിവരങ്ങൾ നൽകേണ്ടതുണ്ട്. നിങ്ങളുടെ ആപ്പ് വിവരങ്ങൾ വ്യക്തമാണോ?',
 cap_en='Some major payment gateways no longer require website policy pages during initial onboarding. However, app or website details are still requested. Are your platform details clear?',
 cap_mg='Payment gateway shapesha samarpikkumbozhum chila sevanadathakkalkk policy pages thudakkathil thanne nirbandhamilla. Ennal website-inteyo app-inteyo poorna vivarangal nalkendathund. Ningalude app vivarangal vyakthamano?')
