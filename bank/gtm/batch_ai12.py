# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd091', 'local_shop_gtm', 'B', 'office', 'ഗൂഗിളിൽ കട കാണാനില്ലെന്ന് പരാതി.', [('A', 'wide', 'രാഹുലേ, ഗൂഗിളിൽ പരതിയാൽ നമ്മുടെ കട കാണുന്നില്ല.'), ('V', 'V', 'നേഹ, ആളുകൾ എങ്ങനെ കട കണ്ടെത്തുമെന്ന് ചിന്തിച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ വഴി ലോക്കൽ തിരച്ചിലിൽ കയറാം.'), ('V', 'wide', 'റിവ്യൂകളും വാട്സാപ്പ് ലിസ്റ്റും കൂടെക്കൂട്ടുക.')],
 'ലോക്കൽ കടകൾക്ക്\nഗൂഗിൾ പ്രൊഫൈൽ അത്യാവശ്യം', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ലോക്കൽ കസ്റ്റമർമാർക്ക് എളുപ്പത്തിൽ കണ്ടെത്താൻ ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ സഹായിക്കും. നിങ്ങളുടെ കട ഓൺലൈനിൽ ഉണ്ടോ?',
 cap_en='Help local customers find your shop easily with a Google Business Profile. Is your shop listed online?',
 cap_mg='Local customersinu pettennu kandethan Google Business Profile sahayamakum. Ningalude kada online undoo?')

duo('jmd092', 'b2b_service_gtm', 'A', 'metro', 'എല്ലാ ചാനലിലും ഒരേ ദിവസം പരസ്യം.', [('A', 'wide', 'കിരണേ, തുടക്കത്തിൽ തന്നെ എല്ലാ ചാനലിലും പരസ്യം കൊടുത്തു.'), ('V', 'V', 'അഞ്ജലീ, എന്നിട്ടും എവിടെ നിന്നാണ് ഓർഡർ വരുന്നതെന്ന് അറിയാമോ?'), ('A', 'A', 'ആദ്യം ഒരു പ്രധാന ചാനൽ മാത്രം പരീക്ഷിക്കുക.'), ('V', 'wide', 'ഫലം തരാത്ത ചാനലുകൾ ഉടൻ നിർത്തുക.')],
 'ഒരു ചാനൽ നോക്കൂ\nഫലം കണ്ടറിഞ്ഞ് വളരൂ', topics.CTAS['gtm'][0], theme='new',
 cap_ml='എല്ലാ ചാനലിലും ഒരുമിച്ച് ഇറങ്ങാതെ ഒന്ന് പരീക്ഷിച്ചു നോക്കൂ. ഏത് ചാനലാണ് നിങ്ങൾക്ക് ഏറ്റവും ഉപകാരപ്പെട്ടത്?',
 cap_en="Don't spend on every channel at once. Test one main channel first and see what works.",
 cap_mg='Ella channelilum orumichu irangathe onnu parikshichu nookku. Ethu channel aanu nalla phalam tharunnathu?')

duo('jmd094', 'd2c_launch', 'A', 'library', 'ആദ്യ വിൽപ്പന സ്വന്തമായി ചെയ്തോ?', [('A', 'wide', 'അനൂപേ, ആദ്യത്തെ സെയിൽസ് എങ്ങനെ ചെയ്യും എന്ന് ടെൻഷൻ.'), ('V', 'V', 'ഗ്രീഷ്മേ, ആളുകൾ എന്തിനാണ് വാങ്ങാത്തതെന്ന് മനസ്സിലായോ?'), ('A', 'A', 'സ്ഥാപകൻ തന്നെ നേരിട്ട് വിറ്റ് അനുഭവങ്ങൾ പഠിക്കണം.'), ('V', 'wide', 'ആദ്യ വിൽപ്പനയ്ക്ക് ശേഷം സെയിൽസ് സ്ക്രിപ്റ്റ് ഉണ്ടാക്കാം.')],
 'നേരിട്ടുള്ള വിൽപ്പന\nവലിയ പാഠങ്ങൾ തരും', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='ആദ്യ വിൽപ്പന സ്ഥാപകൻ തന്നെ നേരിട്ട് ചെയ്യുന്നതാണ് നല്ലത്. കസ്റ്റമർമാരുടെ ചോദ്യങ്ങൾ നേരിട്ട് മനസ്സിലാക്കൂ.',
 cap_en='Founder-led sales help you learn customer objections firsthand. Have you tried selling directly?',
 cap_mg='Aadyathe vilpana sthapanakan thanne nerittu cheyyunnathanu nallathu. Customerude chodyangal manassilakkukoo?')

duo('jmd095', 'first_customers', 'B', 'home', 'പിച്ച് ഡെക്കിൽ GTM സ്ലൈഡ് ഉണ്ടോ?', [('A', 'wide', 'അരുണേ, ബാങ്കുകളും നിക്ഷേപകരും GTM സ്ലൈഡ് ചോദിക്കുന്നുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, എന്താണ് ഈ പ്ലാനിൽ കൃത്യമായി കാണിക്കേണ്ടത്?'), ('A', 'A', 'ആദ്യ കസ്റ്റമറും പ്രധാന ചാനലും അതിൽ വേണം.'), ('V', 'wide', 'ഇതുണ്ടെങ്കിൽ പ്രൊജക്റ്റ് റിപ്പോർട്ട് വ്യക്തമാകും.')],
 'പ്രൊജക്റ്റ് റിപ്പോർട്ടിൽ\nGTM പ്രധാനമാണ്', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='നിക്ഷേപകർക്കും ബാങ്കുകൾക്കും GTM പ്ലാൻ കാണാൻ താല്പര്യമുണ്ട്. നിങ്ങളുടെ പ്രൊജക്റ്റ് റിപ്പോർട്ടിൽ ഇത് ഉൾപ്പെടുത്തിയിട്ടുണ്ടോ?',
 cap_en='Investors and banks look for a GTM plan in project reports. Is yours ready?',
 cap_mg='Investorsum bankukalum GTM plan kaanan thalpparyam undu. Ningalude project reportil ithu undoo?')

duo('jmd096', 'local_shop_gtm', 'A', 'hospital', 'കട തുടങ്ങാൻ ഇരിക്കുന്ന സുഹൃത്തിന്', [('A', 'wide', 'ജോസഫേ, പുതിയ കട തുടങ്ങാൻ പോകുന്ന സുഹൃത്തിനെ അറിയാമോ?'), ('V', 'V', 'ലക്ഷ്മീ, അയാൾക്ക് ഈ വിവരം അയച്ചുകൊടുക്കണം.'), ('A', 'A', 'ചെറുതായി തുടങ്ങി ഒരൊറ്റ സ്ഥലത്ത് ശ്രദ്ധ കേന്ദ്രീകരിക്കൂ.'), ('V', 'wide', 'ആദ്യ കസ്റ്റമറെ കൃത്യമായി കണ്ടെത്താൻ സഹായിക്കൂ.')],
 'പുതിയൊരു സംരംഭം തുടങ്ങുന്ന\nചങ്ങാതിക്ക് അയച്ചു കൊടുക്കൂ', topics.CTAS['gtm'][0], theme='new',
 cap_ml='പുതിയതായി ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ. പുതിയ സംരംഭങ്ങൾ തുടങ്ങുന്ന ആരെങ്കിലും നിങ്ങളുടെ കൂടെയുണ്ടോ?',
 cap_en='Send this video to a friend who is starting a new business. Who do you know that needs to see this?',
 cap_mg='Puthiyayi business thudangannu thayar edukkunna suhruthinu ee video aychu kodukkoo. Aaraanu ningalude koode ulla suhruth?')

