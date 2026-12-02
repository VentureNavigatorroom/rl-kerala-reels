# gtm batch 03 (2 Dec, 19:17 refill): 8 3D reels. Facts only from topics.FACTS_GTM. No prices, statistics or promised sales.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('jmd012', 'first_customers', 'A', 'office', 'ഇൻവെസ്റ്റർ ചോദിച്ചു:\nനിങ്ങളുടെ GTM?', [('A', 'wide', 'രാഹുലേ, മീറ്റിംഗിൽ ഒരാൾ ചോദിച്ചു: ജി.ടി.എം. എന്താ? ഞാൻ മിണ്ടാതിരുന്നു.'), ('V', 'V', 'നേഹ, ഗോ-ടു-മാർക്കറ്റ്. ആദ്യ കസ്റ്റമർമാരിലേക്ക് എങ്ങനെ എത്തും എന്ന പ്ലാൻ.'), ('A', 'A', 'അതിൽ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ആര് കസ്റ്റമർ, ഏത് പ്രശ്നം, ഏത് ചാനൽ, എത്ര വാങ്ങും, എങ്ങനെ അളക്കും. അഞ്ച് ഉത്തരം.'), ('A', 'wide', 'അഞ്ച് ഉത്തരം ഒരു പേജിൽ.'), ('V', 'wide', 'അതാണ് ജി.ടി.എം.')],
 'അഞ്ച് ഉത്തരം,\nഒരു പ്ലാൻ', topics.CTA_GTM, theme='faq',
 cap_ml='GTM (ഗോ-ടു-മാർക്കറ്റ്) എന്നാൽ ആദ്യ കസ്റ്റമർമാരിലേക്ക് എങ്ങനെ എത്തും എന്ന പ്ലാൻ. അഞ്ച് ഉത്തരം വേണം: ആര് കസ്റ്റമർ, ഏത് പ്രശ്നം, ഏത് ചാനൽ, അവർ എങ്ങനെ വാങ്ങും, ഫലം എങ്ങനെ അളക്കും. നിങ്ങളുടെ അഞ്ച് ഉത്തരം റെഡിയാണോ?',
 cap_en="GTM (go-to-market) is the plan for how you reach your first customers. It needs five answers: who the customer is, which problem, which channel, how they buy, and how you'll measure it. Are your five answers ready?",
 cap_mg='GTM (go-to-market) ennaal aadya customers-ilekku engane ethum enna plan. Anchu uttharam venam: aaru customer, ethu prashnam, ethu channel, avar engane vaangum, phalam engane alakkum. Ningalude anchu uttharam ready aano?')

duo('jmd013', 'b2b_service_gtm', 'B', 'metro', 'പൈലറ്റ് കഴിഞ്ഞു.\nപണം എപ്പോൾ\nഎന്ന് ആരും പറഞ്ഞില്ല', [('A', 'wide', 'കിരണേ, ഒരു ഹോസ്പിറ്റലിന് എന്റെ സോഫ്റ്റ്‌വെയർ രണ്ട് മാസം പൈലറ്റ് ചെയ്തു. ഇപ്പോൾ അവർ ഒന്നും പറയുന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, പൈലറ്റിന് മുമ്പ് എന്ത് എഴുതി ഉറപ്പിച്ചു?'), ('A', 'A', 'ഒന്നുമില്ല, വാക്കാൽ മാത്രം.'), ('V', 'V', 'പൈലറ്റിന് മുമ്പ് എഴുതണം: എത്ര കാലം, എന്ത് ഫലം കിട്ടിയാൽ വിജയം, അതിന് ശേഷം പണം എങ്ങനെ.'), ('A', 'wide', 'അടുത്ത പൈലറ്റ് എഴുതിയിട്ടേ തുടങ്ങൂ.'), ('V', 'wide', 'എഴുതിയ പൈലറ്റ്, വ്യക്തമായ അടുത്ത പടി.')],
 'എഴുതിയ\nപൈലറ്റ്', topics.CTA_GTM, theme='faq',
 cap_ml='കമ്പനികൾക്കുള്ള പൈലറ്റ് വാക്കാൽ മാത്രമായാൽ അവസാനം ഒന്നും നടക്കില്ല. തുടങ്ങും മുമ്പ് എഴുതൂ: എത്ര കാലം, എന്ത് ഫലം കിട്ടിയാൽ വിജയം, അതിന് ശേഷം പേയ്മെന്റ് ടേംസ്. നിങ്ങളുടെ പൈലറ്റ് എഴുതിയിട്ടുണ്ടോ?',
 cap_en="A B2B pilot agreed only by word of mouth often goes nowhere. Before starting, write down how long it runs, what result counts as success, and the payment terms after it. Is your pilot in writing?",
 cap_mg='Companies-inulla pilot vaakkaal maathramaayaal avasaanam onnum nadakkilla. Thudangum mumbu ezhuthu: ethra kaalam, enthu phalam kittiyaal vijayam, athinu shesham payment terms. Ningalude pilot ezhuthiyittundo?')

duo('jmd014', 'd2c_launch', 'A', 'office', 'മാർക്കറ്റ്പ്ലേസിൽ\nഓർഡർ വരുന്നു.\nകസ്റ്റമർ ആരെന്നറിയില്ല', [('A', 'wide', 'രാഹുലേ, എന്റെ കൈത്തറി ബാഗ് ഓൺലൈൻ മാർക്കറ്റ്പ്ലേസിൽ മാത്രം വിൽക്കുന്നു. നല്ല ഓർഡർ ഉണ്ട്.'), ('V', 'V', 'നേഹ, നിന്റെ കസ്റ്റമർമാരോട് നേരിട്ട് ഒന്ന് മിണ്ടാൻ പറ്റുമോ?'), ('A', 'A', 'ഇല്ല, എല്ലാം അവരുടെ സൈറ്റ് വഴിയാ.'), ('V', 'V', 'മാർക്കറ്റ്പ്ലേസ് ആളുകളെ തരും, പക്ഷേ അതിന്റെ ചാർജും റിട്ടേണും മാർജിനിൽ കണക്കാക്കണം. ഒപ്പം നിന്റെ സ്വന്തം പേജോ സൈറ്റോ വളർത്തണം.'), ('A', 'wide', 'വാടക കടയും സ്വന്തം കടയും.'), ('V', 'wide', 'രണ്ടും വേണം.')],
 'വാടക കടയും\nസ്വന്തം കടയും', topics.CTA_GTM, theme='faq',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് പെട്ടെന്ന് ആളുകളെ തരും, പക്ഷേ അതിന്റെ ചാർജുകളും റിട്ടേണുകളും മാർജിനിൽ കണക്കാക്കണം, കസ്റ്റമറുമായി നേരിട്ട് ബന്ധവും കുറവ്. ഒപ്പം സ്വന്തം പേജോ വെബ്സൈറ്റോ വളർത്തൂ. നിങ്ങൾ എവിടെയാണ് വിൽക്കുന്നത്?',
 cap_en="A marketplace brings buyers fast, but its charges and returns must be counted in your margin, and you rarely get to know the customer. Grow your own page or website alongside it. Where do you sell?",
 cap_mg='Marketplace pettennu aalukale tharum, pakshe athinte charges-um returns-um margin-il kanakkaakkanam, customer-umaayi nerittu bandhavum kuravu. Oppam swantham page-o website-o valarthu. Ningal evideyaanu vilkkunnathu?')

duo('jmd015', 'first_customers', 'B', 'metro', 'സന്തോഷമുള്ള\nകസ്റ്റമർമാർ.\nപക്ഷേ ആരോടും പറയുന്നില്ല', [('A', 'wide', 'കിരണേ, എന്റെ ഹോം ക്ലീനിംഗ് സർവീസ് എല്ലാവർക്കും ഇഷ്ടമാണ്. പുതിയ ആളുകൾ വരുന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, ആരെയെങ്കിലും പരിചയപ്പെടുത്താമോ എന്ന് അവരോട് ചോദിച്ചോ?'), ('A', 'A', 'ചോദിക്കാൻ ഒരു മടി.'), ('V', 'V', 'നല്ല ജോലി കഴിഞ്ഞ ഉടനെ ചോദിക്ക്: ഇത് വേണ്ട ഒരാളുടെ പേര് പറയാമോ? എളുപ്പത്തിന് ഒരു മെസ്സേജും കൊടുക്ക്.'), ('A', 'wide', 'ചോദിച്ചില്ലെങ്കിൽ ആരും പറയില്ല.'), ('V', 'wide', 'ചോദിക്കുന്നതും ഒരു ചാനലാണ്.')],
 'ചോദിക്കുന്നതും\nഒരു ചാനൽ', topics.CTA_FIRSTSALE, theme='faq',
 cap_ml='സന്തോഷമുള്ള കസ്റ്റമർമാർ തന്നെ മറ്റുള്ളവരെ കൊണ്ടുവരണമെന്നില്ല. നല്ല ജോലി കഴിഞ്ഞ ഉടനെ ചോദിക്കൂ: ഇത് വേണ്ട ഒരാളെ അറിയാമോ? ഷെയർ ചെയ്യാൻ ഒരു റെഡി മെസ്സേജും കൊടുക്കൂ. നിങ്ങൾ റെഫറൽ ചോദിക്കാറുണ്ടോ?',
 cap_en="Happy customers don't always bring others on their own. Right after a job well done, ask: do you know someone who needs this? Give them a ready message to share. Do you ask for referrals?",
 cap_mg='Santhoshamulla customers thanne mattullavare konduvaranamennilla. Nalla joli kazhinja udane chodikku: ithu venda oraale ariyaamo? Share cheyyaan oru ready message-um kodukku. Ningal referral chodikkaarundo?')

duo('jmd016', 'd2c_launch', 'A', 'office', 'ഇൻസ്റ്റ, യൂട്യൂബ്,\nനോട്ടീസ്, ഓൺലൈൻ.\nഎല്ലാം ഒരേ ദിവസം', [('A', 'wide', 'രാഹുലേ, എന്റെ പെറ്റ് ഫുഡ് എല്ലാ വഴിയിലും ഒരുമിച്ച് തുടങ്ങി. ഏതാണ് നടക്കുന്നതെന്ന് അറിയില്ല.'), ('V', 'V', 'നേഹ, ഓരോന്നിനും എത്ര സമയം, എത്ര ചെലവ് പോയി?'), ('A', 'A', 'എല്ലാം കൂടി കലർന്നു.'), ('V', 'V', 'ഒരു ചാനൽ തിരഞ്ഞെടുക്ക്. ഒരു മാസം, ഒരു പാസ് മാർക്ക്. നടന്നാൽ തുടരുക, ഇല്ലെങ്കിൽ അടുത്തത്.'), ('A', 'wide', 'ഒരു സമയം ഒന്ന്.'), ('V', 'wide', 'അപ്പോൾ ഏത് നടക്കുന്നു എന്ന് അറിയാം.')],
 'ഒരു സമയം\nഒരു ചാനൽ', topics.CTA_GTM, theme='faq',
 cap_ml='എല്ലാ ചാനലിലും ഒരേ സമയം തുടങ്ങിയാൽ ഏതാണ് നടക്കുന്നതെന്ന് അറിയാൻ പറ്റില്ല. ഒരു ചാനൽ, ഒരു നിശ്ചിത സമയം, ഒരു പാസ് മാർക്ക്. നടന്നാൽ തുടരൂ, ഇല്ലെങ്കിൽ അടുത്തത്. നിങ്ങളുടെ ആദ്യ ചാനൽ ഏതാണ്?',
 cap_en="Start on every channel at once and you can't tell which one works. Pick one channel, a fixed time and a pass mark. If it works, keep going; if not, try the next. Which is your first channel?",
 cap_mg='Ella channel-ilum ore samayam thudangiyaal ethaanu nadakkunnathennu ariyaan pattilla. Oru channel, oru nishchitha samayam, oru pass mark. Nadannaal thudaru, illenkil aduthathu. Ningalude aadya channel ethaanu?')

duo('jmd017', 'b2b_service_gtm', 'B', 'metro', 'ക്ലയന്റ് ചോദിച്ചു:\nമുമ്പ് ആർക്ക്\nചെയ്തിട്ടുണ്ട്?', [('A', 'wide', 'കിരണേ, പുതിയ ഡിസൈൻ സ്റ്റുഡിയോ ആണ്. ആദ്യ വലിയ ക്ലയന്റ് മുൻ ജോലികൾ ചോദിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, ഇതുവരെ ചെയ്ത ചെറിയ ജോലികൾ ഉണ്ടോ?'), ('A', 'A', 'രണ്ട് കടകൾക്ക് ചെയ്തു. അവരോട് ഒന്നും ചോദിച്ചില്ല.'), ('V', 'V', 'ജോലി കഴിഞ്ഞാൽ സന്തോഷമുള്ള ക്ലയന്റിനോട് ഒരു എഴുതിയ അഭിപ്രായം ചോദിക്ക്, പേര് കാണിക്കാൻ അനുവാദവും.'), ('A', 'wide', 'അനുവാദത്തോടെ മാത്രം കാണിക്കാം.'), ('V', 'wide', 'ഓരോ ജോലിയും അടുത്ത ജോലിയുടെ വഴി.')],
 'ഓരോ ജോലിയും\nഅടുത്തതിന്റെ വഴി', topics.CTA_GTM, theme='faq',
 cap_ml='ബിസിനസുകൾ ആദ്യം ചോദിക്കുന്നത്: മുമ്പ് ആർക്ക് ചെയ്തു? ഓരോ ജോലി കഴിയുമ്പോഴും സന്തോഷമുള്ള ക്ലയന്റിനോട് ഒരു എഴുതിയ അഭിപ്രായം ചോദിക്കൂ, പേരും ജോലിയും കാണിക്കാൻ അനുവാദവും. അനുവാദമില്ലാതെ കാണിക്കരുത്. നിങ്ങൾക്ക് എത്ര റഫറൻസ് ഉണ്ട്?',
 cap_en="The first thing businesses ask is: who have you done this for? After each job, ask a happy client for written feedback and permission to show their name and the work. Never show it without permission. How many references do you have?",
 cap_mg='Businesses aadyam chodikkunnathu: mumbu aarkku cheythu? Oro joli kazhiyumpozhum santhoshamulla client-inodu oru ezhuthiya abhipraayam chodikku, perum joliyum kaanikkaan anuvaadavum. Anuvaadamillaathe kaanikkaruthu. Ningalkku ethra reference undu?')

duo('jmd018', 'first_customers', 'A', 'office', 'വാങ്ങാതെ പോയവരോട്\nഒരിക്കലും\nചോദിച്ചിട്ടില്ല', [('A', 'wide', 'രാഹുലേ, എന്റെ യോഗ ക്ലാസിന്റെ ട്രയൽ ക്ലാസിന് ഒരുപാട് പേർ വന്നു. ചേർന്നത് കുറച്ച് പേർ മാത്രം.'), ('V', 'V', 'നേഹ, ചേരാത്തവരോട് എന്തുകൊണ്ട് എന്ന് ചോദിച്ചോ?'), ('A', 'A', 'അത് മോശമല്ലേ?'), ('V', 'V', 'മര്യാദയോടെ ഒരു ചോദ്യം മതി: എന്താണ് ചേരാതിരിക്കാൻ കാരണം? സമയമോ, ദൂരമോ, മറ്റെന്തെങ്കിലുമോ.'), ('A', 'wide', 'അവരുടെ ഉത്തരമാണ് എന്റെ അടുത്ത മാറ്റം.'), ('V', 'wide', 'ഇല്ല എന്നതിലും പാഠമുണ്ട്.')],
 'ഇല്ല എന്നതിലും\nപാഠമുണ്ട്', topics.CTA_FIRSTSALE, theme='faq',
 cap_ml='ട്രയലിന് വന്നിട്ട് വാങ്ങാതെ പോയവരോട് മര്യാദയോടെ ഒരു ചോദ്യം ചോദിക്കൂ: എന്താണ് കാരണം? സമയം, ദൂരം, പേയ്മെന്റ്, അല്ലെങ്കിൽ മറ്റെന്തെങ്കിലും. അവരുടെ ഉത്തരങ്ങൾ എഴുതി വെച്ചാൽ അടുത്ത മാറ്റം വ്യക്തമാകും. നിങ്ങൾ ചോദിക്കാറുണ്ടോ?',
 cap_en="Politely ask people who tried but didn't buy one question: what stopped you? Timing, distance, payment, or something else. Write their answers down and your next change becomes clear. Do you ask?",
 cap_mg='Trial-inu vannittu vaangaathe poyavarodu maryaadayode oru chodyam chodikku: enthaanu kaaranam? Samayam, dooram, payment, allenkil mattenthenkilum. Avarude uttharangal ezhuthi vechaal aduthha maattam vyakthamaakum. Ningal chodikkaarundo?')

duo('jmd019', 'local_shop_gtm', 'B', 'metro', 'ലോഞ്ച് ദിവസം\nഓർഡർ വന്നു.\nഡെലിവറി റെഡിയല്ല', [('A', 'wide', 'കിരണേ, ക്ലൗഡ് കിച്ചൺ തുടങ്ങിയ ദിവസം ഓർഡർ വന്നു. ഡെലിവറി ആളില്ല, മറുപടിയും വൈകി.'), ('V', 'V', 'അഞ്ജലീ, ലോഞ്ചിന് മുമ്പ് ഒരു ട്രയൽ ഓർഡർ നടത്തിയോ?'), ('A', 'A', 'ഇല്ല, നേരെ പോസ്റ്റ് ഇട്ടു.'), ('V', 'V', 'ലോഞ്ചിന് മുമ്പ് പരിചയക്കാർക്ക് ട്രയൽ ഓർഡർ: സ്റ്റോക്ക്, പേയ്മെന്റ് ലിങ്ക്, ഡെലിവറി, മറുപടി സമയം. എല്ലാം നോക്കണം.'), ('A', 'wide', 'ആദ്യ അനുഭവം മോശമായാൽ അവർ തിരിച്ചു വരില്ല.'), ('V', 'wide', 'ആദ്യം റിഹേഴ്സൽ.')],
 'ലോഞ്ചിന് മുമ്പ്\nറിഹേഴ്സൽ', topics.CTA_GTM, theme='faq',
 cap_ml='ലോഞ്ചിന് മുമ്പ് പരിചയക്കാരുമായി ഒരു ട്രയൽ ഓർഡർ നടത്തൂ: സ്റ്റോക്ക്, പേയ്മെന്റ് ലിങ്ക്, ഡെലിവറി, മറുപടി സമയം. ആദ്യ കസ്റ്റമറുടെ അനുഭവം മോശമായാൽ അവർ തിരിച്ചു വരില്ല. നിങ്ങൾ ട്രയൽ നടത്തിയോ?',
 cap_en="Before you launch, run a trial order with people you know: stock, payment link, delivery and reply time. If the first customers have a bad experience, they won't come back. Did you do a trial run?",
 cap_mg='Launch-inu mumbu parichayakkaarumaayi oru trial order nadathu: stock, payment link, delivery, marupadi samayam. Aadya customer-inte anubhavam moshamaayaal avar thirichu varilla. Ningal trial nadathiyo?')
