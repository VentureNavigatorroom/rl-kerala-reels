# idea: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd356', 'marketplace_idea', 'A', 'metro', 'ആപ്പ് പണിയാൻ \nപണം കൊടുക്കും മുൻപ് \nഇത് കേൾക്കൂ', [('A', 'wide', 'കിരണേ, മാർക്കറ്റ്പ്ലേസ് ഐഡിയക്ക് ആപ്പ് നിർമ്മിക്കാൻ പണം റെഡിയാക്കി വെച്ചിട്ടുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ആദ്യത്തെ പത്ത് ഓർഡർ എങ്കിലും ആപ്പില്ലാതെ കിട്ടുമോ എന്ന് നോക്കിയോ?'), ('A', 'A', 'ഇല്ല, ആപ്പ് വന്നാലല്ലേ കസ്റ്റമർക്ക് വിശ്വസിച്ച് സാധനം വാങ്ങാൻ പറ്റൂ?'), ('V', 'wide', 'വാട്സ്ആപ്പ് വഴി സാധനം എത്തിച്ച് ഡിമാൻഡ് ഉണ്ടെന്ന് ആദ്യം ഉറപ്പിക്കണം.')],
 'ഓർഡർ വന്നാൽ \nആപ്പ് പണിയാം', topics.CTAS['idea'][1], theme='crm',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ബിസിനസ് തുടങ്ങുമ്പോൾ ആദ്യം ആപ്പ് നിർമ്മിക്കേണ്ടതില്ല. വാട്സ്ആപ്പ് വഴിയോ സോഷ്യൽ മീഡിയ വഴിയോ ആദ്യത്തെ ഓർഡറുകൾ നേടി ഐഡിയ വാലിഡേറ്റ് ചെയ്യുക. കസ്റ്റമർക്ക് നിങ്ങളുടെ സർവീസ് ആവശ്യമുണ്ടോ എന്ന് ആദ്യം അറിയണ്ടേ?',
 cap_en="Don't build an app for your marketplace idea right away. Test the demand first by getting your first few orders manually via WhatsApp or social media. Does the customer actually need your service?",
 cap_mg='Marketplace business thudangumpol adyam app nirmikkendathilla. WhatsApp vazhiyo social media vazhiyo adyathe orders nedi idea validate cheyyuka. Customerkku ningalude service avashyamundo ennu adyam ariyande?')

duo('ivd358', 'occasion_products', 'B', 'home', 'ഗിഫ്റ്റ് ബിസിനസ്: \nനിങ്ങൾ തോൽക്കുന്നത് \nഇവിടെയാണ്', [('A', 'wide', 'അരുണേ, ഗിഫ്റ്റ് ബിസിനസിൽ ഓർഡർ വരുന്നുണ്ട്, പക്ഷെ ലാഭം ഒന്നും കാണുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, ഒരു കസ്റ്റമറെ കിട്ടാൻ ചെലവാക്കുന്ന പണം ഓർഡർ ലാഭത്തേക്കാൾ കൂടുതലാണോ?'), ('A', 'A', 'അത് ഞാൻ നോക്കിയിട്ടില്ല, ഓർഡർ കിട്ടുന്നതല്ലേ ഏറ്റവും വലിയ കാര്യം?'), ('V', 'wide', 'ഒരിക്കൽ വാങ്ങിയവർ വീണ്ടും വരുന്നുണ്ടോ എന്ന് നോക്കി ലാഭം കണക്കാക്കണം.')],
 'റിപ്പീറ്റ് ഓർഡർ \nവിജയം നിശ്ചയിക്കും', topics.CTAS['idea'][0], theme='new',
 cap_ml='ഗിഫ്റ്റ് ബിസിനസ് പോലുള്ള മേഖലകളിൽ ഒരിക്കൽ വാങ്ങിയ കസ്റ്റമർ വീണ്ടും വരുന്നുണ്ടോ എന്നത് വളരെ പ്രധാനമാണ്. ഒരു കസ്റ്റമറെ കിട്ടാനുള്ള ചെലവും ആ ഓർഡറിൽ നിന്നുള്ള ലാഭവും തമ്മിലുള്ള വ്യത്യാസം കൃത്യമായി കണക്കാക്കുന്നുണ്ടോ? നിങ്ങളുടെ ബിസിനസിൽ റിപ്പീറ്റ് കസ്റ്റമേഴ്സ് ഉണ്ടോ?',
 cap_en='In gift businesses, repeat customers are key. Track the cost of acquiring a customer against the profit from their order. Do you have repeat customers in your business?',
 cap_mg='Gift business polulla mekhalakalil orikkal vangiya customer veendum varunnundo ennath valare pradhanamanu. Oru customere kittanulla chelavum aa orderil ninnulla labhavum thammilulla vyathyasam krithyamayi kanakakkunnundo?')

duo('ivd360', 'career_switch', 'B', 'beach', 'ബിസിനസ് തുടങ്ങാൻ \nആദ്യത്തെ സ്റ്റെപ്പ് \nഇതാണ്', [('A', 'wide', 'നിഖിലേ, പുതിയ ബിസിനസ് തുടങ്ങണം, വലിയ കമ്പനി രജിസ്ട്രേഷൻ ഒക്കെ വേണോ?'), ('V', 'V', 'ദിവ്യേ, ആദ്യ ഘട്ടത്തിൽ ആധാറും പാൻ കാർഡും വെച്ച് ഉദ്യം രജിസ്ട്രേഷൻ മാത്രം മതി.'), ('A', 'A', 'ഇത് ഫ്രീ ആണോ? ഇതിന് വേറെ നിയമപരമായ ബാധ്യതകൾ ഉണ്ടോ?'), ('V', 'wide', 'സർക്കാർ പോർട്ടലിൽ ഫ്രീ ആണ്, പക്ഷെ ബാധ്യതകൾ ഉടമയുടെ പേരിൽ ആയിരിക്കും.')],
 'ഉദ്യം കൊണ്ട് \nതുടങ്ങാം', topics.CTAS['idea'][0], theme='new',
 cap_ml='ബിസിനസ് തുടങ്ങാൻ ആദ്യം തന്നെ വലിയ കമ്പനി രജിസ്ട്രേഷൻ ആവശ്യമില്ല. ഉദ്യം എന്ന ഫ്രീ സർക്കാർ രജിസ്ട്രേഷൻ ഉപയോഗിച്ച് നിങ്ങൾക്ക് ബിസിനസ് ടെസ്റ്റ് ചെയ്യാം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ? ഈ വീഡിയോ നിങ്ങളുടെ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en="You don't need a complex company registration to start. Use the free Udyam registration to test your business idea first. Want to know more? Send this video to a friend who wants to start a business.",
 cap_mg='Business thudangan adyam thanne valiya company registration avashyamilla. Udyam enna free sarkar registration upayogichu ningalkku business test cheyyam. Ithinekkurichu kooduthal ariyano? Ee video ningalude business thudangan agrahikkunna suhruthinu ayachu kodukkoo.')

duo('ivd361', 'marketplace_idea', 'A', 'library', 'കസ്റ്റമറോ സപ്ലയറോ? \nആരാണ് കൂടുതൽ \nപ്രധാനപ്പെട്ടത്?', [('A', 'wide', 'അനൂപേ, സപ്ലയറെ കിട്ടാൻ എളുപ്പമാണ്, പക്ഷെ കസ്റ്റമറെ കിട്ടുന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഏത് വശമാണ് മാനേജ് ചെയ്യാൻ കൂടുതൽ പ്രയാസമെന്ന് ആദ്യം കണ്ടെത്തണം.'), ('A', 'A', 'രണ്ടും പ്രധാനമല്ലേ? എങ്ങനെയാണ് ഇത് ടെസ്റ്റ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'റിയൽ ഓർഡറുകൾ എടുത്ത് നോക്കിയാൽ എവിടെയാണ് തടസ്സമെന്ന് മനസ്സിലാകും.')],
 'തടസ്സങ്ങൾ നോക്കി \nമാറ്റം വരുത്താം', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഒരു ബിസിനസിൽ കസ്റ്റമറെ കണ്ടെത്താനാണോ അതോ വിശ്വസിക്കാവുന്ന സപ്ലയറെ കണ്ടെത്താനാണോ കൂടുതൽ പ്രയാസമെന്ന് തിരിച്ചറിയുക. ഇത് മനസ്സിലാക്കാൻ ചെറിയ രീതിയിൽ ബിസിനസ് ചെയ്ത് നോക്കിയാൽ മതി. നിങ്ങളുടെ ബിസിനസിൽ ഏത് വശമാണ് കടുപ്പം?',
 cap_en='Identify which side is harder to manage: finding customers or finding reliable suppliers. Testing your business on a small scale will give you the answer. Which side is tougher for you?',
 cap_mg='Oru businessil customere kandethanano atho vishwasikkavunna suppliere kandethanano kooduthal prayasamennu thirichariyuka. Ithu manassilakkan cheriya reethiyil business cheythu nokkiyal mathi. Ningalude businessil ethu vashamanu kaduppam?')

duo('ivd362', 'build_first', 'B', 'classroom', 'പണം മുടക്കും മുമ്പ് \nവാല്യുവേഷൻ നോക്കുന്നത് \nഎങ്ങനെ?', [('A', 'wide', 'ആദർശേ, ബിസിനസ് ഐഡിയയുടെ വാല്യുവേഷൻ നോക്കി ഇൻവെസ്റ്ററെ കാണണം.'), ('V', 'V', 'നിമ്മീ, വരുമാനം ഇല്ലാത്തപ്പോൾ പ്രൊജക്ഷനും മാർക്കറ്റും നോക്കിയാണ് ഇത് ചെയ്യുന്നത്.'), ('A', 'A', 'CA നൽകുന്ന വാല്യുവേഷൻ റിപ്പോർട്ട് മാത്രം മതിയോ?'), ('V', 'wide', 'അതെ, പക്ഷെ ഇത് ഓരോ ആവശ്യത്തിനും സമയത്തിനും അനുസരിച്ച് മാറും.')],
 'കൃത്യമായ വാല്യുവേഷൻ \nപിന്തുണ നൽകും', topics.CTAS['idea'][0], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങുന്ന ഘട്ടത്തിൽ വരുമാനം ഇല്ലെങ്കിലും പ്രൊജക്ഷനുകൾ അടിസ്ഥാനമാക്കി വാല്യുവേഷൻ കണക്കാക്കാം. ഇൻവെസ്റ്റർമാരുമായി സംസാരിക്കാൻ ഒരു CA നൽകുന്ന റിപ്പോർട്ട് സഹായിക്കും. വാല്യുവേഷനെക്കുറിച്ച് എന്ത് സംശയമാണ് ഉള്ളത്?',
 cap_en='Even without revenue, you can estimate valuation based on projections and market size. A valuation report from a CA can support your early investor talks. What are your doubts regarding valuation?',
 cap_mg='Business thudangunna ghattathil varumanam illengilum projections adisthanamaakki valuation kanakakkalam. Investorumarayi samsarikkan oru CA nalkunna report sahayikkum. Valuationekkurchu enthu samshayamannu ullath?')

