# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pgd054', 'online_seller_pg', 'B', 'office', 'ഓൺലൈൻ പണം വരാൻ കെവൈസി നിർബന്ധം', [('A', 'wide', 'രാഹുലേ, വെബ്സൈറ്റിൽ ഓർഡർ വന്നു, പക്ഷെ പണം അക്കൗണ്ടിൽ കയറിയില്ല.'), ('V', 'V', 'നേഹ, ഗേറ്റ്\u200cവേ ആക്ടീവ് ആക്കാൻ എന്താണ് പ്രശ്നം?'), ('A', 'A', 'എല്ലാ ഓൺലൈൻ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേയ്ക്കും കെവൈസി നിർബന്ധമാണ്.'), ('V', 'wide', 'റിസർവ് ബാങ്ക് നിയമപ്രകാരം ബിസിനസ് കെവൈസി കഴിഞ്ഞേ പണം കിട്ടു.')],
 'കെവൈസി പൂർത്തിയാക്കൂ,\nപണം എളുപ്പത്തിൽ നേടൂ', topics.CTAS['pg'][0], theme='crm',
 cap_ml='ഓൺലൈൻ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേയിൽ പണം കുടുങ്ങി കിടക്കുന്നുണ്ടോ? ആർബിഐ നിയമപ്രകാരം കെവൈസി പൂർത്തിയാക്കിയാൽ മാത്രമേ തുക അക്കൗണ്ടിൽ എത്തൂ. ഈ വിവരങ്ങൾ നിങ്ങളുടെ ബിസിനസ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Are your online payments stuck in the gateway? According to RBI rules, KYC is mandatory before funds can be settled to your account. Send this to your business friends who need to know this.',
 cap_mg='Online payment gateway-il panam edukkaan patunnillenkil, RBI rules anusarichu KYC cheyyendi varum. ee vivaram ningalude business friends-inu send cheyyu.')

duo('pgd055', 'proprietor_pg', 'B', 'home', 'കടയുടെ രേഖകൾ ഗേറ്റ്\u200cവേയിൽ കൊടുത്തു', [('A', 'wide', 'അരുണേ, പ്രൊപ്രൈറ്റർ ബിസിനസ് ആണെങ്കിലും ഗേറ്റ്\u200cവേ ചോദിക്കുന്നത് പല രേഖകളാണ്.'), ('V', 'V', 'സ്നേഹേ, ഏതൊക്കെ പേപ്പറുകൾ വേണം?'), ('A', 'A', 'ഐഡന്റിറ്റി പ്രൂഫ്, അഡ്രസ് പ്രൂഫ്, ബിസിനസ് പ്രൂഫ്, ബാങ്ക് വിവരങ്ങൾ.'), ('V', 'wide', 'ഇത്രയും കൃത്യമായാൽ അപേക്ഷ പെട്ടെന്ന് തീരും.')],
 'ശരിയായ രേഖകൾ നൽകിയാൽ\nഅപേക്ഷ വേഗത്തിൽ തീരും', topics.CTAS['pg'][1], theme='faq',
 cap_ml='ഒറ്റയാൾ ബിസിനസ് നടത്തുമ്പോൾ പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക് ഏതൊക്കെ രേഖകളാണ് വേണ്ടത് എന്ന് അറിയാമോ? ഐഡന്റിറ്റി പ്രൂഫും ബാങ്ക് വിവരങ്ങളും കൃത്യമായി നൽകുക. കൂടുതൽ വിവരങ്ങൾക്ക് പേയ്മെന്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know what documents a payment gateway asks for a single owner business? Provide identity proof and bank details correctly. Comment PAYMENT for more details.',
 cap_mg='Single owner business-inu payment gateway-il entokke documents aanu vendathu ennariyamo? identity proofum bank detailsum sariyayi kodukkuka. kooduthal vivarangalkku PAYMENT enn comment cheyyu.')

duo('pgd056', 'new_company_pg', 'B', 'library', 'കമ്പനി തുടങ്ങി, ഗേറ്റ്\u200cവേ കിട്ടിയില്ല', [('A', 'wide', 'അനൂപേ, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയുടെ ഗേറ്റ്\u200cവേ അപേക്ഷ പെട്ടെന്ന് തടഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത്രയും പുതിയ കമ്പനിക്ക് എന്താണ് തടസ്സം?'), ('A', 'A', 'പാൻ, ഇൻകോർപ്പറേഷൻ രേഖ, എംഒഎ, എഒഎ എന്നിവ വേണം.'), ('V', 'wide', 'ബോർഡ് റെസല്യൂഷനും ഉടമകളുടെ വിവരങ്ങളും നിർബന്ധമാണ്.')],
 'കമ്പനി രേഖകൾ എല്ലാം\nഒരുപോെൽ സൂക്ഷിക്കുക', topics.CTAS['pg'][0], theme='new',
 cap_ml='പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ എന്തൊക്കെ രേഖകൾ വേണം? എംഒഎ, എഒഎ മുതൽ ബോർഡ് റെസല്യൂഷൻ വരെ കൃത്യമായി നൽകേണ്ടതുണ്ട്. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='What documents are needed to get a payment gateway for a new private limited company? From MOA and AOA to board resolution, everything must be precise. Ask your doubts below.',
 cap_mg='Puthiya private limited company-kku payment gateway edukaan entokke documents venam? MOA, AOA muthal board resolution vare sariyayi kodukkanam. ningalude doubts thazhe chodikkuka.')

duo('pgd057', 'service_pro_pg', 'B', 'rooftop', 'പേരിലെ ചെറിയ മാറ്റം പ്രശ്നമായി', [('A', 'wide', 'ശ്യാമേ, ബാങ്ക് അക്കൗണ്ടിലെ പേരും പാനിലെ പേരും തമ്മിൽ ചെറിയ വ്യത്യാസമുണ്ട്.'), ('V', 'V', 'ആര്യേ, അത് ഗേറ്റ്\u200cവേ അപേക്ഷയെ ബാധിക്കുമോ?'), ('A', 'A', 'പാനും ബാങ്കും രജിസ്ട്രേഷനും ഒരേ പേരിൽ ആയിരിക്കണം.'), ('V', 'wide', 'പേരിൽ വ്യത്യാസം വന്നാൽ അപേക്ഷ വൈകും അല്ലെങ്കിൽ തള്ളും.')],
 'പേരിലെ ചെറിയ വ്യത്യാസം\nഅപേക്ഷയെ തടസ്സപ്പെടുത്തും', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പാൻ കാർഡിലെയും ബാങ്ക് അക്കൗണ്ടിലെയും ബിസിനസ് രജിസ്ട്രേഷനിലെയും പേരുകൾ ഒരേപോലെ ആയിരിക്കണം. ചെറിയ അക്ഷരത്തെറ്റുകൾ പോലും ഗേറ്റ്\u200cവേ അപേക്ഷ തള്ളാൻ കാരണമാകും. കൂടുതൽ അറിയാൻ പേയ്മെന്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Names on your PAN card, bank account, and business registration must match exactly. Even minor spelling differences can cause rejection. Comment PAYMENT to know more.',
 cap_mg='PAN card-ileyum bank account-ileyum business registration-ileyum perukal orupole ayirikkanam. cheriya spelling thettukal polum gateway application thallan karanamakum. kooduthal ariyan PAYMENT enn comment cheyyu.')

duo('pgd059', 'online_seller_pg', 'B', 'classroom', 'സെറ്റിൽമെന്റ് അക്കൗണ്ട് വേറെ പേരിൽ', [('A', 'wide', 'ആദർശേ, ബിസിനസ് മറ്റൊരു പേരിൽ, ബാങ്ക് അക്കൗണ്ട് വ്യക്തിയുടെ പേരിൽ.'), ('V', 'V', 'നിമ്മീ, ഇങ്ങനെ നൽകിയാൽ പണം കിട്ടുമോ?'), ('A', 'A', 'സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസ്സിന്റെ പേരിൽ തന്നെ ആയിരിക്കണം.'), ('V', 'wide', 'വ്യക്തിഗത അക്കൗണ്ട് നൽകിയാൽ ഗേറ്റ്\u200cവേ അനുമതി ലഭിക്കില്ല.')],
 'ബിസിനസ് അക്കൗണ്ടിൽ തന്നെ\nതുക സെറ്റിൽ ചെയ്യുക', topics.CTAS['pg'][1], theme='new',
 cap_ml='പേയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ വഴി ലഭിക്കുന്ന തുക അയക്കേണ്ടത് ബിസിനസ്സിന്റെ സ്വന്തം ബാങ്ക് അക്കൗണ്ടിലേക്കാണ്. വ്യക്തിഗത അക്കൗണ്ട് നൽകിയാൽ അപേക്ഷ നിരസിക്കപ്പെടും. കൂടുതൽ വിവരങ്ങൾക്ക് പേയ്മെന്റ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Funds received through the payment gateway must go to the business's own bank account. Providing a personal account will lead to rejection. Comment PAYMENT for more details.",
 cap_mg='Payment gateway vazhi labhikkunna thuka ayakkendathu business-inte sontham bank account-ilekkanu. personal account nalkinal application niraskarikkappadum. kooduthal vivarangalkku PAYMENT enn comment cheyyu.')
