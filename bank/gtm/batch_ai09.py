# gtm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd070', 'local_shop_gtm', 'B', 'home', 'കടയുടെ ലോഞ്ചിന് ഗൂഗിൾ പ്രൊഫൈൽ', [('A', 'wide', 'അരുണേ, കടയുടെ ലോഞ്ചിന് ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ ആദ്യം തുടങ്ങണം.'), ('V', 'V', 'സ്നേഹേ, അത് ചെയ്താൽ അടുത്തുള്ള ആളുകൾ നമ്മളെ കണ്ടെത്തുമോ?'), ('A', 'A', 'കസ്റ്റമർമാർ അവിടെ റിവ്യൂ ഇടുമ്പോൾ കൂടുതൽ ആളുകൾ എത്തും.'), ('V', 'wide', 'ആദ്യം അടുത്തുള്ളവരെ ലക്ഷ്യം വെക്കൂ.')],
 'നാട്ടിൽ തുടങ്ങുമ്പോൾ\nആദ്യം ഗൂഗിൾ പ്രൊഫൈൽ', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='നാട്ടിൽ പുതിയൊരു കടയോ ബിസിനസ്സോ തുടങ്ങുമ്പോൾ ആദ്യം ചെയ്യേണ്ട കാര്യങ്ങളെക്കുറിച്ച് അറിയാം. ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ കൃത്യമായി സെറ്റ് ചെയ്താൽ പ്രാദേശിക കസ്റ്റമർമാരെ എളുപ്പത്തിൽ കണ്ടെത്താം. നിങ്ങളുടെ ജിടിഎം പ്ലാനിനെക്കുറിച്ച് കൂടുതൽ സംശയങ്ങളുണ്ടോ?',
 cap_en='Learn key steps for launching a local shop in Kerala. Setting up a Google Business Profile helps nearby customers find you easily. Want to structure your Go-To-Market strategy right?',
 cap_mg='Naattil puthiya kadayo business-o thudangumbol aadyam cheyyenda kaaryangale kurichu ariyaam. Google Business Profile krithyamayi set cheythaal local customers-ne eluppathil kandetham. Ningalude GTM plan-ne kurichu samshayangal undo?')

duo('jmd071', 'd2c_launch', 'B', 'office', 'ആദ്യ കസ്റ്റമറെ എങ്ങനെ കണ്ടെത്താം?', [('A', 'wide', 'രാഹുലേ, ബിസിനസിന്റെ ആദ്യ കസ്റ്റമറെ കണ്ടെത്താൻ ഒരു കൂട്ടരെ മാത്രം നോക്കൂ.'), ('V', 'V', 'നേഹ, എല്ലാവർക്കും വിറ്റാൽ കൂടുതൽ കച്ചവടം കിട്ടില്ലേ?'), ('A', 'A', 'ഒരു വലിയ പ്രശ്നമുള്ള ചെറിയ ഗ്രൂപ്പിൽ ആദ്യം വിൽക്കണം.'), ('V', 'wide', 'കൃത്യമായ ആളുകളെ കണ്ടെത്തി തുടങ്ങൂ.')],
 'എല്ലാവർക്കും വിൽക്കാതെ\nഒരാളിൽ തുടങ്ങൂ', topics.CTAS['gtm'][1], theme='faq',
 cap_ml='എല്ലാവരെയും ലക്ഷ്യമിട്ട് ബിസിനസ്സ് തുടങ്ങുന്നത് തുടക്കത്തിൽ തിരിച്ചടിയായേക്കാം. ഒരു പ്രത്യേക ഗ്രൂപ്പിന്റെ കൃത്യമായ പ്രശ്നം പരിഹരിച്ച് ആദ്യ കസ്റ്റമർമാരെ കണ്ടെത്തൂ. നിങ്ങളുടെ ഉൽപ്പന്നം ആർക്കാണ് ആദ്യം വേണ്ടതെന്ന് വ്യക്തതയുണ്ടോ?',
 cap_en='Targeting everyone from day one can slow down your business growth. Focus on a specific niche and solve one main problem for your first customers. Who is your target customer?',
 cap_mg='Ellaavareyum lakyamittu business thudangunnath thudakkathil thirichadiyaayaekkaam. Oru prathyeka group-inte krithyamaya prashnam pariharithu aadya customer-mare kandethoo. Ningalude product aarikkaanu aadyam vendath?')

duo('jmd072', 'distributor_route', 'B', 'metro', 'ഉൽപ്പന്നത്തിന്റെ MRP നിശ്ചയിക്കുമ്പോൾ', [('A', 'wide', 'കിരണേ, ഉൽപ്പന്നത്തിന്റെ MRP നിശ്ചയിക്കുമ്പോൾ വിതരണക്കാരുടെ വിഹിതം ആദ്യം മാറ്റിവെക്കണം.'), ('V', 'V', 'അഞ്ജലീ, കടക്കാർക്ക് പ്രത്യേകം കമ്മീഷൻ കൊടുക്കണോ?'), ('A', 'A', 'അവർക്ക് ലാഭം കിട്ടിയാലേ സാധനം മുൻനിരയിൽ വെക്കൂ.'), ('V', 'wide', 'വിപണിയിലെ കടക്കാരുടെ വിഹിതം മുൻകൂട്ടി കാണൂ.')],
 'കമ്മീഷൻ മാറ്റി\nഎംആർപി കണക്കാക്കൂ', topics.CTAS['gtm'][0], theme='new',
 cap_ml='ഉൽപ്പന്നങ്ങളുടെ വിപണനത്തിന് വിതരണക്കാരെയും കടകളെയും ആശ്രയിക്കുമ്പോൾ അവരുടെ വിഹിതം കൂടി കണക്കാക്കണം. ഷെൽഫ് വിലയിൽ നിന്ന് പിന്നോട്ട് കണക്കുകൂട്ടി വേണം നിങ്ങളുടെ മാർജിൻ നിശ്ചയിക്കാൻ. വിതരണ ശൃംഖലയെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='When pricing your product for retail channels, work backward from the shelf MRP to include distributor and shop margins. This ensures sustainable sales partnerships. Need clarity on distribution planning?',
 cap_mg='Product-inte retail channels-lekkull pricing set cheyyumbol distributor-marudeyum kadakaludeyum margin koodi kanakkaakkanam. Shelf price-il ninnum pinnottu kanakkootti margin nishchayikkaam. Distribution route-ne kurichu ariyaano?')

duo('jmd073', 'b2b_service_gtm', 'B', 'library', 'ആദ്യ കച്ചവടം ഫൗണ്ടർ ചെയ്യണം', [('A', 'wide', 'അനൂപേ, ബിസിനസിന്റെ ആദ്യ കച്ചവടം ഫൗണ്ടർ നേരിട്ട് തന്നെ ചെയ്യണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, സെയിൽസ് ടീമിനെ വച്ച് ചെയ്യിച്ചാൽ പോരേ?'), ('A', 'A', 'കസ്റ്റമറുടെ സംശയങ്ങൾ നേരിട്ടറിഞ്ഞാലേ നല്ല സെയിൽസ് സ്ക്രിപ്റ്റ് ഉണ്ടാകൂ.'), ('V', 'wide', 'തുടക്കത്തിൽ ഫൗണ്ടർ തന്നെ വിൽക്കണം.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='ബിസിനസ്സിലെ ആദ്യ വിൽപ്പനകൾ സ്ഥാപകൻ നേരിട്ട് നടത്തുന്നതാണ് ഏറ്റവും നല്ലത്. കസ്റ്റമറുടെ സംശയങ്ങളും ആവശ്യങ്ങളും നേരിട്ട് മനസ്സിലാക്കി മാറ്റങ്ങൾ വരുത്താൻ ഇത് സഹായിക്കും. പുതിയ ബിസിനസ്സ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Founder-led selling is crucial during the early stages of a business. It helps you understand customer objections firsthand and refine your sales strategy. Send this video to a friend starting a business.',
 cap_mg='Business-ile aadya sales sthaapakan nerittu nadathunnathaannu ettavum nallathu. Customer-inte samshayangal nerittu manassilakkaan ithu sahaayikkum. Puthiya business thudanganna ningalude koottukaaranu ee video ayachu kodukkoo.')

duo('jmd074', 'first_customers', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ പിച്ച് ഡെക്കിലെ ജിടിഎം', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ പിച്ച് ഡെക്കിൽ കസ്റ്റമറെ എങ്ങനെ കണ്ടെത്തുമെന്ന് വ്യക്തമാക്കണം.'), ('V', 'V', 'ആര്യേ, മാർക്കറ്റിന്റെ വലുപ്പം മാത്രം കാണിച്ചാൽ പോരേ?'), ('A', 'A', 'ആദ്യ കസ്റ്റമറെ നേടാൻ ഉപയോഗിക്കുന്ന ചാനലും രീതിയും എഴുതണം.'), ('V', 'wide', 'കൃത്യമായ വഴി പിച്ചിൽ കാണിക്കൂ.')],
 'പിച്ച് ഡെക്കിൽ\nവഴി വ്യക്തമാക്കൂ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ബാങ്ക് പ്രൊജക്റ്റ് റിപ്പോർട്ടുകളിലും ഇൻവെസ്റ്റർ പിച്ച് ഡെക്കുകളിലും ജിടിഎം ഭാഗത്തിന് വലിയ പ്രാധാന്യമുണ്ട്. കസ്റ്റമറെ നേടുന്ന വഴി കൃത്യമായി വിശദീകരിക്കുന്നത് വിശ്വാസ്യത കൂട്ടും. നിങ്ങളുടെ പിച്ച് ഡെക്ക് തയ്യാറാക്കാൻ സഹായം വേണോ?',
 cap_en='Investors and banks look for a clear Go-To-Market section in pitch decks and project reports. Specifying how you plan to acquire your first customers adds strong credibility. Need help shaping your GTM strategy?',
 cap_mg='Investors and bank project report-ukalil GTM section-nu valiya praadhaanyam undu. Customer-e kandethunna vazhi krithyamayi parayunnath vishwaasayatha koattum. Ningalude pitch deck ready aakaano?')

duo('jmd075', 'd2c_launch', 'A', 'beach', 'പരസ്യം നൽകുന്നതിന് മുമ്പ് ചെറിയ ലോഞ്ച്', [('A', 'wide', 'നിഖിലേ, പുതിയ പ്രൊഡക്റ്റ് പരസ്യം നൽകുന്നതിന് മുമ്പ് ഒരു സ്ഥലത്ത് മാത്രം ലോഞ്ച് ചെയ്യണം.'), ('V', 'V', 'ദിവ്യേ, എല്ലാ നാട്ടിലും ഒരേസമയം വിറ്റാൽ നല്ലതല്ലേ?'), ('A', 'A', 'ഒരു സ്ഥലത്ത് പരീക്ഷിച്ച് പോരായ്മകൾ മാറ്റിയ ശേഷം വലുതാക്കണം.'), ('V', 'wide', 'ചെറുതായി തുടങ്ങി പരീക്ഷിക്കൂ.')],
 'വലിയ പരസ്യത്തിന് മുമ്പ്\nചെറിയ ലോഞ്ച്', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='വൻതോതിൽ പരസ്യങ്ങൾ നൽകുന്നതിന് മുമ്പ് ഒരു ചെറിയ മാർക്കറ്റിൽ പ്രൊഡക്റ്റ് ടെസ്റ്റ് ചെയ്യുന്നത് നല്ലതാണ്. ഫീഡ്\u200cബാക്ക് എടുത്ത് മാറ്റങ്ങൾ വരുത്തിയ ശേഷം അടുത്ത വിപണിയിലേക്ക് കടക്കാം. ലോഞ്ച് പ്ലാനുകളെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Test your product small in one location before spending heavily on nationwide ads. Learning from initial feedback helps refine the offering for a larger launch. Planning your product launch?',
 cap_mg='Valiya thothil ads nalkunnathinu munpu cheriya market-il product test cheyyunnath nallathanu. Feedback eduthu maattangal varuthiya shesham next market-ilekku kadaakkaam. Launch plan-ne kurichu samshayangal undo?')

duo('jmt076', 'local_shop_gtm', 'B', 'classroom', '3 കാര്യം: കച്ചവടം കൂട്ടാൻ', [('A', 'wide', 'ആദർശേ, ബിസിനസിന്റെ കച്ചവടം കൂട്ടാൻ ഒരു വഴി മാത്രം ആദ്യം പരീക്ഷിക്കൂ.'), ('V', 'V', 'നിമ്മീ, വാട്ട്സ്ആപ്പും ഇൻസ്റ്റാഗ്രാമും ഒരുമിച്ച് നോക്കണോ?'), ('A', 'A', 'നന്നായി വർക്ക് ചെയ്യുന്ന ഒരു വഴിയിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കൂ.'), ('V', 'wide', 'ഫലം തരാത്ത വഴി മാറ്റൂ.')],
 'ഒരു ചാനൽ പിടിച്ച്\nമുന്നോട്ട് പോകൂ', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='എല്ലാ ചാനലുകളിലും ഒരേസമയം പണം ചെലവാക്കുന്നതിന് പകരം അനുയോജ്യമായ ഒന്ന് തിരഞ്ഞെടുത്ത് വിജയിപ്പിക്കൂ. കസ്റ്റമർമാരെ ലഭിക്കുന്ന വഴികൾ കൃത്യമായി ട്രാക്ക് ചെയ്ത് മാറ്റങ്ങൾ വരുത്തുക. മാർക്കറ്റിംഗ് ചാനലുകൾ എങ്ങനെ തിരഞ്ഞെടുക്കാം എന്ന് അറിയണോ?',
 cap_en='Focus on one primary channel first, like Google Business Profile or Instagram, before expanding everywhere. Track customer acquisition costs to know what works best. Want to optimize your marketing channels?',
 cap_mg='Ella channel-ilum ore samayam thudangunnathinu pakaram apt aaya onnu thiranjetuthu test cheyyoo. Customer-mare tharunna vazhikal track cheyth maattangal varuthu. Marketing channels thiranjedukkaan ariyaano?')

