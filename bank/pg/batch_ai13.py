# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd065', 'proprietor_pg', 'A', 'office', 'ഓൺലൈൻ പെയ്മെന്റിനായി\nരേഖകൾ നൽകുമ്പോൾ\nതെറ്റ് വരുത്താറുള്ളത് എന്തുകൊണ്ട്?', [('A', 'wide', 'രാഹുലേ, കടയുടെ പാനും ബാങ്കും വേറെ പേരിൽ കൊടുത്തു.'), ('V', 'V', 'നേഹ, അത് ഗേറ്റ്\u200cവേ പരിശോധനയിൽ തടസ്സമാകുമോ?'), ('A', 'A', 'തീർച്ചയായും, എല്ലാ രേഖകളിലെയും പേര് ഒരേപോലെ വേണം.'), ('V', 'wide', 'കൃത്യമായ പേരുവിവരങ്ങൾ നൽകിയാൽ കാലതാമസം ഒഴിവാക്കാം.')],
 'പേരിലെ ചെറിയ വ്യത്യാസം\nഅനുമതി വൈകിപ്പിക്കും', topics.CTAS['pg'][1], theme='faq',
 cap_ml='ഓൺലൈൻ പെയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്കായി രേഖകൾ സമർപ്പിക്കുമ്പോൾ പേര് കൃത്യമായിരിക്കണം. പാൻ കാർഡും ബാങ്ക് അക്കൗണ്ടും രജിസ്ട്രേഷനും ഒരേ പേരിൽ തന്നെ ആയിരിക്കണം.',
 cap_en='Make sure your name matches across all business documents when setting up online payment gateways to avoid delays.',
 cap_mg='Online payment gateway-kkayi documents submit cheyyumpol name match cheyyunnathengane ennariyuka.')

duo('pgd066', 'new_company_pg', 'A', 'library', 'പുതിയ കമ്പനിക്ക് ഗേറ്റ്\u200cവേ\nKYC ചെയ്യുമ്പോൾ ഈ\nതെറ്റ് വരുത്തരുത്', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്ത് ഉടൻ ഗേറ്റ്\u200cവേ എടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നിട്ട് എന്തുകൊണ്ട് അപേക്ഷ നിരസിച്ചു?'), ('A', 'A', 'സ്ഥാപനത്തിന്റെ സെറ്റിൽമെന്റ് അക്കൗണ്ട് കമ്പനിയുടെ പേരിൽ തന്നെ വേണം.'), ('V', 'wide', 'വ്യക്തിഗത അക്കൗണ്ട് കൊടുത്താൽ അംഗീകാരം കിട്ടില്ല.')],
 'ബിസിനസ് അക്കൗണ്ടിൽ തന്നെ\nസെറ്റിൽമെന്റ് നടത്തുക', topics.CTAS['pg'][1], theme='crm',
 cap_ml='പുതിയ കമ്പനികൾ ഓൺലൈൻ പെയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ സെറ്റിൽമെന്റ് അക്കൗണ്ട് കമ്പനിയുടെ ഔദ്യോഗിക പേരിൽ തന്നെ ആയിരിക്കണം.',
 cap_en="Always use a business bank account in the company's exact name for payment gateway settlements.",
 cap_mg='New company-kku payment gateway edukkumbol settlement account business name-il thanne aayirikkanam.')

duo('pgd067', 'app_founder_pg', 'B', 'rooftop', 'ആപ്പ് ലോഞ്ച് ചെയ്യുന്നതിന്\nമുമ്പ് ഗേറ്റ്\u200cവേ KYC\nശ്രദ്ധിക്കൂ', [('A', 'wide', 'ശ്യാമേ, ആപ്പ് ഇപ്പോഴും ടെസ്റ്റിംഗിലാണെന്ന് പറഞ്ഞു നോക്കി.'), ('V', 'V', 'ആര്യേ, എന്നിട്ടും ഗേറ്റ്\u200cവേ അധികൃതർ രേഖകൾ ചോദിക്കുന്നുണ്ടോ?'), ('A', 'A', 'അതെ, ആപ്പ് ലൈവ് ആകുന്നതിന് മുമ്പും ബിസിനസ് വിവരങ്ങൾ നൽകണം.'), ('V', 'wide', 'ഉടമസ്ഥരുടെ വിവരങ്ങളും കൃത്യമായി സമർപ്പിക്കേണ്ടതുണ്ട്.')],
 'മുഴുവൻ രേഖകളും തയ്യാറാക്കി\nമാത്രം അപേക്ഷിക്കുക', topics.CTAS['pg'][1], theme='new',
 cap_ml='ആപ്പ് നിർമ്മാണ ഘട്ടത്തിലാണെങ്കിലും പെയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്കുള്ള പ്രാരംഭ നടപടികൾക്ക് ആവശ്യമായ രേഖകൾ തയ്യാറാക്കി വെക്കുക.',
 cap_en='Keep your app and business documents ready before applying for online payment gateway integration.',
 cap_mg='App testing phase-il aanelum gateway-kkayulla documents ready cheythu vekkuka.')

duo('pgd068', 'service_pro_pg', 'B', 'home', 'വീഡിയോ KYC ചെയ്യുമ്പോൾ\nഈ കാര്യം ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, വീഡിയോ കോളിൽ ഒപ്പമുള്ള രേഖകൾ ചോദിച്ചു.'), ('V', 'V', 'സ്നേഹേ, എല്ലാ രേഖകളും കൈവശം ഉണ്ടായിട്ടും എന്തുകൊണ്ട് വൈകി?'), ('A', 'A', 'യഥാർത്ഥ പാൻ കാർഡും അഡ്രസ് പ്രൂഫും ഒപ്പമുണ്ടായിരിക്കണം.'), ('V', 'wide', 'വ്യക്തമായ വെളിച്ചത്തിൽ വേണം പരിശോധന നടത്താൻ.')],
 'വീഡിയോ കോളിന് മുമ്പ്\nരേഖകൾ പരിശോധിക്കുക', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പെയ്മെന്റ് ഗേറ്റ്\u200cവേ വീഡിയോ കെവൈസി സമയത്ത് ഒറിജിനൽ രേഖകളും കൃത്യമായ തിരിച്ചറിയൽ രേഖകളും കൈയിൽ കരുതുക.',
 cap_en='Keep your original identity and address proofs ready during video KYC verification.',
 cap_mg='Video KYC samayathu original documents kayyil karuthuka.')

duo('pgd069', 'online_seller_pg', 'B', 'metro', 'ഓൺലൈൻ വിൽപ്പനയ്ക്കായി\nഗേറ്റ്\u200cവേ എടുക്കുമ്പോൾ\nപൂജ്യം മുതൽ തുടരൂ', [('A', 'wide', 'കിരണേ, എല്ലാ രേഖകളും അയച്ചിട്ടും അനുമതി കിട്ടിയില്ല.'), ('V', 'V', 'അഞ്ജലീ, എവിടെയാണ് തെറ്റ് പറ്റിയതെന്ന് പരിശോധിച്ചോ?'), ('A', 'A', 'ഉടമസ്ഥരുടെ ശരിയായ വിവരങ്ങളും യു.ബി.ഒ ഡിക്ലറേഷനും നൽകണം.'), ('V', 'wide', 'പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ളവർ ഇത് നൽകണം.')],
 'ഉടമസ്ഥരുടെ വിവരങ്ങൾ\nകൃത്യമായി നൽകുക', topics.CTAS['pg'][1], theme='crm',
 cap_ml='ഓൺലൈൻ സ്റ്റോറുകൾക്കായി പെയ്മെന്റ് ഗേറ്റ്\u200cവേ സജ്ജമാക്കുമ്പോൾ കമ്പനി ഉടമകളുടെ കൃത്യമായ വിവരങ്ങളും ഡിക്ലറേഷനും നൽകേണ്ടതുണ്ട്.',
 cap_en='Provide accurate ultimate beneficial owner declarations while setting up payment gateways for online stores.',
 cap_mg='Online store-kkayi payment gateway edukkuvbol owner details correct aayi nalkuka.')

duo('pgd070', 'new_company_pg', 'A', 'gym', 'പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ്\nകമ്പനിക്ക് ഗേറ്റ്\u200cവേ\nഎടുക്കാൻ എന്ത് വേണം?', [('A', 'wide', 'ജസ്റ്റിനേ, കമ്പനിയുടെ സർട്ടിഫിക്കറ്റുകൾ മാത്രം പോരെയെന്ന് ചോദിച്ചു.'), ('V', 'V', 'റിയാ, പിന്നെ എന്തൊക്കെ രേഖകളാണ് പ്രധാനമായും വേണ്ടത്?'), ('A', 'A', 'കമ്പനി പാൻ, എം.ഒ.എ, എ.ഒ.എ, ബോർഡ് റെസല്യൂഷൻ വേണം.'), ('V', 'wide', 'പുതിയ നിയമപ്രകാരം ഈ രേഖകൾ നിർബന്ധമാണ്.')],
 'ആവശ്യമായ രേഖകൾ\nഒറ്റയാക്കി സൂക്ഷിക്കുക', topics.CTAS['pg'][0], theme='faq',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾ പെയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്കായി അപേക്ഷിക്കുമ്പോൾ ഇൻകോർപ്പറേഷൻ രേഖകളും മെമ്മോറാണ്ടവും ഒപ്പം വെക്കണം.',
 cap_en='Private limited companies need incorporation records and board resolutions for gateway setup.',
 cap_mg='Pvt Ltd company gateway-kkayi incorporation records and MOA AOA submit cheyyuka.')
