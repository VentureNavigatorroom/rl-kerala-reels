# pg: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd151', 'app_founder_pg', 'B', 'office', 'കമ്പനി ഗേറ്റ്\u200cവേ KYC:\n10% ഓഹരിയുണ്ടെങ്കിൽ ഇത് വേണം', [('A', 'wide', 'രാഹുലേ, കമ്പനിയുടെ ഗേറ്റ്\u200cവേ KYC-ക്ക് UBO ഡിക്ലറേഷൻ ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹ, അതെന്താണ്? പുതിയ പേപ്പർ വല്ലതുമാണോ?'), ('A', 'A', 'പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ള ഉടമകളുടെ വിവരങ്ങളാണ് UBO.'), ('V', 'wide', 'കമ്പനി അക്കൗണ്ട് ആയതുകൊണ്ട് ഇത് എല്ലാവർക്കും നൽകേണ്ടി വരും.')],
 'കമ്പനി ഉടമസ്ഥർ കൃത്യമെങ്കിൽ\nഗേറ്റ്\u200cവേ പ്രോസസ്സ് എളുപ്പം', topics.CTAS['pg'][0], theme='new',
 cap_ml='കമ്പനിയുടെ പേരിൽ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ ഉടമസ്ഥത വെളിപ്പെടുത്തുന്ന UBO ഡിക്ലറേഷൻ ആവശ്യമാണ്. പത്ത് ശതമാനത്തിന് മുകളിൽ ഓഹരിയുള്ള എല്ലാവരുടെയും വിവരങ്ങൾ ഇതിൽ വേണം. നിങ്ങളുടെ കമ്പനിയിലെ പങ്കാളികളുടെ വിവരങ്ങൾ തയാറാണോ?',
 cap_en='When applying for a payment gateway for a private limited company, a UBO declaration is required for anyone holding over 10% shares. All ultimate beneficial owners must be disclosed. Are your company documents up to date?',
 cap_mg='Company-kk payment gateway edukkumbol 10 percent-il kooduthal share ullavarkku UBO declaration vendi varum. Ningalude company document-ukal ready aano?')

duo('pgd152', 'online_seller_pg', 'B', 'home', 'സ്വന്തം പേരിലെ PAN\nഗേറ്റ്\u200cവേ അപേക്ഷയിൽ കൊടുക്കാമോ?', [('A', 'wide', 'അരുണേ, കമ്പനിയുടെ ഗേറ്റ്\u200cവേ അപേക്ഷയിൽ ഞാൻ സ്വന്തം PAN കൊടുത്തു.'), ('V', 'V', 'സ്നേഹേ, അത് തെറ്റല്ലേ? കമ്പനിയുടെ PAN അല്ലേ നൽകേണ്ടത്?'), ('A', 'A', 'അതെ, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് കമ്പനിയുടെ PAN തന്നെയാണ് നൽകേണ്ടത്.'), ('V', 'wide', 'ബാങ്കിലെയും PAN-ലെയും പേര് മാറിയാൽ ഗേറ്റ്\u200cവേ കിട്ടില്ല.')],
 'കമ്പനി രേഖകളിൽ കമ്പനി PAN\nപ്രൈവറ്റ് ലിമിറ്റഡിന് മാത്രം', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് പെയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷിക്കുമ്പോൾ കമ്പനിയുടെ PAN നൽകണം. വ്യക്തിഗത PAN നൽകിയാൽ അപേക്ഷ നിരസിക്കപ്പെടാം. അപേക്ഷ സമർപ്പിക്കുന്നതിന് മുമ്പ് രേഖകൾ കൃത്യമായി പരിശോധിക്കാറുണ്ടോ?',
 cap_en='Always use the company PAN instead of your personal PAN when registering a payment gateway for a private limited entity. Name mismatch leads to rejection. Do you double check your PAN details before applying?',
 cap_mg='Private limited company-kk payment gateway edukkumbol company PAN thanne kodukkanam. Personal PAN koduthal gateway rejection varam. Ningal idhu check cheytharunno?')

duo('pgd153', 'service_pro_pg', 'B', 'metro', 'ബാങ്ക് അക്കൗണ്ടും PAN-ഉം:\nപേര് മാറ്റം പ്രശ്നമാകുമോ?', [('A', 'wide', 'കിരണേ, ബാങ്ക് അക്കൗണ്ടിലെ പേരും PAN-ലെ പേരും ചെറിയ വ്യത്യാസമുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, അത് പെയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC-യെ ബാധിക്കുമോ?'), ('A', 'A', 'അതെ, പേര് കൃത്യമായി ഒത്തുപോയില്ലെങ്കിൽ KYC തടസ്സപ്പെടും.'), ('V', 'wide', 'രജിസ്ട്രേഷന് മുമ്പ് എല്ലാ രേഖകളിലെയും പേര് ഒന്നുപോലെയാക്കുക.')],
 'രേഖകളിലെ ഒരേ പേര്\nഗേറ്റ്\u200cവേ വേഗത്തിലാക്കും', topics.CTAS['pg'][0], theme='crm',
 cap_ml='പെയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC പൂർത്തിയാക്കാൻ ബാങ്ക് അക്കൗണ്ട്, PAN, രജിസ്ട്രേഷൻ എന്നിവയിലെ പേരുകൾ ഒരുപോലെയായിരിക്കണം. ചെറിയ വ്യത്യാസം പോലും അപേക്ഷ വൈകിപ്പിക്കും. നിങ്ങളുടെ ബാങ്ക് അക്കൗണ്ടിലെ പേര് PAN-ന് സമാനമാണോ?',
 cap_en='Name consistency across PAN, bank account, and registration is strictly verified for payment gateway KYC. Any mismatch will cause delays or rejection. Have you verified your official business name matching?',
 cap_mg='Payment gateway KYC-kk PAN, bank account, registration ennivayile perukal onnupole akayirikkanam. Ningalude documents-ile perukal ellam match aano?')

duo('pgd154', 'proprietor_pg', 'A', 'beach', 'ഒറ്റയ്ക്കുള്ള ബിസിനസ്സ്:\nസെറ്റിൽമെന്റ് അക്കൗണ്ട് എവിടെ വേണം?', [('A', 'wide', 'നിഖിലേ, പ്രൊപ്രൈറ്റർ ബിസിനസ്സിന്റെ ഗേറ്റ്\u200cവേ തുക ഏത് അക്കൗണ്ടിൽ വരും?'), ('V', 'V', 'ദിവ്യേ, സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസ്സ് പേരിൽ തന്നെ വേണോ?'), ('A', 'A', 'അതെ, സ്ഥാപനത്തിന്റെ പേരിൽ തന്നെയുള്ള ബാങ്ക് അക്കൗണ്ട് വേണം.'), ('V', 'wide', 'വ്യക്തിഗത അക്കൗണ്ട് കൊടുത്താൽ സെറ്റിൽമെന്റ് നടക്കില്ല.')],
 'ബിസിനസ്സ് പേരിലെ അക്കൗണ്ട്\nപണം കൃത്യമായി എത്താൻ', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പ്രൊപ്രൈറ്റർഷിപ്പ് സ്ഥാപനങ്ങൾക്കും പെയ്മെന്റ് ഗേറ്റ്\u200cവേ സെറ്റിൽമെന്റിനായി ബിസിനസ്സ് പേരിൽ തന്നെയുള്ള ബാങ്ക് അക്കൗണ്ട് ആവശ്യമാണ്. വ്യക്തിഗത അക്കൗണ്ടുകളിലേക്ക് പണം അയക്കില്ല. നിങ്ങളുടെ ബിസിനസ്സ് അക്കൗണ്ട് റെഡിയാണോ?',
 cap_en='Settlement bank accounts must strictly be in the registered business name for payment gateway approval. Personal accounts are generally not accepted. Is your business current account ready for settlements?',
 cap_mg='Proprietorship business-kum gateway settlement ready aakan business peril ullaha bank account thakarakillathe venam. Ningalkku current account undo?')

duo('pgd155', 'new_company_pg', 'B', 'rooftop', 'ഗേറ്റ്\u200cവേ വേഗത്തിൽ ലഭിക്കാൻ\nCKYC സഹായിക്കുമോ?', [('A', 'wide', 'ശ്യാമേ, ഗേറ്റ്\u200cവേ KYC വേഗത്തിൽ തീർക്കാൻ എന്താണ് വഴി?'), ('V', 'V', 'ആര്യേ, നേരത്തെ CKYC റെക്കോർഡ് ഉണ്ടെങ്കിൽ പ്രോസസ്സിംഗ് വേഗത്തിലാകും.'), ('A', 'A', 'ഇല്ലെങ്കിൽ വീഡിയോ KYC ചെയ്യേണ്ടി വരുമോ?'), ('V', 'wide', 'അതെ, CKYC ഇല്ലാത്തവർക്ക് വീഡിയോ വഴിയുള്ള വെരിഫിക്കേഷൻ വേണ്ടിവരും.')],
 'ഡിജിറ്റൽ KYC രേഖകൾ\nസമയം ലാഭിക്കാൻ സഹായിക്കും', topics.CTAS['pg'][0], theme='new',
 cap_ml='ഡിജിറ്റൽ KYC അല്ലെങ്കിൽ CKYC റെക്കോർഡുകൾ നിലവിലുണ്ടെങ്കിൽ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ വെരിഫിക്കേഷൻ വേഗത്തിൽ പൂർത്തിയാകും. അതല്ലാത്തപക്ഷം വീഡിയോ KYC നടത്തേണ്ടി വരും. നിങ്ങളുടെ വെരിഫിക്കേഷൻ രേഖകൾ തയാറാണോ?',
 cap_en='Existing CKYC records can expedite the payment gateway activation process. Otherwise, video KYC will be required to verify business identity. Are your CKYC records up to date?',
 cap_mg='Payment gateway activation vegathil aakan CKYC help cheyyum. CKYC illengil video KYC venam. Ningalude CKYC ready aano?')

duo('pgd156', 'app_founder_pg', 'B', 'library', 'ഓൺലൈൻ ഗേറ്റ്\u200cവേ KYC:\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?', [('A', 'wide', 'അനൂപേ, ഓൺലൈൻ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC-ക്ക് എന്തൊക്കെ രേഖകൾ വേണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, വ്യക്തിഗത PAN, ഐഡന്റിറ്റി പ്രൂഫ്, ബിസിനസ്സ് അഡ്രസ്സ് പ്രൂഫ് എന്നിവ വേണം.'), ('A', 'A', 'വെബ്സൈറ്റിലെ പോളിസി പേജുകൾ ഇപ്പോൾ നിർബന്ധമാണോ?'), ('V', 'wide', 'ചില പ്രധാന ഗേറ്റ്\u200cവേകളിൽ തുടക്കത്തിൽ പോളിസി പേജ് നിർബന്ധമില്ല.')],
 'ഗേറ്റ്\u200cവേ സംശയമുള്ള\nകൂട്ടുകാരന് ഇത് അയക്കൂ', topics.CTAS['pg'][1], theme='crm',
 cap_ml='ഓൺലൈൻ ബിസിനസ്സ് തുടങ്ങുമ്പോൾ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ KYC എല്ലാവർക്കും നിർബന്ധമാണ്. രേഖകൾ ശരിയാണെങ്കിൽ പ്രോസസ്സിംഗ് വളരെ വേഗത്തിലാകും. ഈ വിവരങ്ങൾ ആവശ്യമുള്ള നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='KYC is mandatory for all online payment gateways in India. Keeping correct identity and business address proofs ensures smooth onboarding. Send this to a friend starting an online business.',
 cap_mg='Online business thudangunna aalkkarkk payment gateway KYC mandatory aanu. Correct documents undengil pani eluppamaakum. Ee video online shop thudangan nattilekku varunna koottukaranu ayachu kodukkoo.')
