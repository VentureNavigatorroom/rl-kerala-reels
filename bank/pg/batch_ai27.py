# pg: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd131', 'online_seller_pg', 'A', 'office', 'ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ\nഎല്ലാവർക്കും എന്തിനാണ് KYC?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് വെബ്സൈറ്റിൽ പണം വാങ്ങാൻ ഗേറ്റ്\u200cവേ വെച്ചപ്പോൾ അവർ KYC ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹ, അത് നിർബന്ധമാണ്, ഇന്ത്യയിലെ എല്ലാ ഗേറ്റ്\u200cവേകളും ഇത് ചെയ്യണം എന്നാണ് നിയമം.'), ('A', 'A', 'RBI നിയമം അനുസരിച്ച് ബിസിനസ് ചെയ്യുന്ന ആളെ കൃത്യമായി തിരിച്ചറിയാനാണ് ഇത്.'), ('V', 'wide', 'രേഖകൾ ശരിയാണെങ്കിൽ മാത്രമേ പണം നമ്മുടെ അക്കൗണ്ടിലേക്ക് വരൂ.')],
 'KYC ഇല്ലാതെ\nപണം കിട്ടില്ല', topics.CTAS['pg'][1], theme='faq',
 cap_ml='ഓൺലൈൻ ബിസിനസ് തുടങ്ങുമ്പോൾ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC പൂർത്തിയാക്കേണ്ടത് നിർബന്ധമാണ്. ഇതിനായി ബിസിനസ് രേഖകൾ കൃത്യമായി നൽകണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Completing Payment Gateway KYC is mandatory for any online business in India. You must provide accurate business documents for verification. What is your biggest doubt about this? Comment below and we will answer.',
 cap_mg='Online business thudangumbol payment gateway KYC poorthiyakkal nirbandham aanu. Ithinayi business rekhakal krithyamayi nalkanam. Ningalkku ithil enthu samshayam aanu? Comment cheyyu.')

duo('pgd132', 'proprietor_pg', 'A', 'home', 'സ്വന്തം പേരിൽ കടയുള്ളവർക്ക്\nഗേറ്റ്\u200cവേ കിട്ടാൻ ഈ രേഖകൾ', [('A', 'wide', 'അരുണേ, പ്രൊപ്രൈറ്റർ ബിസിനസിന് പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'V', 'സ്നേഹേ, നിങ്ങളുടെ ഐഡന്റിറ്റി കാർഡും അഡ്രസ് പ്രൂഫും ബിസിനസ് തെളിയിക്കുന്ന ഒരു രേഖയും മതി.'), ('A', 'A', 'കൂടെ സെറ്റിൽമെന്റ് വരാൻ ബിസിനസ് പേരുള്ള ബാങ്ക് അക്കൗണ്ട് വിവരങ്ങളും വേണം.'), ('V', 'wide', 'ബാങ്കിലെ പേരും PAN കാർഡിലെ പേരും തമ്മിൽ മാറ്റം ഉണ്ടാകാൻ പാടില്ല.')],
 'പേരിലെ മാറ്റം\nഗേറ്റ്\u200cവേ തടയും', topics.CTAS['pg'][0], theme='new',
 cap_ml='വ്യക്തിഗത ബിസിനസ് നടത്തുന്നവർക്ക് പെയ്മെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ ഐഡന്റിറ്റി, അഡ്രസ് പ്രൂഫുകൾക്കൊപ്പം ബിസിനസ് രേഖകളും വേണം. ബാങ്ക് അക്കൗണ്ടിലെ പേര് കൃത്യമായിരിക്കണം. ഈ വിവരം അറിയേണ്ട സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Proprietors need identity and address proofs along with business registration for gateway activation. Ensure the name on the bank account matches exactly. Send this to a friend starting a shop.',
 cap_mg='Vyakthigatha business nadathunnavarkku payment gateway labhikkan identity, address proofukalkkoppam business rekhakalum venam. Send this to a friend who is starting a shop.')

duo('pgd133', 'new_company_pg', 'A', 'library', 'കമ്പനികൾക്ക് 2026 മുതൽ\nഗേറ്റ്\u200cവേയിൽ പുതിയ രേഖകൾ', [('A', 'wide', 'അനൂപേ, പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് ഗേറ്റ്\u200cവേ അപേക്ഷിക്കുമ്പോൾ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, CIN, PAN എന്നിവയ്ക്ക് പുറമെ 2026 ജനുവരി മുതൽ MOA, AOA രേഖകളും ചോദിക്കുന്നുണ്ട്.'), ('A', 'A', 'കൂടാതെ ബോർഡ് റെസല്യൂഷനും പത്തു ശതമാനത്തിന് മുകളിൽ ഓഹരിയുള്ളവരുടെ വിവരങ്ങളും വേണം.'), ('V', 'wide', 'എല്ലാ ഡയറക്ടർമാരുടെയും KYC രേഖകളും ഇതിനായി കരുതണം.')],
 'കമ്പനി രേഖകൾ\nകൃത്യമായി കരുതുക', topics.CTAS['pg'][1], theme='new',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് പെയ്മെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ MOA, AOA ഉൾപ്പെടെയുള്ള പുതിയ രേഖകൾ ഇപ്പോൾ ആവശ്യമാണ്. ഉടമസ്ഥാവകാശ വിവരങ്ങളും കൃത്യമായി നൽകണം. കൂടുതൽ അറിയാൻ PAYMENT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Private limited companies now need to provide MOA and AOA for gateway onboarding since Jan 2026. Ownership declarations are also required. Comment PAYMENT to know more.',
 cap_mg='Private limited companykalkku payment gateway labhikkan MOA, AOA ulppedeyulla puthiya rekhakal ippol aavashyam aanu. Kooduthal ariyan PAYMENT ennukomment cheyyu.')

duo('pgd134', 'service_pro_pg', 'A', 'beach', 'വെബ്സൈറ്റിൽ പോളിസി പേജുകൾ\nഇല്ലെങ്കിൽ ഗേറ്റ്\u200cവേ കിട്ടുമോ?', [('A', 'wide', 'നിഖിലേ, ഗേറ്റ്\u200cവേ എടുക്കാൻ വെബ്സൈറ്റിൽ പോളിസി പേജുകൾ എഴുതി തീർക്കാൻ കാത്തിരിക്കുകയാണ്.'), ('V', 'V', 'ദിവ്യേ, ചില പ്രധാന ഗേറ്റ്\u200cവേകൾക്ക് ഇപ്പോൾ തുടക്കത്തിൽ പോളിസി പേജുകൾ നിർബന്ധമില്ല.'), ('A', 'A', 'പക്ഷേ നിങ്ങളുടെ വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് വിവരങ്ങൾ അവർ ചോദിക്കും.'), ('V', 'wide', 'പണം സെറ്റിൽ ആകാൻ ബിസിനസ് പേരിൽ തന്നെ ബാങ്ക് അക്കൗണ്ട് വേണം.')],
 'വെബ്സൈറ്റ് ലിങ്ക്\nനിർബന്ധമാണ്', topics.CTAS['pg'][1], theme='faq',
 cap_ml='ചില പെയ്മെന്റ് ഗേറ്റ്\u200cവേകളിൽ ഇപ്പോൾ തുടക്കത്തിൽ പോളിസി പേജുകൾ നിർബന്ധമില്ല. എന്നാൽ ബിസിനസ് വിവരങ്ങളും വെബ്സൈറ്റ് ലിങ്കും നൽകേണ്ടി വരും. കൂടുതൽ അറിയാൻ PAYMENT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Policy pages are no longer mandatory at onboarding for some major gateways. However, website or app details are still required. Comment PAYMENT to know more.',
 cap_mg='Chila payment gatewaykalil ippol thudakkathil policy pageukal nirbandham illa. Kooduthal ariyan PAYMENT ennu comment cheyyu.')

duo('pgd135', 'proprietor_pg', 'B', 'gym', 'ഗേറ്റ്\u200cവേ പണം വരാൻ\nഏത് ബാങ്ക് അക്കൗണ്ട് വേണം?', [('A', 'wide', 'ജസ്റ്റിനേ, കടയുടെ പണം വരാൻ എന്റെ പേഴ്സണൽ ബാങ്ക് അക്കൗണ്ട് കൊടുത്താൽ മതിയോ?'), ('V', 'V', 'റിയാ, പോര, ബിസിനസ് ഏത് പേരിലാണോ രജിസ്റ്റർ ചെയ്തത് അതേ പേരിൽ അക്കൗണ്ട് വേണം.'), ('A', 'A', 'PAN കാർഡിലെ പേരും ബാങ്ക് അക്കൗണ്ടിലെ പേരും തമ്മിൽ വ്യത്യാസം വന്നാൽ അപേക്ഷ തള്ളും.'), ('V', 'wide', 'സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസ് പേരിൽ തന്നെയായിരിക്കണം എന്ന് നിർബന്ധമുണ്ട്.')],
 'ബിസിനസ് അക്കൗണ്ട്\nനിർബന്ധമാണ്', topics.CTAS['pg'][0], theme='crm',
 cap_ml='പെയ്മെന്റ് ഗേറ്റ്\u200cവേയിൽ നിന്നുള്ള പണം ലഭിക്കാൻ ബിസിനസ് പേരിൽ തന്നെ ബാങ്ക് അക്കൗണ്ട് ഉണ്ടായിരിക്കണം. പേര് മാറിയാൽ അപേക്ഷ നിരസിക്കപ്പെടാം. നിങ്ങളുടെ അനുഭവം കമന്റ് ചെയ്യൂ.',
 cap_en='You must have a bank account in the business name to receive payments from a gateway. Name mismatches lead to rejection. Share your experience in the comments.',
 cap_mg='Payment gatewayil ninnulla panam labhikkan business peril thanne bank account undayirikkanam. Ningalude anubhavam comment cheyyu.')

duo('pgt136', 'app_founder_pg', 'B', 'rooftop', '3 കാര്യം:\nഗേറ്റ്\u200cവേ അപേക്ഷ നിരസിക്കാതിരിക്കാൻ', [('A', 'wide', 'ശ്യാമേ, പെയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ പലപ്പോഴും നിരസിക്കപ്പെടുന്നത് എന്തുകൊണ്ടാണ്?'), ('V', 'V', 'ആര്യേ, ആദ്യം നോക്കേണ്ടത് PAN കാർഡിലും ബാങ്കിലും ബിസിനസ് രേഖയിലും ഒരേ പേരാണോ എന്നാണ്.'), ('A', 'A', 'രണ്ടാമത് പത്ത് ശതമാനത്തിന് മുകളിൽ ഓഹരിയുള്ളവരുടെ UBO ഡിക്ലറേഷൻ കൃത്യമായിരിക്കണം.'), ('V', 'wide', 'മൂന്നാമത് വെബ്സൈറ്റ് ലിങ്ക് പ്രവർത്തിക്കുന്നതാണെന്ന് ഉറപ്പുവരുത്തണം.')],
 'രേഖകൾ ഒരുമിച്ച്\nപരിശോധിക്കുക', topics.CTAS['pg'][1], theme='tip',
 cap_ml='പെയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷകൾ നിരസിക്കപ്പെടാതിരിക്കാൻ പേര് കൃത്യതയും ഉടമസ്ഥാവകാശ രേഖകളും ഉറപ്പാക്കുക. വെബ്സൈറ്റ് ലിങ്ക് കൃത്യമായി നൽകുക. കൂടുതൽ അറിയാൻ PAYMENT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='To avoid payment gateway rejection, ensure name consistency across PAN and bank records. Provide clear ownership declarations. Comment PAYMENT to know more.',
 cap_mg='Payment gateway apekshakal nirassikkappadathirikkan peru krithyathayum udamasthavakasha rekhakalum urappakkuka. Kooduthal ariyan PAYMENT ennu comment cheyyu.')

