# gtm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd129', 'first_customers', 'A', 'office', 'എല്ലാവർക്കും സാധനം വിൽക്കാൻ നോക്കിയാൽ\nകച്ചവടം നടക്കില്ല!', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ ഉപഭോക്താവ് ആരാണെന്ന് കമ്പനിയുടെ GTM പ്ലാനിൽ വ്യക്തമായിരിക്കണം.'), ('V', 'V', 'നേഹ, തുടക്കത്തിൽ ഒരു കൂട്ടം ആളുകളെ മാത്രം ലക്ഷ്യമിട്ടാൽ മതിയോ?'), ('A', 'A', 'അതെ, ഒരു കൃത്യമായ ആളുകളെ കണ്ടുപിടിച്ച് അവരുടെ പ്രശ്നം പരിഹരിക്കുകയാണ് ആദ്യം വേണ്ടത്.'), ('V', 'wide', 'ലക്ഷ്യം കൃത്യമാണെങ്കിൽ ആദ്യ വിപണനം വളരെ എളുപ്പമാകും.')],
 'കൃത്യമായ കസ്റ്റമറെ\nആദ്യം കണ്ടെത്തൂ!', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='കച്ചവടം തുടങ്ങുമ്പോൾ എല്ലാവരെയും ഒരുപോലെ ലക്ഷ്യമിടുന്നത് തിരിച്ചടിയാകും. നിങ്ങളുടെ ഉൽപ്പന്നം ആദ്യം വേണ്ടത് ആർക്കാണ് എന്ന് വ്യക്തമായി കണ്ടെത്തുകയാണ് Go-to-Market പ്ലാനിൽ ചെയ്യേണ്ടത്. ഒരു പ്രത്യേക മേഖലയിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കുന്നത് ബിസിനസ്സ് വേഗത്തിൽ വളർത്താൻ സഹായിക്കും. നിങ്ങളുടെ ആദ്യ കസ്റ്റമർ ആരാണ്?',
 cap_en='Targeting everyone from day one can fail your business launch. A solid GTM plan defines your exact ideal initial customer segment. Focus on solving one problem for one niche before expanding. Who is your target customer?',
 cap_mg='Kachavatam thudangumbol ellavareyum oru pole lakshyamidunnath thirichadikhyaam. Ningalude product aadhayam vendath aarkkaanennu GTM planil vyakthamakkuk. Ningalude aadhya customer aaraan?')

duo('jmd130', 'b2b_service_gtm', 'B', 'rooftop', 'സെയിൽസ് ടീമിനെ വച്ച്\nതുടക്കത്തിൽ വിൽപ്പന നടത്താമോ?', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ്സിന്റെ ആദ്യ വിൽപ്പന സ്ഥാപകൻ തന്നെ നേരിട്ട് നടത്തുന്നതാണ് നല്ലത്.'), ('V', 'V', 'ആര്യേ, ഏജന്റുമാരെയോ സെയിൽസ് ടീമിനെയോ വച്ചാൽ പോരേ?'), ('A', 'A', 'ആദ്യ വിൽപനയിൽ കസ്റ്റമറുടെ സംശയങ്ങളും എതിർപ്പുകളും ഉടമ തന്നെ നേരിട്ട് മനസ്സിലാക്കണം.'), ('V', 'wide', 'അതിനുശേഷം മാത്രമേ മികച്ച സെയിൽസ് സ്ക്രിപ്റ്റ് ഉണ്ടാക്കാൻ സാധിക്കൂ.')],
 'ആദ്യ വിൽപന\nസ്ഥാപകൻ തന്നെ ചെയ്യണം!', topics.CTAS['gtm'][1], theme='faq',
 cap_ml='കമ്പനി തുടങ്ങുമ്പോൾ ആദ്യ വിൽപ്പനകൾ സ്ഥാപകൻ തന്നെ നേരിട്ട് ചെയ്യുന്നതാണ് ബിസിനസ് പഠിക്കാൻ നല്ലത്. കസ്റ്റമറുടെ സംശയങ്ങൾ നേരിട്ട് കേൾക്കുമ്പോൾ മാത്രമേ കൂടുതൽ മെച്ചപ്പെടാൻ സാധിക്കൂ. പിന്നീട് ടീമിനെ ഏൽപ്പിക്കുന്നതാണ് ശരിയായ രീതി. നിങ്ങളുടെ ആദ്യ വിൽപന നിങ്ങൾ തന്നെയാണോ ചെയ്തത്?',
 cap_en='First sales should always be founder-led. Handling initial prospects directly helps you understand true objections and value points. You can build a solid script and hire sales teams later. Did you handle your first sales call yourself?',
 cap_mg='Business thudangumbol aadhya sales sthaapakan thanne nerittu cheyyunnathaannu nallath. Customerude samshayangal nerittu kettathinu shesham maathram teamine aelppikkuka. Ningalude aadhya sale aaraan cheythath?')

duo('jmd132', 'd2c_launch', 'A', 'library', 'എല്ലാ വഴികളിലും ഒരേസമയം\nപരസ്യം നൽകാൻ ഇറങ്ങരുത്!', [('A', 'wide', 'അനൂപേ, വിൽപനയ്ക്ക് തുടക്കത്തിൽ ഒരു പ്രധാന ചാനൽ മാത്രം തിരഞ്ഞെടുത്ത് പരീക്ഷിക്കുക.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇൻസ്റ്റാഗ്രാമും ഗൂഗിളും വാട്സ്ആപ്പും ഒന്നിച്ച് പരീക്ഷിച്ചാൽ പോരേ?'), ('A', 'A', 'ഇല്ല, പണം ഒരുമിച്ച് ചെലവാക്കാതെ ഒരു വഴി ജയിച്ച ശേഷം അടുത്തതിലേക്ക് പോകാം.'), ('V', 'wide', 'ഒരു ചാനൽ ശരിയായി പ്രവർത്തിച്ചാൽ കച്ചവടം എളുപ്പമാകും.')],
 'ഒരു വഴി ആദ്യം\nവ്യക്തമായി വിജയിപ്പിക്കൂ!', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='കച്ചവടത്തിന്റെ ആദ്യ ഘട്ടത്തിൽ എല്ലാ വിപണന മാർഗ്ഗങ്ങളിലും ഒരേ സമയം പണം ചെലവാക്കരുത്. ആദ്യം ഒരു ചാനൽ (ഉദാഹരണത്തിന് ഇൻസ്റ്റാഗ്രാം അല്ലെങ്കിൽ വാട്സ്ആപ്പ്) കൃത്യമായി പരീക്ഷിച്ച് വിജയിപ്പിക്കുക. അതിനുശേഷം മറ്റ് വഴികളിലേക്ക് കടക്കാം. നിങ്ങൾ ആദ്യം ഏത് മാർഗ്ഗമാണ് തിരഞ്ഞെടുക്കുന്നത്?',
 cap_en='Testing all marketing channels at once drains focus and budget fast. Master ONE primary sales channel first, such as direct calls or Instagram. Once that turns profitable, expand into secondary channels. Which single sales channel are you starting with?',
 cap_mg='Kachavathathinte thudakkathil ellaa marketing channellukalilum orumichu panam mudakkarrutha. Aadhyam oru main channel maathram thirannetutha parikshikkuka. Ningal aadhyam aethu channel aannu use cheyyunnath?')

duo('jmd133', 'first_customers', 'A', 'beach', 'നാട് മുഴുവൻ പരസ്യം നൽകും മുൻപ്\nചെറുതായി തുടങ്ങൂ!', [('A', 'wide', 'നിഖിലേ, വലിയ തുക പരസ്യത്തിന് നൽകുന്നതിന് മുൻപ് ചെറിയൊരു സ്ഥലത്ത് ബിസിനസ്സ് ടെസ്റ്റ് ചെയ്യുക.'), ('V', 'V', 'ദിവ്യേ, തുടക്കത്തിലേ വലിയ രീതിയിൽ ലോഞ്ച് ചെയ്യുന്നതല്ലേ നല്ലത്?'), ('A', 'A', 'ഒരു നഗരത്തിലോ ചെറിയ വിപണിയിലോ ആദ്യം വിറ്റ് പാഠങ്ങൾ മനസ്സിലാക്കണം.'), ('V', 'wide', 'തെറ്റുകൾ തിരുത്തിയ ശേഷം വലിയ രീതിയിൽ ബിസിനസ്സ് വിപുലീകരിക്കാം.')],
 'പുതിയ ബിസിനസ്സ് തുടങ്ങുന്ന\nസുഹൃത്തിന് ഇത് അയക്കൂ!', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='വലിയ തുക പരസ്യങ്ങൾക്കായി ചെലവഴിക്കുന്നതിന് മുൻപ് ഒരു ചെറിയ സ്ഥലത്ത് ബിസിനസ്സ് ടെസ്റ്റ് ചെയ്യുന്നതാണ് ബുദ്ധി. അവിടെ നിന്നുള്ള പാഠങ്ങൾ വച്ച് തെറ്റുകൾ തിരുത്തിയ ശേഷം വലിയ വിപണിയിലേക്ക് ഇറങ്ങാം. പുതിയ ബിസിനസ്സ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Launch small in one concentrated market before spending money on widespread advertising everywhere. Test your workflow and fix early issues first, then expand confidently. Send this to a friend who is starting a new business!',
 cap_mg='Valiya thukaparasyangalikkaayi chelavazhikkunnathinu munpu cheru sthalathu business test cheyyuka. തെറ്റുകൾ thiruthiya shesham valiya marketilekku pokuka. Puthiya business thudangunna suhruthinu ee video ayachu kodukku!')

duo('jmt134', 'b2b_service_gtm', 'B', 'classroom', '3 കാര്യം: പുതിയ കസ്റ്റമറെ പിടിക്കാൻ\nഇത് ശ്രദ്ധിക്കണം!', [('A', 'wide', 'ആദർശേ, ആദ്യത്തെ കസ്റ്റമർ ആരെന്ന് കൃത്യമായി നിശ്ചയിക്കുക എന്നതാണ് ഒന്നാമത്തെ കാര്യം.'), ('V', 'V', 'നിമ്മീ, രണ്ടാമതായി അവർ ഏറ്റവും കൂടുതൽ സമയം ചെലവഴിക്കുന്ന ഒരു ചാനൽ തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'മൂന്നാമതായി ആദ്യ വിൽപന സ്ഥാപകൻ തന്നെ നേരിട്ട് നടത്തി സ്ക്രിപ്റ്റ് തയാറാക്കുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിച്ചാൽ കച്ചവടം വേഗത്തിൽ വിജയിപ്പിക്കാം.')],
 'പ്ലാൻ കൃത്യമെങ്കിൽ\nകച്ചവടം എളുപ്പമാകും!', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='പുതിയ ബിസിനസ്സ് തുടങ്ങുമ്പോൾ കസ്റ്റമറെ കണ്ടെത്താൻ ഈ 3 കാര്യങ്ങൾ ഓർക്കുക: 1. നിങ്ങളുടെ കൃത്യമായ കസ്റ്റമറെ മാത്രം തിരഞ്ഞെടുക്കുക, 2. ഒരു പ്രധാന ചാനലിൽ മാത്രം ആദ്യം ശ്രദ്ധിക്കുക, 3. ആദ്യ വിൽപ്പന സ്ഥാപകൻ തന്നെ നേരിട്ട് നടത്തുക. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇത് പരീക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='3 essential steps for winning initial customers: 1. Pick one narrow target audience, 2. Focus on one single acquisition channel first, 3. Lead initial sales directly as a founder. Have you tried these steps for your business?',
 cap_mg='Puthiya business thudangumbol 3 kaaryangal orkkuka: 1. Exact customer maathram thiranjedukkuka, 2. Oru main channelil maathram aadhyam dhyanam kodukkuka, 3. Aadhya sale founder nerittu cheyyuka. Eevath ningal try cheytho?')

