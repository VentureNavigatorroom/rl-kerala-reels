# pg: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd146', 'online_seller_pg', 'B', 'home', 'ഓൺലൈൻ പണം വരാൻ\nകെവൈസി എന്തിന്?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ ബിസിനസ് കെവൈസി നിർബന്ധമാണോ?'), ('V', 'V', 'സ്നേഹേ, അതെ, ആർബിഐ നിയമപ്രകാരം ഓരോ ബിസിനസും കെവൈസി പൂർത്തിയാക്കണം.'), ('A', 'A', 'എന്റെ പക്കൽ യുപിഐ ഉണ്ടല്ലോ, പിന്നെ എന്തിനാണ് ഈ നൂലാമാലകൾ?'), ('V', 'wide', 'കമ്പനിയുടെ പണം കൃത്യമായി ബാങ്കിലെത്താൻ ഈ പരിശോധനകൾ കഴിഞ്ഞേ പറ്റൂ.')],
 'കെവൈസി ഇല്ലാതെ\nപണം വരില്ല', topics.CTAS['pg'][1], theme='faq',
 cap_ml='ഓൺലൈൻ ബിസിനസ് തുടങ്ങുമ്പോൾ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കെവൈസി പൂർത്തിയാക്കേണ്ടത് നിർബന്ധമാണ്. ആർബിഐ നിയമങ്ങൾ പാലിക്കാതെ ഗേറ്റ്\u200cവേ ആക്റ്റിവേഷൻ നടക്കില്ല. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Every online business must complete KYC for their payment gateway as per RBI rules. Live payments are only possible after this verification. What questions do you have about this? Comment below, we will make reels for good questions.',
 cap_mg='Online business thudangumbol payment gateway KYC poorthiyakkendath nirbandham aanu. RBI niyamangal palikkathe gateway activation nadakkilla. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum.')

duo('pgd147', 'proprietor_pg', 'A', 'office', 'ഗേറ്റ്\u200cവേ ആക്റ്റിവേഷൻ\nവേഗത്തിലാക്കാൻ സി കെവൈസി', [('A', 'wide', 'രാഹുലേ, ഗേറ്റ്\u200cവേ കെവൈസി പെട്ടെന്ന് തീർക്കാൻ എന്തെങ്കിലും എളുപ്പവഴിയുണ്ടോ?'), ('V', 'V', 'നേഹ, നിങ്ങളുടെ സി കെവൈസി റെക്കോർഡുകൾ ഉണ്ടെങ്കിൽ ആക്റ്റിവേഷൻ വേഗത്തിലാകും.'), ('A', 'A', 'അത് പരാജയപ്പെട്ടാൽ പിന്നെ എന്ത് ചെയ്യണം?'), ('V', 'wide', 'അങ്ങനെയെങ്കിൽ വീഡിയോ കെവൈസി വഴി ബിസിനസ് ഉടമയെ നേരിട്ട് വെരിഫൈ ചെയ്യും.')],
 'വീഡിയോ കെവൈസി\nബാക്കപ്പ് പ്ലാൻ', topics.CTAS['pg'][0], theme='new',
 cap_ml='നിങ്ങളുടെ നിലവിലുള്ള സി കെവൈസി റെക്കോർഡുകൾ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ ആക്റ്റിവേഷൻ വേഗത്തിലാക്കാൻ സഹായിക്കും. വീഡിയോ കെവൈസി വഴിയും വെരിഫിക്കേഷൻ പൂർത്തിയാക്കാം. കൂടുതൽ അറിയണോ? GATEWAY എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Existing CKYC records can speed up your payment gateway activation. Verification can also be done via video KYC if needed. Want to know more? Comment GATEWAY.',
 cap_mg='Ningalude nilavillulla CKYC records payment gateway activation vegathilakkan sahayikkum. Video KYC vazhiyum verification poorthiyakkam. Kooduthal ariyano? GATEWAY ennu comment cheyyoo.')

duo('pgd148', 'app_founder_pg', 'B', 'metro', 'വെബ്സൈറ്റ് പോളിസി\nഇല്ലാതെ ഗേറ്റ്\u200cവേ?', [('A', 'wide', 'കിരണേ, പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ വെബ്സൈറ്റ് പോളിസി പേജുകൾ ഇപ്പോൾ നിർബന്ധമാണോ?'), ('V', 'V', 'അഞ്ജലീ, ചില വലിയ ഗേറ്റ്\u200cവേകളിൽ ഇപ്പോൾ ഓൺബോർഡിംഗ് സമയത്ത് ഇത് ചോദിക്കാറില്ല.'), ('A', 'A', 'പക്ഷെ ആപ്പിന്റെയോ വെബ്സൈറ്റിന്റെയോ വിവരങ്ങൾ നൽകേണ്ടി വരുമല്ലോ?'), ('V', 'wide', 'അതെ, ബിസിനസ് എന്തിനെക്കുറിച്ചാണെന്ന് ബോധ്യപ്പെടുത്താൻ ആ ലിങ്കുകൾ ആവശ്യമാണ്.')],
 'ലിങ്ക് നൽകണം\nപോളിസി നിർബന്ധമില്ല', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പെയ്മെന്റ് ഗേറ്റ്\u200cവേ ഓൺബോർഡിംഗ് സമയത്ത് ചില കമ്പനികൾ ഇപ്പോൾ പോളിസി പേജുകൾ നിർബന്ധമാക്കാറില്ല. എങ്കിലും നിങ്ങളുടെ വെബ്സൈറ്റ് അല്ലെങ്കിൽ ആപ്പ് വിവരങ്ങൾ നൽകേണ്ടി വരും. സംശയങ്ങൾ ഉണ്ടോ? PAYMENT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Some gateways no longer mandate policy pages during onboarding, but website or app details are still commonly asked. Have doubts? Comment PAYMENT.',
 cap_mg='Payment gateway onboarding samayathu chila companies ippo policy pages nirbandhamakkilla. Enkilum ningalude website allel app vivarangal nalkendi varum. Samshayam undo? PAYMENT ennu comment cheyyoo.')

duo('pgd149', 'service_pro_pg', 'B', 'beach', 'പേരിലെ മാറ്റം\nഗേറ്റ്\u200cവേ മുടക്കും', [('A', 'wide', 'നിഖിലേ, എന്റെ പാൻ കാർഡിലെ പേരും ഗേറ്റ്\u200cവേ അപേക്ഷയിലെ പേരും ഒന്നല്ലെങ്കിൽ പ്രശ്നമാണോ?'), ('V', 'V', 'ദിവ്യേ, അതെ, പാൻ, ബാങ്ക്, ബിസിനസ് രജിസ്ട്രേഷൻ എന്നിവയിൽ പേര് ഒരേപോലെയായിരിക്കണം.'), ('A', 'A', 'ചെറിയ അക്ഷരപ്പിശക് വന്നാലും പണം വരുന്നത് തടയുമോ?'), ('V', 'wide', 'തീർച്ചയായും, പേര് പൊരുത്തപ്പെട്ടില്ലെങ്കിൽ ആക്റ്റിവേഷൻ വൈകുകയോ നിരസിക്കപ്പെടുകയോ ചെയ്യും.')],
 'പേര് മാറരുത്\nപണം തടയും', topics.CTAS['pg'][1], theme='crm',
 cap_ml='പാൻ കാർഡ്, ബാങ്ക് അക്കൗണ്ട്, ബിസിനസ് രജിസ്ട്രേഷൻ എന്നിവയിലെ പേര് പൊരുത്തപ്പെട്ടില്ലെങ്കിൽ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ നിരസിക്കപ്പെടാം. ഇത് നിങ്ങളുടെ ഓൺലൈൻ ബിസിനസിനെ ബാധിക്കും. സംശയമുണ്ടെങ്കിൽ PAYMENT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Mismatched names on PAN, bank, and registration can lead to payment gateway rejection. This can affect your online business. Comment PAYMENT if you have doubts.',
 cap_mg='PAN card, bank account, business registration ennivayile peru poruthappettillenkil payment gateway nirassikkappedaam. Ithu ningalude online businessine baadhikkum. Samshayamundenkil PAYMENT ennu comment cheyyoo.')

duo('pgd150', 'proprietor_pg', 'A', 'gym', 'സെറ്റിൽമെന്റ് ബാങ്ക്\nബിസിനസ് പേരിൽ വേണോ?', [('A', 'wide', 'ജസ്റ്റിനേ, ഗേറ്റ്\u200cവേയിലെ പണം വരാൻ ബിസിനസ് പേരിൽ തന്നെ ബാങ്ക് അക്കൗണ്ട് വേണോ?'), ('V', 'V', 'റിയാ, അതെ, ബിസിനസ് രജിസ്ട്രേഷനുള്ള അതേ പേരിൽ തന്നെ അക്കൗണ്ട് ഉണ്ടായിരിക്കണം.'), ('A', 'A', 'എന്റെ പേഴ്സണൽ അക്കൗണ്ട് കൊടുത്താൽ പണം കിട്ടില്ലേ?'), ('V', 'wide', 'ഇല്ല, ബിസിനസ് പേരിൽ സെറ്റിൽമെന്റ് അക്കൗണ്ട് ഉണ്ടെങ്കിൽ മാത്രമേ ഗേറ്റ്\u200cവേ കിട്ടു.')],
 'ഈ വിവരം\nകട തുടങ്ങുന്നവർക്ക്', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പെയ്മെന്റ് ഗേറ്റ്\u200cവേ വഴി വരുന്ന പണം ലഭിക്കാൻ ബിസിനസ് പേരിൽ തന്നെ ബാങ്ക് അക്കൗണ്ട് ആവശ്യമാണ്. പേഴ്സണൽ അക്കൗണ്ടുകൾ ഇതിനായി ഉപയോഗിക്കാൻ കഴിയില്ല. പുതിയ കട തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="A bank account in the business's name is mandatory to receive money from a payment gateway. Personal accounts cannot be used. Send this to a friend starting a shop.",
 cap_mg='Payment gateway vazhi varunna panam labhikkan business peril thanne bank account aavashyamaanu. Personal accountukal ithinayi upayogikkan kazhiyilla. Puthiya kada thudangunna suhruthinu ithu ayachu kodukkoo.')

desk('pgk004', 'online_seller_pg', 'A', 'പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ\nപേര് ഒരേപോലെ വേണോ?', [('W', 'wide', 'സത്യം പറ, പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ രേഖകളിലെ പേര് ഒരേപോലെ വേണോ?'), ('W', 'react:shock', 'അതെ, പാൻ കാർഡിലും ബാങ്കിലും രജിസ്ട്രേഷനിലും പേര് ഒന്നുതന്നെ വേണം.'), ('W', 'close', 'പേരുകളിൽ ചെറിയ മാറ്റങ്ങൾ ഉണ്ടെങ്കിൽ ഗേറ്റ്\u200cവേ തടസ്സപ്പെടുമോ?'), ('K', 'panel:notice', 'സിദ്ദിഖ് എല്ലാ രേഖകളിലെയും പേരുകൾ കൃത്യമായി പരിശോധിച്ച് ഒപ്പിച്ചു.'), ('K', 'panel:bank', 'ബാങ്ക് അക്കൗണ്ട് ബിസിനസിന്റെ പേരിൽ തന്നെയാണെന്ന് അവൻ പരിശോധിച്ചു.'), ('W', 'think:calendar', 'ഞാൻ കൊടുത്ത ബാങ്ക് അക്കൗണ്ട് പേര് മാറിപ്പോയോ എന്ന് നോക്കട്ടെ.'), ('K', 'panel:tick', 'വ്യത്യാസങ്ങൾ വന്നാൽ അപേക്ഷ വൈകുകയോ നിരസിക്കുകയോ ചെയ്യാം.'), ('K', 'panel:shield', 'പഴയ CKYC വിവരങ്ങൾ ഉണ്ടെങ്കിൽ ഗേറ്റ്\u200cവേ വേഗത്തിൽ അനുവദിക്കാം.'), ('W', 'gag:papers', 'പേരിലെ ചെറിയ വ്യത്യാസം ഇത്രയും വലിയ പണി തരുമോ ദൈവമേ!'), ('K', 'react:laugh', 'രേഖകളിലെ പേരുകൾ ഒരേപോലെയാക്കി അപേക്ഷിച്ചാൽ പ്രശ്നമില്ല.'), ('W', 'close', 'ശരി, ഞാൻ ബാങ്ക് രേഖകൾ എല്ലാം ഒന്നുകൂടി പരിശോധിക്കാം.')],
 'പേരുകൾ ഒരേപോലെ\nവേഗത്തിൽ അപ്പ്രൂവൽ', topics.CTAS['pg'][1], example='സിദ്ദിഖ്', theme='faq', opener='docs',
 cap_ml='പെയ്മെന്റ് ഗേറ്റ്\u200cവേ ലഭിക്കാൻ പാൻ, ബാങ്ക്, രജിസ്ട്രേഷൻ രേഖകളിലെ പേരുകൾ ഒരേപോലെ ആയിരിക്കണം. വ്യത്യാസങ്ങൾ വന്നാൽ അപേക്ഷ വൈകാം.',
 cap_en='Ensure name consistency across PAN, bank, and registration documents for smooth payment gateway KYC.',
 cap_mg='ഗേറ്റ്\u200cവേ കെവൈസിക്ക് പേരുകൾ ഒരേപോലെ വേണോ? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

desk('pgk005', 'new_company_pg', 'A', 'സത്യം പറ, പുതിയ കമ്പനിക്ക്\nഗേറ്റ്\u200cവേ കിട്ടാൻ എംഒഎ വേണോ?', [('W', 'wide', 'സത്യം പറ, പുതിയ കമ്പനിക്ക് ഗേറ്റ്\u200cവേ കിട്ടാൻ എംഒഎ വേണോ?'), ('K', 'react:shock', 'ആവശ്യമാണ്. പുതിയ നിയമപ്രകാരം ഇൻകോർപ്പരേഷൻ രേഖകളും എംഒഎയും വേണം.'), ('W', 'close', 'കമ്പനി പുതിയതാണെങ്കിലും ഇതൊക്കെ വേണമെന്നുണ്ടോ?'), ('K', 'panel:docs', 'സതീശൻ കമ്പനിയുടെ പാൻ കാർഡും ഇൻകോർപ്പരേഷൻ രേഖകളും തയ്യാറാക്കി.'), ('K', 'panel:office', 'കമ്പനിയുടെ എംഒഎയും എഒഎയും ഒപ്പം ബോർഡ് റെസല്യൂഷനും നൽകി.'), ('W', 'think:laptop', 'കമ്പനി രേഖകൾ എല്ലാം ഒരു ഫോൾഡറിൽ എടുത്ത് വെക്കണം.'), ('K', 'panel:approved', 'സ്ഥാപനത്തിന്റെ പേരിൽ തന്നെയുള്ള സെറ്റിൽമെന്റ് ബാങ്ക് അക്കൗണ്ടും നൽകി.'), ('K', 'panel:scale', 'പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ള യുബിഒ പ്രഖ്യാപനവും നൽകി.'), ('W', 'gag:shake', 'ഈ പുതിയ രേഖകൾ ഒക്കെ തിരഞ്ഞു പിടിക്കാൻ നല്ല പാടാണല്ലോ!'), ('K', 'wide', 'തുടക്കത്തിൽ കൃത്യമായി കൊടുത്താൽ പിന്നീട് തടസ്സങ്ങൾ ഒഴിവാക്കാം.'), ('W', 'close', 'ഞാൻ ആവശ്യമായ രേഖകൾ എല്ലാം എടുത്തു വെക്കാം.')],
 'രേഖകൾ കൃത്യം,\nഗേറ്റ്\u200cവേ റെഡി!', topics.CTAS['pg'][0], example='സതീശൻ', theme='faq', opener='office',
 cap_ml='പുതിയ കമ്പനിക്ക് പെയ്മെന്റ് ഗേറ്റ്\u200cവേ കെവൈസിക്ക് ഇൻകോർപ്പരേഷൻ രേഖകൾ, എംഒഎ, എഒഎ എന്നിവ ആവശ്യമാണ്.',
 cap_en='Private limited companies need incorporation records, MOA, AOA for payment gateway KYC.',
 cap_mg='പുതിയ കമ്പനിക്ക് ഗേറ്റ്\u200cവേ രേഖകൾ എന്തൊക്കെ? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും')

