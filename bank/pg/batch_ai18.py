# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd084', 'new_company_pg', 'B', 'library', 'പുതിയ കമ്പനിക്ക് ഗേറ്റ്\u200cവേ കെവൈസി', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്തു, ഉടൻ ഗേറ്റ്\u200cവേ എടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്തൊക്കെ രേഖകൾ ആണ് പ്രധാനമായും വേണ്ടത്?'), ('A', 'A', 'കമ്പനി പാൻ, സിഐഎൻ, എംഒഎ, എഒഎ എന്നിവ വേണം.'), ('V', 'wide', 'ഡയറക്ടർമാരുടെ വിവരങ്ങളും കൃത്യമായി നൽകണം.')],
 'രേഖകൾ എല്ലാം ഒരു\nഫോൾഡറിൽ സൂക്ഷിക്കുക', topics.CTAS['pg'][1], theme='crm',
 cap_ml='പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കാൻ കമ്പനി പാനും ഇൻകോർപ്പറേഷൻ രേഖകളും ആവശ്യമാണ്.\nഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep your company incorporation documents and PAN ready for payment gateway verification.',
 cap_mg='Puthiya private limited companykku payment gateway edukkan company panum incorporation രേഖകളും avashyamanu.\nEe vivaram koottukarkku ayachu kodukkoo.')

duo('pgd086', 'app_founder_pg', 'A', 'metro', 'വീഡിയോ കെവൈസി ഇന്ന് വൈകിട്ട്', [('A', 'wide', 'കിരണേ, വീഡിയോ കെവൈസിക്ക് മെയിൽ വന്നിട്ടുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, എന്തൊക്കെ കാര്യങ്ങൾ ആണ് കയ്യിൽ കരുതേണ്ടത്?'), ('A', 'A', 'അടിസ്ഥാന തിരിച്ചറിയൽ രേഖകൾ കയ്യിൽ വേണം.'), ('V', 'wide', 'സിക്യുസി രേഖകൾ ഉണ്ടെങ്കിൽ വേഗത്തിൽ കഴിയും.')],
 'വീഡിയോ കോളിന് മുൻപ്\nരേഖകൾ തയ്യാറാക്കുക', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വീഡിയോ കെവൈസി സമയത്ത് ആവശ്യമായ രേഖകൾ കയ്യിൽ കരുതുക.\nഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep your identity and address proofs ready before attending the video KYC for payment gateways.',
 cap_mg='Payment gateway video KYC samayathu avashyamaya രേഖകൾ kayil karuthuka.\nEe vivaram koottukarkku ayachu kodukkoo.')

duo('pgd087', 'service_pro_pg', 'A', 'gym', 'ഗേറ്റ്\u200cവേ അപേക്ഷ നിരസിച്ചു', [('A', 'wide', 'ജസ്റ്റിനേ, പെട്ടെന്ന് ഗേറ്റ്\u200cവേ അപേക്ഷ റിജക്റ്റ് ആയി.'), ('V', 'V', 'റിയാ, കാരണം എന്താണെന്ന് അറിയാതെ കുഴങ്ങുന്നു.'), ('A', 'A', 'ആദ്യം നോക്കേണ്ടത് പേര് തമ്മിലുള്ള വ്യത്യാസമാണ്.'), ('V', 'wide', 'രേഖകളിലെ വിവരങ്ങൾ ഒത്തു നോക്കുക.')],
 'തെറ്റുകൾ തിരുത്തി\nവീണ്ടും അപേക്ഷിക്കുക', topics.CTAS['pg'][0], theme='crm',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ അപേക്ഷ നിരസിക്കപ്പെട്ടാൽ രേഖകളിലെ വിവരങ്ങളും പേരും പരിശോധിക്കുക.\nഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Check for name mismatches and document errors if your payment gateway application is rejected.',
 cap_mg='Payment gateway abpeksha nirasikkappettal രേഖകളile vivarangalum perum parisodikkuka.\nEe vivaram koottukarkku ayachu kodukkoo.')

duo('pgd088', 'proprietor_pg', 'A', 'home', 'പത്ത് ശതമാനത്തിന് മുകളിലുള്ള ഓഹരി', [('A', 'wide', 'അരുണേ, ഉടമസ്ഥരുടെ വിവരങ്ങൾ നൽകാൻ പറയുന്നു.'), ('V', 'V', 'സ്നേഹേ, ആരുടെയൊക്കെ രേഖകൾ ആണ് അപ്\u200cലോഡ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'പത്ത് ശതമാനത്തിന് മേൽ ഓഹരി ഉള്ളവർ വേണം.'), ('V', 'wide', 'യുബിഒ ഡിക്ലറേഷൻ കൃത്യമായി നൽകുക.')],
 'ഉടമസ്ഥരുടെ വിവരങ്ങൾ\nകൃത്യമായി നൽകുക', topics.CTAS['pg'][1], theme='new',
 cap_ml='ഗേറ്റ്\u200cവേ കെവൈസി സമയത്ത് പ്രധാന ഉടമസ്ഥരുടെ വിവരങ്ങളും ഡിക്ലറേഷനും നൽകേണ്ടതുണ്ട്.\nഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Submit accurate beneficial owner declarations for stakeholders holding above ten percent.',
 cap_mg='Gateway KYC samayathu pradhana udamastharude vivarangalum declarationum nalkendathundu.\nEe vivaram koottukarkku ayachu kodukkoo.')

toon('pgx16', 'online_seller_pg', 'B', {'A': 'ഫഹദ്', 'B': 'അപ്പൂപ്പൻ'}, 'പേര് മാറുന്നു,\nഗേറ്റ്\u200cവേ തടയുന്നു.\nഎവിടെ തെറ്റി?', [('A', 'പെയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക് കൊടുത്ത പേര് വ്യത്യാസമായി.'), ('B', 'അനഘേ, പാൻ കാർഡ്, ബാങ്ക് അക്കൗണ്ട്, പിന്നെ രജിസ്ട്രേഷൻ രേഖ ഇവയിലെല്ലാം പേര് കൃത്യമായി ഒരേ പോലെ ആയിരിക്കണം.'), ('A', 'അത് പ്രശ്നമാകുമോ അപ്പൂപ്പാ?'), ('B', 'തീർച്ചയായും, പേരിൽ ചെറിയ വ്യത്യാസം ഉണ്ടായാൽ പോലും അനുമതി വൈകുകയോ തടയപ്പെടുകയോ ചെയ്യാം.')],
 {'title': 'പേരുകളുടെ പൊരുത്തം', 'rows': [('ആദ്യം', 'പാൻ കാർഡ് പേര്'), ('രണ്ടാമത്', 'ബാങ്ക് അക്കൗണ്ട് പേര്'), ('മൂന്നാമത്', 'രജിസ്ട്രേഷൻ പേര്')], 'total': ('ആകെ', 'ഒരേ പേര് ഉറപ്പാക്കുക')},
 ['പാൻ, ബാങ്ക്, രജിസ്ട്രേഷൻ എന്നിവയിലെ പേര് ഒരേ പോലെ ആയിരിക്കണം.', 'പേരിലെ വ്യത്യാസം അപേക്ഷ വൈകാനോ തടയാനോ കാരണമാകാം.'],
 'പേരുകൾ പരിശോധിക്കൂ,\nഗേറ്റ്\u200cവേ എളുപ്പമാക്കൂ.', topics.CTAS['pg'][1], mentor='B', series='ഫഹദിന്റെ ഓൺലൈൻ കട', ep=16, next='കമ്പനിക്ക് ഗേറ്റ്\u200cവേ കിട്ടാൻ പ്രത്യേക രേഖകൾ എന്തൊക്കെയാണ്?', scene='shop', theme='faq',
 cap_ml='ഫഹദിന്റെ ഓൺലൈൻ കട, എപ്പിസോഡ് 16: പെയ്\u200cമെന്റ് ഗേറ്റ്\u200cവേ KYC-ക്ക് PAN, ബാങ്ക് അക്കൗണ്ട്, രജിസ്ട്രേഷൻ എന്നിവയിലെ പേര് ഒരുപോലെ ആയിരിക്കണം. പേരിൽ വ്യത്യാസം വന്നാൽ എന്തൊക്കെ പ്രശ്നങ്ങൾ ഉണ്ടാകാം എന്ന് നോക്കാം. നിങ്ങളുടെ ബിസിനസ് പേര് എല്ലാ രേഖകളിലും ഒരേപോലെയാണോ? അടുത്ത എപ്പിസോഡ് മിസ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Fahad's Online Shop, episode 16: The name on PAN, bank account, and registration must match for payment gateway KYC. Let's see how mismatched names can delay activation. Is your business name identical across all documents? Follow so you don't miss the next episode.",
 cap_mg='Fahadinte Online Kada, episode 16: Payment gateway KYC-yil PAN, bank account, registration ennivayile peru orupole aayirikanam. Peru maariyirunnal enthokke prashnam varum enn nokkaam. Follow cheyyoo.')

