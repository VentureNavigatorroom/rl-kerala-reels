# lean batch 03 (2 Dec, 19:17 refill): 8 3D reels. Facts only from topics.FACTS_LEAN. No statistics, no promised success or funding.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('lnd012', 'mvp_builder', 'A', 'office', 'കൺസിയർജ് എംവിപി?\nഅതെന്താ\nഹോട്ടൽ പരിപാടിയാണോ?', [('A', 'wide', 'രാഹുലേ, മെന്റർ പറഞ്ഞു: കൺസിയർജ് എംവിപി ചെയ്യൂ എന്ന്. അതെന്താ?'), ('V', 'V', 'നേഹ, ആദ്യ കസ്റ്റമർമാർക്ക് സർവീസ് നീ തന്നെ കൈകൊണ്ട് ചെയ്ത് കൊടുക്കുന്നതാണ്. സോഫ്റ്റ്‌വെയർ ഇല്ലാതെ.'), ('A', 'A', 'എന്റെ മീൽ പ്ലാൻ ആപ്പിന്?'), ('V', 'V', 'പത്ത് പേർക്ക് നീ തന്നെ വാട്സ്ആപ്പിൽ ആഴ്ചതോറും പ്ലാൻ അയക്ക്. അവർ പണം തരുന്നുണ്ടോ, തുടരുന്നുണ്ടോ എന്ന് നോക്ക്.'), ('A', 'wide', 'ആപ്പ് പിന്നെ.'), ('V', 'wide', 'ആദ്യം കൈ, പിന്നെ കോഡ്.')],
 'ആദ്യം കൈ,\nപിന്നെ കോഡ്', topics.CTA_LEAN, theme='faq',
 cap_ml='കൺസിയർജ് എംവിപി എന്നാൽ ആദ്യ കസ്റ്റമർമാർക്ക് സർവീസ് കൈകൊണ്ട് ചെയ്ത് കൊടുക്കുന്നതാണ്, സോഫ്റ്റ്‌വെയർ ഇല്ലാതെ. അവർ പണം തരുന്നുണ്ടോ, തുടരുന്നുണ്ടോ എന്ന് കണ്ടിട്ട് മാത്രം ആപ്പ് ഉണ്ടാക്കൂ. നിങ്ങളുടെ ഐഡിയ കൈകൊണ്ട് ചെയ്തു നോക്കാമോ?',
 cap_en="A concierge MVP means doing the service by hand for your first customers, with no software. Build the app only after you see them pay and keep using it. Could you run your idea by hand first?",
 cap_mg='Concierge MVP ennaal aadya customers-inu service kaikondu cheythu kodukkunnathaanu, software illaathe. Avar panam tharunnundo, thudarunnundo ennu kandittu maathram app undaakku. Ningalude idea kaikondu cheythu nokkaamo?')

duo('lnd013', 'interview_mistake', 'B', 'metro', 'നൂറ് പേർ കമന്റ്:\n"ഞാൻ വാങ്ങും"', [('A', 'wide', 'കിരണേ, എന്റെ ഹാൻഡ്മെയ്ഡ് മെഴുകുതിരി പോസ്റ്റിൽ നൂറ് പേർ എഴുതി, ഞാൻ വാങ്ങും എന്ന്.'), ('V', 'V', 'അഞ്ജലീ, എത്ര പേർ പണം അടച്ചു?'), ('A', 'A', 'മൂന്ന്.'), ('V', 'V', 'കമന്റും ലൈക്കും ദുർബലമായ സിഗ്നൽ. പണം, പ്രീ-ഓർഡർ, വീണ്ടും വാങ്ങൽ: ഇതാണ് ശക്തമായത്.'), ('A', 'wide', 'അപ്പോൾ എന്റെ ശരിക്കുള്ള നമ്പർ മൂന്ന്.'), ('V', 'wide', 'അവിടെ നിന്ന് തുടങ്ങാം.')],
 'വാക്കല്ല,\nപണമാണ് സിഗ്നൽ', topics.CTA_LEAN, theme='faq',
 cap_ml='"ഞാൻ വാങ്ങും" എന്ന കമന്റും ലൈക്കും ദുർബലമായ സിഗ്നൽ ആണ്. പണം അടച്ചവർ, പ്രീ-ഓർഡർ ചെയ്തവർ, വീണ്ടും വാങ്ങിയവർ: ഇതാണ് ശക്തമായ സിഗ്നൽ. നിങ്ങളുടെ ശരിക്കുള്ള നമ്പർ എത്ര?',
 cap_en="'I'll buy it' comments and likes are weak signals. People who paid, pre-ordered or bought again are the strong ones. What's your real number?",
 cap_mg='"Njan vaangum" enna comment-um like-um durbalamaaya signal aanu. Panam adachavar, pre-order cheythavar, veendum vaangiyavar: ithaanu shakthamaaya signal. Ningalude sharikkulla number ethra?')

duo('lnd014', 'pivot_point', 'A', 'office', 'ഇൻവെസ്റ്റർ ചോദിച്ചു:\nആരെങ്കിലും\nപണം തന്നോ?', [('A', 'wide', 'രാഹുലേ, പിച്ച് ഡെക്കിൽ എന്റെ ഐഡിയ മാത്രമേ ഉള്ളൂ. ടെസ്റ്റുകളൊന്നും ചേർത്തില്ല.'), ('V', 'V', 'നേഹ, നീ ചെയ്ത മൂന്ന് ടെസ്റ്റുകളുടെ ഫലം എവിടെ?'), ('A', 'A', 'ഒന്ന് പാസായില്ല, അത് കാണിക്കണോ?'), ('V', 'V', 'സത്യസന്ധമായി കാണിക്ക്: എന്ത് ടെസ്റ്റ് ചെയ്തു, പാസ് മാർക്ക് എന്തായിരുന്നു, എന്ത് കിട്ടി, എന്ത് മാറ്റി.'), ('A', 'wide', 'പഠിച്ചതും തെളിവാണ്.'), ('V', 'wide', 'സത്യമുള്ള നമ്പറുകൾ മാത്രം.')],
 'സത്യമുള്ള\nനമ്പറുകൾ', topics.CTA_LEAN, theme='faq',
 cap_ml='പിച്ച് ഡെക്കിൽ ഐഡിയ മാത്രം പോരാ. ചെയ്ത ടെസ്റ്റുകൾ സത്യസന്ധമായി കാണിക്കൂ: എന്ത് ടെസ്റ്റ്, എന്തായിരുന്നു പാസ് മാർക്ക്, എന്ത് കിട്ടി, അതിന് ശേഷം എന്ത് മാറ്റി. ഇത് ഫണ്ടിംഗ് ഉറപ്പാക്കില്ല, പക്ഷേ നിങ്ങൾ എങ്ങനെ പഠിക്കുന്നു എന്ന് കാണിക്കും. നിങ്ങളുടെ ഡെക്കിൽ ടെസ്റ്റുകൾ ഉണ്ടോ?',
 cap_en="An idea alone isn't enough in a pitch deck. Show your tests honestly: what you tested, the pass mark, what you got, what you changed after. It won't guarantee funding, but it shows how you learn. Are your tests in your deck?",
 cap_mg='Pitch deck-il idea maathram poraa. Cheytha tests sathyasandhamaayi kaanikku: enthu test, enthaayirunnu pass mark, enthu kitti, athinu shesham enthu maatti. Ithu funding urappaakkilla, pakshe ningal engane padikkunnu ennu kaanikkum. Ningalude deck-il tests undo?')

duo('lnd015', 'interview_mistake', 'B', 'metro', 'ടെസ്റ്റ് ചെയ്തത്\nസ്വന്തം\nവാട്സ്ആപ്പ് ഗ്രൂപ്പിൽ', [('A', 'wide', 'കിരണേ, കോളേജ് ഗ്രൂപ്പിൽ ഇട്ടു. ഒരുപാട് പേർ ഓർഡർ ചെയ്തു. പുറത്ത് ഇട്ടപ്പോൾ ആരുമില്ല.'), ('V', 'V', 'അഞ്ജലീ, ആ ഗ്രൂപ്പിലുള്ളവർ നിന്റെ കസ്റ്റമർമാരാണോ, കൂട്ടുകാരാണോ?'), ('A', 'A', 'കൂട്ടുകാർ... സഹായിക്കാൻ വാങ്ങിയതാവും.'), ('V', 'V', 'ടെസ്റ്റ് നിന്നെ അറിയാത്ത, ശരിക്കുള്ള കസ്റ്റമർമാരിൽ ചെയ്യണം. അപ്പോഴാണ് ഫലം സത്യമാകുന്നത്.'), ('A', 'wide', 'അറിയാത്തവർ വാങ്ങണം.'), ('V', 'wide', 'അതാണ് ശരിക്കുള്ള പരീക്ഷ.')],
 'അറിയാത്തവർ\nവാങ്ങണം', topics.CTA_LEAN, theme='faq',
 cap_ml='കൂട്ടുകാരുടെ ഗ്രൂപ്പിൽ കിട്ടുന്ന ഓർഡറുകൾ പലപ്പോഴും സഹായമാണ്, തെളിവല്ല. നിങ്ങളെ അറിയാത്ത, ശരിക്കുള്ള കസ്റ്റമർമാരിൽ ടെസ്റ്റ് ചെയ്യൂ. അപ്പോഴാണ് ഫലം സത്യമാകുന്നത്. നിങ്ങൾ ആരിലാണ് ടെസ്റ്റ് ചെയ്തത്?',
 cap_en="Orders from your friends' group are often support, not evidence. Test with real customers who don't know you; that's when the result means something. Who did you test with?",
 cap_mg='Koottukaarude group-il kittunna orders palappozhum sahaayamaanu, thelivalla. Ningale ariyaattha, sharikkulla customers-il test cheyyu. Appozhaanu phalam sathyamaakunnathu. Ningal aarilaanu test cheythathu?')

duo('lnd016', 'mvp_builder', 'A', 'office', 'ഉൽപ്പന്നം റെഡി.\nകസ്റ്റമറെ\nഎവിടെ കാണും?', [('A', 'wide', 'രാഹുലേ, വീട്ടിലിരുന്ന് പഠിപ്പിക്കുന്ന ടീച്ചർമാർക്കുള്ള ടൂൾ ഉണ്ടാക്കി. പക്ഷേ അവരെ എവിടെ കണ്ടെത്തും?'), ('V', 'V', 'നേഹ, അതായിരുന്നു നിന്റെ ഏറ്റവും വലിയ സംശയം. ഉണ്ടാക്കും മുമ്പ് ടെസ്റ്റ് ചെയ്യേണ്ടത്.'), ('A', 'A', 'എങ്ങനെ?'), ('V', 'V', 'ഒരു ലളിതമായ പേജ്, മൂന്ന് ഗ്രൂപ്പുകളിൽ പോസ്റ്റ്. ആരൊക്കെ, എവിടെ നിന്ന് പേര് തന്നു എന്ന് എണ്ണുക.'), ('A', 'wide', 'എത്താൻ പറ്റുമോ എന്നതും ഒരു ടെസ്റ്റാണ്.'), ('V', 'wide', 'വാങ്ങുമോ, എത്തുമോ, കൊടുക്കാനാകുമോ.')],
 'എത്താൻ പറ്റുമോ?\nഅതും ടെസ്റ്റ്', topics.CTA_LEAN, theme='faq',
 cap_ml='മൂന്ന് വലിയ സംശയങ്ങൾ: അവർ പണം തരുമോ, അവരിലേക്ക് എത്താൻ പറ്റുമോ, നമുക്ക് കൊടുക്കാൻ പറ്റുമോ. എത്താനുള്ള വഴി ഉണ്ടാക്കും മുമ്പേ ടെസ്റ്റ് ചെയ്യൂ: ഒരു ലളിതമായ പേജ്, കുറച്ച് ഗ്രൂപ്പുകൾ, ആര് പ്രതികരിച്ചു എന്ന് എണ്ണൽ. നിങ്ങളുടെ കസ്റ്റമർ എവിടെയാണ്?',
 cap_en="Three big doubts: will they pay, can we reach them, can we deliver? Test reach before you build: a simple page, a few groups, and a count of who responds and from where. Where are your customers?",
 cap_mg='Moonnu valiya samshayangal: avar panam tharumo, avarilekku etthaan pattumo, namukku kodukkaan pattumo. Etthaanulla vazhi undaakkum mumbe test cheyyu: oru lalithamaaya page, kurachu groups, aaru prathikarichu ennu ennal. Ningalude customer evideyaanu?')

duo('lnd017', 'preorder_test', 'B', 'metro', 'നൂറ് ഓർഡർ\nകിട്ടിയാൽ\nഉണ്ടാക്കാൻ പറ്റുമോ?', [('A', 'wide', 'കിരണേ, എന്റെ ഹോംമെയ്ഡ് പലഹാരം മുഴുവൻ ജില്ലയിലും ഡെലിവർ ചെയ്യാമെന്ന് പോസ്റ്റ് ഇടാൻ പോകുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഒരു ദിവസം എത്ര ഓർഡർ നിനക്ക് ശരിക്കും ഉണ്ടാക്കി എത്തിക്കാൻ പറ്റും?'), ('A', 'A', 'അറിയില്ല, ചെയ്ത് നോക്കിയിട്ടില്ല.'), ('V', 'V', 'ആദ്യം ഒരു ചെറിയ സ്ഥലത്ത് കുറച്ച് ഓർഡർ കൈകൊണ്ട് എത്തിക്ക്. സമയം, പാക്കിംഗ്, പരാതി എല്ലാം എഴുത്.'), ('A', 'wide', 'കൊടുക്കാൻ പറ്റുന്നതേ വാഗ്ദാനം ചെയ്യാവൂ.'), ('V', 'wide', 'അതും ഒരു ടെസ്റ്റ്.')],
 'കൊടുക്കാൻ\nപറ്റുന്നതേ പറയാവൂ', topics.CTA_LEAN, theme='faq',
 cap_ml='ഒരുപാട് ഓർഡർ വന്നാൽ ഉണ്ടാക്കി എത്തിക്കാൻ പറ്റുമോ? അതും ഒരു വലിയ സംശയമാണ്. ആദ്യം ഒരു ചെറിയ സ്ഥലത്ത് കുറച്ച് ഓർഡറുകൾ കൈകൊണ്ട് എത്തിച്ചു നോക്കൂ: സമയം, പാക്കിംഗ്, പരാതികൾ എഴുതൂ. നിങ്ങൾക്ക് എത്ര കൊടുക്കാൻ പറ്റും?',
 cap_en="If lots of orders come, can you actually make and deliver them? That's a big doubt too. Deliver a few orders by hand in a small area first, and note the time, packing and complaints. How much can you really deliver?",
 cap_mg='Oruppaadu order vannaal undaakki ethikkaan pattumo? Athum oru valiya samshayamaanu. Aadyam oru cheriya sthalathu kurachu orders kaikondu ethichu nokku: samayam, packing, paraathikal ezhuthu. Ningalkku ethra kodukkaan pattum?')

duo('lnd018', 'preorder_test', 'A', 'office', 'മൂന്ന് കമ്പനി\nപൈലറ്റിന് സമ്മതിച്ചു.\nവിജയം എന്താ?', [('A', 'wide', 'രാഹുലേ, മൂന്ന് ഫാക്ടറികൾ എന്റെ മെഷീൻ മോണിറ്ററിംഗ് പൈലറ്റിന് സമ്മതിച്ചു.'), ('V', 'V', 'നേഹ, പൈലറ്റ് ജയിച്ചു എന്ന് ആര്, എങ്ങനെ തീരുമാനിക്കും?'), ('A', 'A', 'അത് നോക്കിയിട്ടില്ല.'), ('V', 'V', 'തുടങ്ങും മുമ്പ് അവരുമായി എഴുതി ഉറപ്പിക്ക്: എന്ത് അളക്കും, എത്ര കാലം, ജയിച്ചാൽ അവർ എന്ത് ചെയ്യും.'), ('A', 'wide', 'പാസ് മാർക്ക് രണ്ട് പേർക്കും അറിയണം.'), ('V', 'wide', 'എങ്കിലേ പൈലറ്റ് ഒരു ടെസ്റ്റാകൂ.')],
 'പാസ് മാർക്ക്\nരണ്ട് പേർക്കും', topics.CTA_LEAN, theme='faq',
 cap_ml='ബിസിനസുകളുമായുള്ള പൈലറ്റും ഒരു എംവിപി ആണ്. തുടങ്ങും മുമ്പ് അവരുമായി എഴുതി ഉറപ്പിക്കൂ: എന്ത് അളക്കും, എത്ര കാലം, ജയിച്ചാൽ അവർ എന്ത് ചെയ്യും. പാസ് മാർക്ക് രണ്ട് പേർക്കും അറിയണം. നിങ്ങളുടെ പൈലറ്റിന്റെ പാസ് മാർക്ക് എന്താണ്?',
 cap_en="A pilot with businesses is an MVP too. Before starting, agree in writing: what you'll measure, for how long, and what they'll do if it works. Both sides should know the pass mark. What's your pilot's pass mark?",
 cap_mg='Businesses-umaayulla pilot-um oru MVP aanu. Thudangum mumbu avarumaayi ezhuthi urappikku: enthu alakkum, ethra kaalam, jayichaal avar enthu cheyyum. Pass mark randu perkkum ariyanam. Ningalude pilot-inte pass mark enthaanu?')

duo('lnd019', 'pivot_point', 'B', 'metro', 'ആദ്യ ഓർഡർ\nവന്നു.\nരണ്ടാമത്തേത്?', [('A', 'wide', 'കിരണേ, എന്റെ ഓർഗാനിക് പച്ചക്കറി ബോക്സിന് ആദ്യ ആഴ്ച ഇരുപത് ഓർഡർ! ജയിച്ചു!'), ('V', 'V', 'അഞ്ജലീ, അടുത്ത ആഴ്ച അതിൽ എത്ര പേർ വീണ്ടും ഓർഡർ ചെയ്തു?'), ('A', 'A', 'നാല്.'), ('V', 'V', 'പുതുമ കൊണ്ട് ആദ്യം വാങ്ങും. വീണ്ടും വാങ്ങുന്നവരാണ് ശരിക്കുള്ള തെളിവ്. ബാക്കിയുള്ളവരോട് കാരണം ചോദിക്ക്.'), ('A', 'wide', 'ആദ്യ ഓർഡർ അല്ല, രണ്ടാമത്തേത് എണ്ണണം.'), ('V', 'wide', 'വീണ്ടും വരുന്നതാണ് ജയം.')],
 'രണ്ടാമത്തെ\nഓർഡർ എണ്ണൂ', topics.CTA_LEAN, theme='faq',
 cap_ml='ആദ്യ ഓർഡറുകൾ പുതുമ കൊണ്ടും വരാം. വീണ്ടും വാങ്ങുന്നവരാണ് ഏറ്റവും ശക്തമായ തെളിവ്. ആരൊക്കെ വീണ്ടും വാങ്ങി എന്ന് എണ്ണൂ, വാങ്ങാത്തവരോട് കാരണം ചോദിക്കൂ. നിങ്ങളുടെ കസ്റ്റമർമാർ വീണ്ടും വാങ്ങുന്നുണ്ടോ?',
 cap_en="First orders can come from curiosity. People who buy again are the strongest evidence. Count who reordered and ask the others why not. Are your customers buying again?",
 cap_mg='Aadya orders puthuma kondum varaam. Veendum vaangunnavaraanu ettavum shakthamaaya thelivu. Aarokke veendum vaangi ennu ennu, vaangaatthavarodu kaaranam chodikku. Ningalude customers veendum vaangunnundo?')
