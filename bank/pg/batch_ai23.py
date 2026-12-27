# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd108', 'online_seller_pg', 'A', 'office', 'ഓൺലൈൻ ഷാപ്പിൽ പേയ്മെൻ്റ് ഗേറ്റ്വേ\nതടസ്സപ്പെട്ടോ?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ പേയ്മെൻ്റ് ഗേറ്റ്വേ എടുക്കാൻ PAN കൊടുത്തപ്പോൾ പേര് മാറിപ്പോയി.'), ('V', 'V', 'നേഹ, പാനിലെ പേരും ബാങ്ക് അക്കൗണ്ടിലെ പേരും ഒന്നുതന്നെയാണോ?'), ('A', 'A', 'രണ്ടും കൃത്യമായി ഒത്തുപോയാലേ ഗേറ്റ്വേ KYC ശരിയാകൂ.'), ('V', 'wide', 'രേഖകളിലെ പേര് ഒന്നുതന്നെയാണെന്ന് ആദ്യം ഉറപ്പാക്കൂ.')],
 'പേരും ബാങ്ക് വിവരങ്ങളും\nകൃത്യമായി നൽകാം', topics.CTAS['pg'][0], theme='crm',
 cap_ml='ഓൺലൈൻ ബിസിനസ് തുടങ്ങുമ്പോൾ പേയ്മെൻ്റ് ഗേറ്റ്വേ കിട്ടാൻ വൈകുന്നുണ്ടോ? പാനിലെ പേരും ബാങ്ക് അക്കൗണ്ടിലെ പേരും ഒന്നുതന്നെയാണെന്ന് ഉറപ്പാക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് GATEWAY എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Facing delays with your online payment gateway activation? Ensure the name on your PAN matches your bank account exactly. Comment GATEWAY for more details. What questions do you have about this? Comment below!',
 cap_mg='Online business thudangumpol payment gateway kittan vaikunundo? PANile perum bank accountile perum onnuthaneyannu urappakkanam. Kooduthal vivarangalrk GATEWAY enn comment cheyyu. Njangal reels cheyyam.')

duo('pgd109', 'new_company_pg', 'A', 'office', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക്\nഗേറ്റ്വേ KYC വൈകിയോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ പേയ്മെൻ്റ് ഗേറ്റ്വേ KYC അപേക്ഷ നിരസിക്കപ്പെട്ടു.'), ('V', 'V', 'നേഹ, MOA-യും AOA-യും പുതിയതായി ചേർത്തതാണോ?'), ('A', 'A', '2026 മുതൽ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് CIN, MOA, AOA എന്നിവ വേണം.'), ('V', 'wide', 'എല്ലാ കമ്പനി രേഖകളും ഒന്നിച്ച് അപ്ലോഡ് ചെയ്യൂ.')],
 'കമ്പനി രേഖകൾ\nകൃത്യമായി നൽകൂ', topics.CTAS['pg'][1], theme='new',
 cap_ml='പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് പേയ്മെൻ്റ് ഗേറ്റ്വേ KYC നേടാൻ CIN, MOA, AOA എന്നിവ നൽകേണ്ടതുണ്ട്. 10 ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ളവരുടെ വിവരങ്ങളും വേണം. കൂടുതൽ അറിയാൻ PAYMENT എന്ന് കമന്റ് ചെയ്യൂ. ഗേറ്റ്വേ സംബന്ധിച്ച സംശയങ്ങൾ താഴെ കുറിക്കൂ.',
 cap_en='New private limited companies need CIN, MOA, and AOA for payment gateway KYC. Ensure all document details match correctly. Comment PAYMENT to learn more. What is your biggest query regarding this?',
 cap_mg='Puthiya private limited companykalk payment gateway KYC nedan CIN, MOA, AOA enniva nalkendathund. Kooduthal ariyan PAYMENT enn comment cheyyu. Ningalk ethil enth samshayamannu?')

duo('pgd110', 'app_founder_pg', 'B', 'home', 'ആപ്പിന് പേയ്മെൻ്റ് ഗേറ്റ്വേ എടുക്കാൻ\nവെബ്സൈറ്റ് വേണോ?', [('A', 'wide', 'അരുണേ, ആപ്പിന് പേയ്മെൻ്റ് ഗേറ്റ്വേ അപേക്ഷിച്ചപ്പോൾ നിരസിക്കപ്പെട്ടു.'), ('V', 'V', 'സ്നേഹേ, വെബ്സൈറ്റിൽ പോളിസി പേജുകൾ നിർബന്ധമാണോ?'), ('A', 'A', 'ഇപ്പോൾ ചില പ്രധാന ഗേറ്റ്വേകൾക്ക് പോളിസി പേജുകൾ നിർബന്ധമില്ല.'), ('V', 'wide', 'പക്ഷേ ആപ്പിന്റെ കൃത്യമായ വിവരങ്ങൾ നൽകേണ്ടതുണ്ട്.')],
 'ആപ്പ് വിവരങ്ങൾ\nവ്യക്തമായി നൽകൂ', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പേയ്മെൻ്റ് ഗേറ്റ്വേ രജിസ്ട്രേഷന് ഇപ്പോൾ ചില സേവനങ്ങളിൽ വെബ്സൈറ്റ് പോളിസി പേജുകൾ നിർബന്ധമില്ല. എന്നാൽ ആപ്പിന്റെ ലിങ്കും മറ്റ് വിവരങ്ങളും കൃത്യമായിരിക്കണം. കൂടുതൽ അറിയാൻ GATEWAY എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='Website policy pages are no longer mandatory at onboarding for some major payment gateways, but app details are needed. Comment GATEWAY to learn more. Let us know your thoughts!',
 cap_mg='Payment gateway registrationu ippol chila sevanangalil website policy pages nirbandhamilla. Kooduthal ariyan GATEWAY enn comment cheyyu. Ningalude abhiprayam comment cheyyu.')

duo('pgd111', 'proprietor_pg', 'A', 'gym', 'ഒറ്റയ്ക്കുള്ള ബിസിനസിന് പേയ്മെൻ്റ്\nഗേറ്റ്വേ കിട്ടാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'ജസ്റ്റിനേ, സ്വന്തം പേരിൽ ബിസിനസ് നടത്തുന്നയാൾക്ക് പേയ്മെൻ്റ് ഗേറ്റ്വേ കിട്ടുന്നില്ല.'), ('V', 'V', 'റിയാ, വ്യക്തിഗത പാനും ബിസിനസ് രേഖകളും നൽകിയോ?'), ('A', 'A', 'പ്രൊപ്രൈറ്റർക്ക് ഐഡന്റിറ്റി, അഡ്രസ് പ്രൂഫ്, ബാങ്ക് വിവരങ്ങൾ എന്നിവ വേണം.'), ('V', 'wide', 'ശരിയായ രേഖകൾ നൽകിയാൽ KYC പെട്ടെന്ന് തീരും.')],
 'വ്യക്തിഗത രേഖകൾ\nകൃത്യമായി നൽകാം', topics.CTAS['pg'][1], theme='crm',
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പ് ബിസിനസ് നടത്തുന്നവർക്ക് പേയ്മെൻ്റ് ഗേറ്റ്വേ ലഭിക്കാൻ വ്യക്തിഗത പാൻ, ബിസിനസ് പ്രൂഫ്, ബാങ്ക് അക്കൗണ്ട് വിവരങ്ങൾ എന്നിവ നൽകണം. കൂടുതൽ വിവരങ്ങൾക്ക് PAYMENT എന്ന് കമന്റ് ചെയ്യൂ. ഈ വിവരങ്ങൾ ആവശ്യമുള്ള സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Proprietors need personal ID, address proof, business proof, and bank details for payment gateway KYC. Comment PAYMENT for details. Send this to a friend starting a shop!',
 cap_mg='Proprietorship business nadathunnavark payment gateway labhikkan personal PAN, business proof, bank details nalkanam. Kooduthal vivarangalrk PAYMENT enn comment cheyyu. Ee video shop thudangan ulla koottukaaran ayachu kodukku.')

duo('pgd112', 'new_company_pg', 'A', 'office', '10% ഓഹരിയുള്ള ഡയറക്ടർക്ക് പേയ്മെൻ്റ്\nഗേറ്റ്വേ KYC വേണോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനി പേയ്മെൻ്റ് ഗേറ്റ്വേ അപേക്ഷയിൽ ഉടമസ്ഥരുടെ വിവരം ചോദിച്ചു.'), ('V', 'V', 'നേഹ, പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ള എല്ലാവരുടെയും വിവരം വേണോ?'), ('A', 'A', 'അതെ, UBO ഡിക്ലറേഷൻ പ്രകാരം 10% മുകളിൽ ഉള്ളവരുടെ KYC വേണം.'), ('V', 'wide', 'എല്ലാ പങ്കാളികളുടെയും വിവരങ്ങൾ കൃത്യമായി സമർപ്പിക്കൂ.')],
 'ഡയറക്ടർമാരുടെ KYC\nകൃത്യമായി നൽകൂ', topics.CTAS['pg'][0], theme='new',
 cap_ml='കമ്പനിയുടെ പേയ്മെൻ്റ് ഗേറ്റ്വേ അപേക്ഷയിൽ 10 ശതമാനത്തിന് മുകളിൽ ഓഹരിയുള്ളവരുടെ UBO ഡിക്ലറേഷനും KYC-യും ആവശ്യമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് GATEWAY എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ ബിസിനസ് സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Payment gateway KYC requires Ultimate Beneficial Owner (UBO) declaration for stakeholders holding over 10%. Comment GATEWAY to know more. Ask your business questions in the comments!',
 cap_mg='Companyde payment gateway apekshayil 10 shathamaanathin mukalil ohariyullavarude UBO declarationum KYCyum aavashyamannu. Kooduthal vivarangalrk GATEWAY enn comment cheyyu. Ningalude doubts comment cheyyu.')

duo('pgd113', 'service_pro_pg', 'B', 'office', 'പേയ്മെൻ്റ് ഗേറ്റ്വേ KYC പെട്ടെന്ന്\nപൂർത്തിയാക്കാൻ വഴിയുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, സേവനങ്ങൾക്ക് പേയ്മെൻ്റ് ഗേറ്റ്വേ കിട്ടാൻ വൈകുന്നു.'), ('V', 'V', 'നേഹ, നേരത്തെ ഉള്ള CKYC റെക്കോർഡുകൾ കയ്യിലുണ്ടോ?'), ('A', 'A', 'CKYC ഉള്ളവർക്ക് വേഗത്തിൽ KYC പൂർത്തിയാകും, അല്ലെങ്കിൽ വീഡിയോ KYC വേണം.'), ('V', 'wide', 'രേഖകൾ തയ്യാറാക്കി വെച്ചാൽ വെരിഫിക്കേഷൻ എളുപ്പമാകും.')],
 'വീഡിയോ KYC-ക്ക്\nതയ്യാറായിരിക്കൂ', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പേയ്മെൻ്റ് ഗേറ്റ്വേ ആക്റ്റിവേഷൻ വേഗത്തിലാക്കാൻ CKYC റെക്കോർഡുകൾ സഹായിക്കും. ഇല്ലെങ്കിൽ വീഡിയോ KYC ചെയ്യേണ്ടി വരും. കൂടുതൽ വിവരങ്ങൾക്ക് PAYMENT എന്ന് കമന്റ് ചെയ്യൂ. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണമെങ്കിൽ കമന്റ് ചെയ്യൂ.',
 cap_en='Existing CKYC records help activate payment gateways faster, otherwise video KYC will be conducted. Comment PAYMENT to learn more. Drop your doubts below!',
 cap_mg='Payment gateway activation vegathilaakkan CKYC records sahayaikkum. Illenkil video KYC cheyyendivarum. Kooduthal vivarangalrk PAYMENT enn comment cheyyu.')

duo('pgt114', 'online_seller_pg', 'B', 'office', '3 കാര്യം: ഗേറ്റ്വേ KYC\nവേഗത്തിലാക്കാൻ', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ ബിസിനസ് പേയ്മെൻ്റ് ഗേറ്റ്വേ അപേക്ഷ നിരസിക്കപ്പെടാതിരിക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹ, ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'പാനും ബാങ്കും ഒരേ പേരിൽ ആകണം, ബിസിനസ് അക്കൗണ്ട് വേണം, KYC രേഖകൾ വേണം.'), ('V', 'wide', 'ഇവ മൂന്നും ശരിയാക്കിയാൽ ഗേറ്റ്വേ അപേക്ഷ വേഗത്തിൽ പാസാകും.')],
 'മൂന്ന് കാര്യങ്ങൾ\nകൃത്യമാക്കൂ', topics.CTAS['pg'][0], theme='tip',
 cap_ml='ഓൺലൈൻ പേയ്മെൻ്റ് ഗേറ്റ്വേ KYC വേഗത്തിലാക്കാൻ ഈ 3 കാര്യങ്ങൾ ശ്രദ്ധിക്കൂ: PAN, ബാങ്ക് പേര് പൊരുത്തപ്പെടൽ, ബിസിനസ് അക്കൗണ്ട്, ശരിയായ KYC രേഖകൾ. കൂടുതൽ അറിയാൻ GATEWAY എന്ന് കമന്റ് ചെയ്യൂ. ഈ പോസ്റ്റ് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയക്കൂ.',
 cap_en='3 tips for faster payment gateway KYC: matching name on PAN and bank, valid business account, and correct KYC docs. Comment GATEWAY for more details. Send this to a founder friend!',
 cap_mg='Online payment gateway KYC vegathilaakkan ee 3 karyangal shraddhikku: PAN, bank peru poruthappadal, business account, shariyaya KYC docs. Kooduthal ariyan GATEWAY enn comment cheyyu.')

