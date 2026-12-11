# gtm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd032', 'first_customers', 'B', 'home', 'എല്ലാവർക്കും വിൽക്കാൻ നോക്കിയാൽ\nഒരാളും വാങ്ങില്ല', [('A', 'wide', 'അരുണേ, നമ്മുടെ ഈ പുതിയ പ്രോട്ടീൻ പൗഡർ ആര് വാങ്ങും?'), ('V', 'V', 'സ്നേഹേ, ജിമ്മിൽ പോകുന്ന എല്ലാവർക്കും ഇത് കൊടുക്കാം.'), ('A', 'A', 'അതല്ല, കൊച്ചിയിലെ മാരത്തൺ ഓട്ടക്കാരെ മാത്രം ആദ്യം നോക്കൂ.'), ('V', 'wide', 'ഒറ്റ ഗ്രൂപ്പിൽ ഫോക്കസ് ചെയ്താൽ കസ്റ്റമറെ വേഗം കിട്ടും.')],
 'ഒരു ഗ്രൂപ്പ് മാത്രം\nആദ്യം പിടിക്കുക', topics.CTAS['gtm'][1], theme='faq',
 cap_ml='ബിസിനസ് തുടങ്ങുമ്പോൾ എല്ലാവരെയും കസ്റ്റമർ ആക്കാൻ നോക്കരുത്. ഒരു പ്രത്യേക സ്ഥലത്തെ ഒരു ചെറിയ ഗ്രൂപ്പിനെ മാത്രം ആദ്യം ലക്ഷ്യം വെക്കൂ. ഇത് നിങ്ങളുടെ ലോഞ്ച് എളുപ്പമാക്കും. ആദ്യ സെയിൽസ് നടക്കാൻ ഇത് സഹായിക്കുമോ?',
 cap_en="Don't try to sell to everyone at once when starting. Focus on one specific niche in one city first. This makes your initial launch much easier. Will this help you get your first sales?",
 cap_mg='Business thudangumpol ellavareyum customer aakkan nokkaruth. Oru prathyeka sthalathe oru cheriya groupine mathram aadyam lakshyam vekkoo. Ithu ningalude launch eluppamaakkum. Aadhya sales nadakkan ithu sahayikkumo?')

duo('jmd033', 'distributor_route', 'A', 'office', 'ഡിസ്ട്രിബ്യൂട്ടർക്ക് ലാഭം ഇല്ലാതെ\nകടകളിൽ സാധനം എത്തില്ല', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ സോപ്പ് എല്ലാ കടയിലും എത്താൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'നേഹ, ഡിസ്ട്രിബ്യൂട്ടർക്ക് കൊടുക്കേണ്ട മാർജിൻ കണക്കാക്കിയിട്ടുണ്ടോ?'), ('A', 'A', 'കസ്റ്റമർ കൊടുക്കുന്ന വിലയിൽ നിന്ന് അവരുടെ വിഹിതം മാറ്റണം.'), ('V', 'wide', 'അവർക്ക് ലാഭമുണ്ടെങ്കിൽ മാത്രമേ നമ്മുടെ സാധനം വിൽക്കൂ.')],
 'പാർട്ണർമാരുടെ ലാഭം\nആദ്യം ഉറപ്പാക്കൂ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='ഡിസ്ട്രിബ്യൂട്ടർ വഴിയാണ് വിൽക്കുന്നതെങ്കിൽ അവർക്കുള്ള മാർജിൻ കൃത്യമായി നൽകണം. എംആർപി നിശ്ചയിക്കുമ്പോൾ അവരുടെ ലാഭം കൂടി ഉൾപ്പെടുത്തുക. നിങ്ങളുടെ പ്രോഡക്റ്റ് കടകളിൽ എത്തിയോ?',
 cap_en='Ensure a fair margin for distributors if you are selling through them. Always calculate their share when fixing the MRP. Has your product reached the shops yet?',
 cap_mg='Distributor vazhiyaanu vilkkunnathenkil avarkkulla margin krithyamayi nalkanam. MRP nishchayikkumpol avarude laabham koodi ulppeduthuka. Ningalude product kadakalil ethiyo?')

duo('jmd034', 'local_shop_gtm', 'B', 'metro', 'പരസ്യം തുടങ്ങും മുമ്പ്\nഗൂഗിൾ മാപ്പിൽ കടയിട്ടോ?', [('A', 'wide', 'കിരണേ, കട തുറന്നു, ഇനി പത്രത്തിൽ പരസ്യം നൽകാം.'), ('V', 'V', 'അഞ്ജലീ, അതിന് മുമ്പ് ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ തുടങ്ങിയോ?'), ('A', 'A', 'ആളുകൾ സെർച്ച് ചെയ്യുമ്പോൾ നമ്മുടെ കട അവിടെ കാണണം.'), ('V', 'wide', 'ലോക്കൽ സെർച്ച് വഴിയാണ് കൂടുതൽ പേരും വരുന്നത്.')],
 'മാപ്പിൽ ഇടൂ\nകസ്റ്റമർ വരട്ടെ', topics.CTAS['gtm'][1], theme='new',
 cap_ml='ലോക്കൽ ബിസിനസ് തുടങ്ങുന്നവർ ആദ്യം ചെയ്യേണ്ടത് ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ തുടങ്ങുകയാണ്. ആളുകൾ അടുത്തുള്ള കടകൾക്കായി സെർച്ച് ചെയ്യുമ്പോൾ നിങ്ങളെ കണ്ടെത്താൻ ഇത് സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ് മാപ്പിൽ ഉണ്ടോ?',
 cap_en='The first step for a local business is setting up a Google Business Profile. This helps people find you when they search for nearby shops. Is your business on the map?',
 cap_mg='Local business thudangunnavar aadyam cheyyendath Google Business Profile thudangukayaanu. Aalukal aduthulla kadakalkkayi search cheyyumpol ningale kandethan ithu sahayikkum. Ningalude business map-il undo?')

duo('jmd035', 'b2b_service_gtm', 'A', 'classroom', 'ബോസിനെ കാണാതെ\nബിസിനസ് ഡീൽ നടക്കില്ല', [('A', 'wide', 'ആദർശേ, കമ്പനിയിലെ സ്റ്റാഫിന് എന്റെ സർവീസ് ഇഷ്ടമായി.'), ('V', 'V', 'നിമ്മീ, പക്ഷേ പണം നൽകേണ്ടത് അവരല്ലല്ലോ?'), ('A', 'A', 'തീരുമാനമെടുക്കുന്ന ആളെ കണ്ടെത്തി നേരിട്ട് സംസാരിക്കണം.'), ('V', 'wide', 'ആരാണ് ഡെസിഷൻ മേക്കർ എന്ന് ആദ്യം നോക്കൂ.')],
 'തീരുമാനമെടുക്കുന്ന ആളെ\nനേരിട്ട് കാണുക', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='ബിടുബി ബിസിനസിൽ സർവീസ് ഉപയോഗിക്കുന്ന ആളും പണം നൽകാൻ അനുമതി നൽകുന്ന ആളും വേറെയാകാം. യഥാർത്ഥ തീരുമാനമെടുക്കുന്ന ആളെ കണ്ടെത്തി പ്ലാൻ അവതരിപ്പിക്കുക. നിങ്ങൾ ആരെയാണ് ആദ്യം സമീപിക്കുന്നത്?',
 cap_en='In B2B, the user and the decision-maker are often different. Find the person who approves the payment and pitch to them directly. Who are you approaching first?',
 cap_mg='B2B business-il service upayogikkunna aalum panam nalkaan anumathi nalkunna aalum vereyaakaam. Yathartha theerumaanamedukkunna aale kandethi plan avatharippikkuka. Ningal aareyannu aadyam samipeekkunnath?')

duo('jmd036', 'd2c_launch', 'A', 'rooftop', 'ഫൗണ്ടർ വിൽക്കാതെ\nസെയിൽസ് ടീമിനെ വെക്കരുത്', [('A', 'wide', 'ശ്യാമേ, ആദ്യം തന്നെ നല്ലൊരു സെയിൽസ് ടീമിനെ എടുക്കണം.'), ('V', 'V', 'ആര്യേ, വേണ്ട, ആദ്യം നിങ്ങൾ തന്നെ വിറ്റ് നോക്കൂ.'), ('A', 'A', 'കസ്റ്റമറുടെ സംശയങ്ങൾ അറിഞ്ഞാലേ സ്ക്രിപ്റ്റ് ഉണ്ടാക്കാൻ പറ്റൂ.'), ('V', 'wide', 'ഫൗണ്ടർ വിറ്റ് പഠിച്ച ശേഷം ടീമിനെ വെക്കാം.')],
 'ആദ്യം നിങ്ങൾ\nപിന്നെ ടീം', topics.CTAS['gtm'][1], theme='faq',
 cap_ml='ആദ്യത്തെ കുറച്ച് വിൽപനകൾ ഫൗണ്ടർ തന്നെ നേരിട്ട് നടത്തണം. കസ്റ്റമർ ചോദിക്കുന്ന ചോദ്യങ്ങൾ മനസ്സിലാക്കി ഒരു സെയിൽസ് സ്ക്രിപ്റ്റ് തയ്യാറാക്കിയ ശേഷം മാത്രം ടീമിനെ നിയമിക്കുക. നിങ്ങൾ നേരിട്ട് വിൽക്കാൻ തയ്യാറാണോ?',
 cap_en='Founders should handle the first few sales themselves. Understand customer objections and create a sales script before hiring a team. Are you ready to sell directly?',
 cap_mg='Aadhyathe kurach vilpanakal founder thanne nerittu nadathanam. Customer chodikkunna chodyangal manassilaakki oru sales script thayyarakkhiya shesham mathram teamine niyamikkuka. Ningal nerittu vilkkan thayyarano?')

duo('jmd037', 'first_customers', 'A', 'beach', 'ഗൾഫിലുള്ള സഹോദരന്\nഇതൊന്ന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'നിഖിലേ, നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ എല്ലാം റെഡിയായി.'), ('V', 'V', 'ദിവ്യേ, ആദ്യം എവിടെയാണ് ലോഞ്ച് ചെയ്യുന്നത്?'), ('A', 'A', 'പാലക്കാട് ഒരു ഏരിയയിൽ മാത്രം ആദ്യം തുടങ്ങാം.'), ('V', 'wide', 'ചെറിയ രീതിയിൽ തുടങ്ങി പതിയെ വളരുന്നതാണ് നല്ലത്.')],
 'ഈ വീഡിയോ നിന്റെ\nഅക്കന് അയക്കൂ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='നാട്ടിൽ പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർക്ക് ഈ ടിപ്പ് ഉപകാരപ്പെടും. വലിയ പരസ്യങ്ങൾ നൽകുന്നതിന് മുമ്പ് ഒരു ചെറിയ സ്ഥലത്ത് ലോഞ്ച് ചെയ്യുക. ഈ വീഡിയോ നാട്ടിൽ വരാൻ നിൽക്കുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='This tip is useful for those planning to start a business back home. Launch in a small area before spending on big ads. Send this video to someone who is planning to return.',
 cap_mg='Naattil puthiya business thudangan aagrahikkunnavarkku ee tip upakarappedum. Valiya parasyangal nalkunnathinu mumpu oru cheriya sthalathu launch cheyyuka. Ee video naattil varan nilkkunnavarkku ayachu kodukkoo.')

duo('jmt038', 'first_customers', 'A', 'library', '3 കാര്യം:\nബിസിനസ് ലോഞ്ച് ചെയ്യാൻ', [('A', 'wide', 'അനൂപേ, ലോഞ്ച് ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ആദ്യം ഒരു ചെറിയ നിഷ് മാത്രം തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'പിന്നെ അവർ കൂടുതലായി ഉപയോഗിക്കുന്ന ചാനൽ നോക്കുക.'), ('V', 'wide', 'വാട്സ്ആപ്പ് ഗ്രൂപ്പുകളോ ഇൻസ്റ്റഗ്രാമോ ആദ്യം പരീക്ഷിക്കാം.')],
 'ചെറുതായി തുടങ്ങൂ\nവലുതായി വളരൂ', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='ബിസിനസ് ലോഞ്ച് ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ ഇവയാണ്. നിഷ് തിരഞ്ഞെടുക്കുക, ശരിയായ ചാനൽ കണ്ടെത്തുക, ചെറിയ രീതിയിൽ തുടങ്ങുക. ഇതിൽ ഏതാണ് നിങ്ങൾ ആദ്യം ചെയ്യാൻ പോകുന്നത്?',
 cap_en='Here are three things to keep in mind when launching a business. Choose a niche, find the right channel, and start small. Which one will you do first?',
 cap_mg='Business launch cheyyumpol shraddhikkenda moonnu kaaryangal ivayaanu. Niche thiranjedukkuka, shariyaaya channel kandethuka, cheriya reethiyil thudanguka. Ithil ethannu ningal aadyam cheyyan pokunnath?')

