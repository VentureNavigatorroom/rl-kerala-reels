# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd101', 'proprietor_pg', 'B', 'office', 'കടയുടെ പേരും ബാങ്ക് പേരും\nവ്യത്യാസമാണോ?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ പണം വാങ്ങാൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വേണം.'), ('V', 'V', 'നേഹ, അതിന് കെവൈസി ചെയ്യുമ്പോൾ തടസ്സം വരുമോ?'), ('A', 'A', 'പാൻ കാർഡും ബാങ്ക് അക്കൗണ്ടും പേര് ഒരേപോലെ വേണം.'), ('V', 'wide', 'വ്യത്യാസം വന്നാൽ അക്കൗണ്ട് ആക്റ്റിവേഷൻ വൈകും.')],
 'പേര് ഒരേപോലെ നോക്കുക\nതടസ്സമില്ലാതെ പണം വാങ്ങാം', topics.CTAS['pg'][0], theme='crm',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ പേരും രേഖകളും തമ്മിൽ വ്യത്യാസം ഉണ്ടാകാൻ പാടില്ല. ബാങ്ക് അക്കൗണ്ടും പാൻ കാർഡും ഒരേ പേരിലാണോ?',
 cap_en='Check if your business name matches your bank account and PAN before applying for a payment gateway KYC.',
 cap_mg='Online payment gateway kiyc-ku bank account-um pan card-um orre peryil ayirikkanam.')

duo('pgd102', 'new_company_pg', 'B', 'library', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ഗേറ്റ്\u200cവേ\nരേഖകൾ', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനിക്ക് ഓൺലൈൻ പേയ്മെന്റ് വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇതിന് എന്തൊക്കെ രേഖകൾ നൽകണം?'), ('A', 'A', 'ഇൻകോർപ്പറേഷൻ സർട്ടിഫിക്കറ്റും എംഒഎയും വേണം.'), ('V', 'wide', 'കൂടാതെ ബോർഡ് റെസല്യൂഷനും നൽകേണ്ടതുണ്ട്.')],
 'രേഖകൾ തയ്യാറാക്കി വെക്കുക\nഎളുപ്പത്തിൽ കെവൈസി തീർക്കാം', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കെവൈസി ചെയ്യുമ്പോൾ ഇൻകോർപ്പറേഷൻ രേഖകളും എംഒഎയും ആവശ്യമാണ്.',
 cap_en='Private limited companies need incorporation records and MOA for payment gateway KYC verification.',
 cap_mg='Private limited company payment gateway kiyc-ku incorporation record-um moa-um venam.')

duo('pgd104', 'online_seller_pg', 'A', 'home', 'വെബ്സൈറ്റ് പോളിസി പേജ് ഇനി\nനിർബന്ധമില്ലേ?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ വിൽപ്പനയ്ക്കായി ഗേറ്റ്\u200cവേ നോക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, പോളിസി പേജുകൾ ഒക്കെ എഴുതി വെക്കണോ?'), ('A', 'A', 'ചില പ്രധാന ഗേറ്റ്\u200cവേകളിൽ ഇത് ചോദിക്കാറില്ല.'), ('V', 'wide', 'എന്നാൽ ആപ്പ് അല്ലെങ്കിൽ വെബ്സൈറ്റ് വിവരം വേണം.')],
 'വെബ്സൈറ്റ് വിവരങ്ങൾ നൽകുക\nകെവൈസി എളുപ്പമാക്കാം', topics.CTAS['pg'][1], theme='crm',
 cap_ml='ചില പ്രമുഖ പേയ്മെന്റ് ഗേറ്റ്\u200cവേകളിൽ ഓൺബോർഡിങ് സമയത്ത് പോളിസി പേജുകൾ ഇപ്പോൾ നിർബന്ധമില്ല.',
 cap_en='Some major payment gateways no longer require detailed policy pages at the time of onboarding.',
 cap_mg='Sila payment gateway-kalil onboarding samayathu policy pages ippo nirbandhamilla.')

duo('pgd105', 'service_pro_pg', 'A', 'classroom', 'കെവൈസി വേഗത്തിലാക്കാൻ സി കെ വൈ സി', [('A', 'wide', 'ആദർശേ, ഓൺലൈൻ പണം വാങ്ങാൻ അക്കൗണ്ട് വേണം.'), ('V', 'V', 'നിമ്മീ, പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വൈകാൻ കാരണമെന്താണ്?'), ('A', 'A', 'മുമ്പുള്ള രേഖകൾ ഉണ്ടെങ്കിൽ വേഗത്തിൽ നടക്കും.'), ('V', 'wide', 'അല്ലെങ്കിൽ വീഡിയോ കെവൈസി ചെയ്യേണ്ടി വരും.')],
 'രേഖകൾ പരിശോധിക്കുക\nവൈകാതെ അംഗീകാരം നേടാം', topics.CTAS['pg'][0], theme='faq',
 cap_ml='നിലവിലുള്ള സി കെ വൈ സി രേഖകൾ ഉണ്ടെങ്കിൽ പേയ്മെന്റ് ഗേറ്റ്\u200cവേ ആക്റ്റിവേഷൻ വേഗത്തിൽ നടക്കും.',
 cap_en='Existing CKYC records can make your payment gateway activation process much faster.',
 cap_mg='Nilavilula ckyc records undengil payment gateway activation vegathil nadakkum.')

duo('pgt106', 'proprietor_pg', 'B', 'metro', '3 കാര്യം: ഗേറ്റ്\u200cവേ കെവൈസി രേഖകൾ', [('A', 'wide', 'കിരണേ, കടയ്ക്കായി പേയ്മെന്റ് ഗേറ്റ്\u200cവേ എടുക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, എന്തൊക്കെ രേഖകളാണ് പ്രധാനമായി വേണ്ടത്?'), ('A', 'A', 'തിരിച്ചറിയൽ രേഖയും ബിസിനസ് പ്രൂഫും വേണം.'), ('V', 'wide', 'കൂടാതെ ബിസിനസ് പേരിൽ ബാങ്ക് അക്കൗണ്ടും വേണം.')],
 'രേഖകൾ തയ്യാറാക്കുക\nബിസിനസ് വളർത്തുക', topics.CTAS['pg'][1], theme='tip',
 cap_ml='പ്രൊപ്രൈറ്റർ ബിസിനസുകൾക്ക് പേയ്മെന്റ് ഗേറ്റ്\u200cവേ കിട്ടാൻ ഐഡന്റിറ്റി പ്രൂഫും ബിസിനസ് രേഖകളും ബാങ്ക് അക്കൗണ്ടും വേണം.',
 cap_en='Proprietors need identity proof, business proof and a business bank account for payment gateway KYC.',
 cap_mg='Proprietor business-ku payment gateway kittan identity proofum business documents-um venam.')

duo('pgd107', 'new_company_pg', 'B', 'office', 'കമ്പനിയുടെ സെറ്റിൽമെന്റ് അക്കൗണ്ട്', [('A', 'wide', 'രാഹുലേ, കമ്പനി അക്കൗണ്ടിലേക്ക് പണം വരണം.'), ('V', 'V', 'നേഹ, വ്യക്തിയുടെ അക്കൗണ്ട് നൽകിയാൽ എന്ത് നടക്കും?'), ('A', 'A', 'സെറ്റിൽമെന്റ് അക്കൗണ്ട് സ്ഥാപനത്തിന്റെ പേരിൽ വേണം.'), ('V', 'wide', 'വ്യത്യാസം വന്നാൽ അപേക്ഷ നിരസിക്കപ്പെടും.')],
 'സ്ഥാപനത്തിന്റെ അക്കൗണ്ട് നൽകുക\nതടസ്സങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['pg'][0], theme='crm',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്\u200cവേ വഴിയുള്ള പണം വരാനായി സെറ്റിൽമെന്റ് അക്കൗണ്ട് തീർച്ചയായും ബിസിനസിന്റെ പേരിൽ തന്നെ ആയിരിക്കണം.',
 cap_en='The settlement bank account must be in the exact name of the business entity for payouts.',
 cap_mg='Settlement bank account thirchayum business-ude peryil thanne ayirikkam.')

