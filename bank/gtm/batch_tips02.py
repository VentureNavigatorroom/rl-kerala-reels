# gtm tips 02 (2 Dec, 19:17 refill), theme="tip". Facts only from topics.FACTS_GTM.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('jmt005', 'first_customers', 'A', 'office', 'ഓരോ ഓർഡറും\nഎവിടെ നിന്ന്?', [('A', 'wide', 'രാഹുലേ, ഏത് ചാനലാണ് നടക്കുന്നതെന്ന് എങ്ങനെ അറിയും?'), ('V', 'V', 'നേഹ, ഓരോ പുതിയ കസ്റ്റമറോടും ചോദിക്ക്: ഞങ്ങളെ എങ്ങനെ അറിഞ്ഞു?'), ('A', 'A', 'എന്നിട്ട്?'), ('V', 'V', 'ഉത്തരം ഒരു ഷീറ്റിൽ എഴുത്. മാസാവസാനം ഏത് വഴിയാണ് കൂടുതൽ എന്ന് കാണാം.')],
 'ചോദിക്കൂ,\nഎഴുതൂ', topics.CTA_GTM, theme='tip',
 cap_ml='ടിപ്പ്: ഓരോ പുതിയ കസ്റ്റമറോടും ചോദിക്കൂ: ഞങ്ങളെ എങ്ങനെ അറിഞ്ഞു? ഉത്തരം ഒരു ഷീറ്റിൽ എഴുതൂ. മാസാവസാനം ഏത് ചാനലാണ് ആളുകളെ കൊണ്ടുവരുന്നതെന്ന് വ്യക്തമാകും. നിങ്ങൾ ഇത് എഴുതാറുണ്ടോ?',
 cap_en="Tip: ask every new customer, 'How did you hear about us?' and note it in a sheet. By month end you'll see which channel actually brings people. Do you track this?",
 cap_mg='Tip: oro puthiya customer-odum chodikku: njangale engane arinju? Uttharam oru sheet-il ezhuthu. Maasaavasaanam ethu channel aanu aalukale konduvarunnathennu vyakthamaakum. Ningal ithu ezhuthaarundo?')

duo('jmt006', 'b2b_service_gtm', 'B', 'metro', 'ജി.ടി.എം.\nഒരു പേജിൽ', [('A', 'wide', 'കിരണേ, ജി.ടി.എം. പ്ലാൻ വലിയ ഫയൽ ആകണോ?'), ('V', 'V', 'അഞ്ജലീ, വേണ്ട. ഒരു പേജ്: ആര്, ഏത് പ്രശ്നം, ഏത് ചാനൽ, എങ്ങനെ വാങ്ങും, എങ്ങനെ അളക്കും.'), ('A', 'A', 'മാറ്റം വന്നാലോ?'), ('V', 'V', 'ഓരോ മാസവും ആ പേജ് പുതുക്കുക. പഠിച്ചത് അതിൽ ചേർക്കുക.')],
 'ഒരു പേജ്,\nഓരോ മാസവും', topics.CTA_GTM, theme='tip',
 cap_ml='ടിപ്പ്: ജി.ടി.എം. പ്ലാൻ ഒരു പേജിൽ എഴുതൂ: ആര് കസ്റ്റമർ, ഏത് പ്രശ്നം, ഏത് ചാനൽ, അവർ എങ്ങനെ വാങ്ങും, എങ്ങനെ അളക്കും. ഓരോ മാസവും പഠിച്ചത് ചേർത്ത് പുതുക്കൂ. നിങ്ങളുടെ പേജ് റെഡിയാണോ?',
 cap_en="Tip: fit your GTM plan on one page: who the customer is, which problem, which channel, how they buy, how you'll measure. Update it every month with what you learned. Is your page ready?",
 cap_mg='Tip: GTM plan oru page-il ezhuthu: aaru customer, ethu prashnam, ethu channel, avar engane vaangum, engane alakkum. Oro maasavum padichathu cherthu puthukku. Ningalude page ready aano?')

duo('jmt007', 'local_shop_gtm', 'A', 'office', 'ലോഞ്ചിന് മുമ്പ്\nനാല് ചെക്ക്', [('A', 'wide', 'രാഹുലേ, നാളെ ലോഞ്ചാ. എന്ത് നോക്കണം?'), ('V', 'V', 'നേഹ, നാല് കാര്യം: സ്റ്റോക്ക് മതിയോ, പേയ്മെന്റ് ലിങ്ക് നടക്കുന്നുണ്ടോ, ഡെലിവറി ആര്, മെസ്സേജിന് ആര് മറുപടി പറയും.'), ('A', 'A', 'ഒന്ന് പരിചയക്കാരിൽ ട്രൈ ചെയ്യാം.'), ('V', 'V', 'അതെ, ഒരു ട്രയൽ ഓർഡർ. എന്നിട്ട് ലോഞ്ച്.')],
 'നാല് ചെക്ക്,\nപിന്നെ ലോഞ്ച്', topics.CTA_GTM, theme='tip',
 cap_ml='ടിപ്പ്: ലോഞ്ചിന് മുമ്പ് നാല് ചെക്ക്: സ്റ്റോക്ക്, പേയ്മെന്റ് ലിങ്ക്, ഡെലിവറി, മെസ്സേജുകൾക്ക് മറുപടി പറയുന്ന ആൾ. പരിചയക്കാരുമായി ഒരു ട്രയൽ ഓർഡർ നടത്തി നോക്കൂ. നിങ്ങളുടെ ചെക്ക്‌ലിസ്റ്റിൽ എന്തുണ്ട്?',
 cap_en="Tip: four checks before launch: stock, payment link, delivery, and who replies to messages. Run one trial order with people you know first. What's on your checklist?",
 cap_mg='Tip: launch-inu mumbu naalu check: stock, payment link, delivery, messages-inu marupadi parayunna aal. Parichayakkaarumaayi oru trial order nadathi nokku. Ningalude checklist-il enthundu?')

duo('jmt008', 'first_customers', 'B', 'metro', 'കസ്റ്റമറുടെ\nവാക്കുകൾ\nഉപയോഗിക്കൂ', [('A', 'wide', 'കിരണേ, എന്റെ പോസ്റ്റിലെ വാക്കുകൾ ആർക്കും മനസ്സിലാകുന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, ആദ്യ കസ്റ്റമർമാർ നിന്റെ സാധനത്തെക്കുറിച്ച് എന്താ പറഞ്ഞത്?'), ('A', 'A', 'രാവിലെ സമയം ലാഭിക്കാം എന്ന്.'), ('V', 'V', 'അതേ വാക്കുകൾ പോസ്റ്റിൽ എഴുതൂ. കസ്റ്റമറുടെ ഭാഷയാണ് അടുത്ത കസ്റ്റമർക്ക് മനസ്സിലാകുന്നത്.')],
 'അവരുടെ ഭാഷ,\nനിങ്ങളുടെ മെസ്സേജ്', topics.CTA_FIRSTSALE, theme='tip',
 cap_ml='ടിപ്പ്: ആദ്യ കസ്റ്റമർമാർ നിങ്ങളുടെ സാധനത്തെക്കുറിച്ച് പറഞ്ഞ വാക്കുകൾ എഴുതി വെക്കൂ. അതേ വാക്കുകൾ പോസ്റ്റിലും മെസ്സേജിലും ഉപയോഗിക്കൂ. കസ്റ്റമറുടെ ഭാഷയാണ് അടുത്ത കസ്റ്റമർക്ക് മനസ്സിലാകുന്നത്. നിങ്ങളുടെ കസ്റ്റമർ എന്താണ് പറഞ്ഞത്?',
 cap_en="Tip: write down the exact words your first customers use about your product, and use those words in your posts and messages. The next customer understands a customer's language best. What did yours say?",
 cap_mg='Tip: aadya customers ningalude saadhanathekkurichu paranja vaakkukal ezhuthi vekku. Athe vaakkukal post-ilum message-ilum upayogikku. Customer-inte bhaashayaanu aduthha customer-inu manassilaakunnathu. Ningalude customer enthaanu paranjathu?')
