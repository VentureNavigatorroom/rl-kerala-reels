# price tips 02 (3 Dec): wastage log, channel rate sheet, MRP label, cost review. Percentages only; never a rupee price or our fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('pzt005', 'home_seller_price', 'B', 'bakery', 'ഒരു നോട്ട്ബുക്ക്.\nഒരാഴ്ച.\nകളഞ്ഞതെല്ലാം', [('A', 'wide', 'സാബു ചേട്ടാ, ബാക്കി വന്ന് കളയുന്നത് എങ്ങനെ കണക്കിൽ ചേർക്കും?'), ('V', 'V', 'ജിഷേ, ഒരാഴ്ച എല്ലാ ദിവസവും കളഞ്ഞത് ഒരു നോട്ട്ബുക്കിൽ എഴുത്. എന്ത്, എത്ര.'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'ആഴ്ചയുടെ നഷ്ടം കൂട്ടി, വിറ്റ സാധനങ്ങളുടെ ചെലവിൽ ചേർക്ക്. ഏത് സാധനമാണ് കൂടുതൽ കളയുന്നത് എന്നും കാണാം.'), ('A', 'wide', 'അടുത്ത ആഴ്ച അത് കുറച്ച് ഉണ്ടാക്കാം.'), ('V', 'wide', 'അതാണ് ലാഭം.')],
 'കളഞ്ഞത്\nഎഴുതി വെക്കൂ', topics.CTA_PRICING, theme='tip',
 cap_ml='ടിപ്പ്: ഒരാഴ്ച ബാക്കി വന്ന് കളഞ്ഞതെല്ലാം ഒരു നോട്ട്ബുക്കിൽ എഴുതൂ: എന്ത്, എത്ര. ആ നഷ്ടം വിറ്റ സാധനങ്ങളുടെ ചെലവിൽ ചേർക്കൂ, കൂടുതൽ കളയുന്നത് കുറച്ച് ഉണ്ടാക്കൂ. നിങ്ങൾ ഇത് എഴുതാറുണ്ടോ?',
 cap_en='Tip: for one week, write down everything you throw away unsold: what and how much. Add that loss to the cost of what you sold, and make less of what you waste most. Do you track it?',
 cap_mg='Tip: oraazhcha baakki vannu kalanjathellaam oru notebook-il ezhuthu: enthu, ethra. Aa nashtam vitta saadhanangalude chelavil cherkku, kooduthal kalayunnathu kurachu undaakku. Ningal ithu ezhuthaarundo?')

duo('pzt006', 'home_seller_price', 'A', 'mobileshop', 'കട, ഓൺലൈൻ,\nഹോൾസെയിൽ.\nഒരു ഷീറ്റ്', [('A', 'wide', 'ഫഹദേ, കടയിലും ഓൺലൈനിലും ഹോൾസെയിലിലും വേറെ വേറെ നിരക്ക്. എനിക്ക് തന്നെ കൺഫ്യൂഷൻ.'), ('V', 'V', 'ഹന്നാ, ഒരു ഷീറ്റ് ഉണ്ടാക്ക്. ഓരോ സാധനത്തിനും ഒരു വരി, ഓരോ ചാനലിനും ഒരു കോളം.'), ('A', 'A', 'അതിൽ എന്തൊക്കെ?'), ('V', 'V', 'ചെലവ്, ആ ചാനലിന്റെ അധിക ചെലവ്, നിരക്ക്, പിന്നെ മാർജിൻ ശതമാനം. ഏത് ചാനലിൽ ലാഭം കുറവ് എന്ന് ഒറ്റനോട്ടത്തിൽ കാണാം.'), ('A', 'wide', 'ഇനി ഊഹിക്കേണ്ട.'), ('V', 'wide', 'ഷീറ്റ് നോക്കിയാൽ മതി.')],
 'ഓരോ ചാനലിനും\nഒരു കോളം', topics.CTA_MARGIN, theme='tip',
 cap_ml='ടിപ്പ്: കട, ഓൺലൈൻ, ഹോൾസെയിൽ എന്നിങ്ങനെ പല ചാനലുകളിൽ വിൽക്കുന്നുണ്ടെങ്കിൽ ഒരു ഷീറ്റ്: ഓരോ സാധനത്തിനും ചെലവ്, ആ ചാനലിന്റെ അധിക ചെലവ്, നിരക്ക്, മാർജിൻ ശതമാനം. ലാഭം കുറഞ്ഞ ചാനൽ ഉടനെ കാണാം. നിങ്ങൾ എത്ര ചാനലിൽ വിൽക്കുന്നു?',
 cap_en='Tip: selling in a shop, online and wholesale? Keep one sheet: for each product, cost, the extra cost of that channel, the rate and the margin %. The weakest channel shows up at once. How many channels do you sell in?',
 cap_mg='Tip: kada, online, wholesale enningane pala channel-ukalil vilkkunnundenkil oru sheet: oro saadhanathinum chelavu, aa channel-inte adhika chelavu, nirakku, margin shathamaanam. Laabham kuranja channel udane kaanaam. Ningal ethra channel-il vilkkunnu?')

duo('pzt007', 'new_product_price', 'B', 'handloom', 'പാക്കറ്റ് ലേബലിൽ\nMRP എങ്ങനെ\nഎഴുതണം?', [('A', 'wide', 'കുമാരേട്ടാ, കൈത്തറി തോർത്ത് പാക്ക് ചെയ്ത് കടകളിൽ കൊടുക്കാൻ പോകുന്നു. ലേബലിൽ MRP എങ്ങനെ എഴുതും?'), ('V', 'V', 'ലീലേ, MRP എന്നാൽ ഏറ്റവും കൂടിയ ചില്ലറ വില. എല്ലാ നികുതിയും ഉൾപ്പെടെ എന്ന് കാണിക്കണം.'), ('A', 'A', 'കടക്കാരൻ അതിൽ കൂടുതൽ വാങ്ങിയാലോ?'), ('V', 'V', 'MRPക്ക് മുകളിൽ വിൽക്കാൻ പാടില്ല. അതുകൊണ്ട് കടയുടെ മാർജിനും നിന്റെ ലാഭവും അതിനുള്ളിൽ വരണം.'), ('A', 'wide', 'ലേബൽ ഇടും മുമ്പ് കണക്ക്.'), ('V', 'wide', 'ശരിയായ ക്രമം.')],
 'MRP: എല്ലാ\nനികുതിയും ഉൾപ്പെടെ', topics.CTA_PRICING, theme='tip',
 cap_ml='ടിപ്പ്: പാക്ക് ചെയ്ത സാധനത്തിന്റെ ലേബലിൽ MRP (ഏറ്റവും കൂടിയ ചില്ലറ വില) എല്ലാ നികുതിയും ഉൾപ്പെടെ എന്ന് കാണിക്കണം, അതിന് മുകളിൽ വിൽക്കാൻ പാടില്ല (ലീഗൽ മെട്രോളജി). കടയുടെ മാർജിനും നിങ്ങളുടെ ലാഭവും MRPക്കുള്ളിൽ വരണം. ലേബൽ അച്ചടിക്കും മുമ്പ് കണക്കാക്കൂ. നിങ്ങളുടെ ലേബൽ റെഡിയാണോ?',
 cap_en='Tip: a packaged product label must show the MRP (maximum retail price) inclusive of all taxes, and it must not be sold above it (Legal Metrology). The shop margin and your profit must both fit inside the MRP, so do the sums before printing. Is your label ready?',
 cap_mg='Tip: pack cheytha saadhanathinte label-il MRP (ettavum koodiya chillara vila) ella nikuthiyum ulppede ennu kaanikkanam, athinu mukalil vilkkaan paadilla (Legal Metrology). Kadayude margin-um ningalude laabhavum MRP-kkullil varanam. Label achadikkum mumbu kanakkaakku. Ningalude label ready aano?')

duo('pzt008', 'price_raise', 'A', 'kitchen', 'മൂന്ന് മാസം\nകൂടുമ്പോൾ\nഒരു ചെലവ് ചെക്ക്', [('A', 'wide', 'രാജേഷേ, കഴിഞ്ഞ വർഷം ഇട്ട നിരക്ക് തന്നെയാ ഇപ്പോഴും. സാധനങ്ങൾക്കൊക്കെ ചെലവ് കൂടി.'), ('V', 'V', 'ബിന്ദു, മൂന്ന് മാസം കൂടുമ്പോൾ ഒരു ദിവസം ചെലവ് ലിസ്റ്റ് വീണ്ടും നോക്ക്.'), ('A', 'A', 'മാറ്റം കണ്ടാലോ?'), ('V', 'V', 'മാർജിൻ എത്ര കുറഞ്ഞു എന്ന് നോക്ക്. നിരക്ക് മാറ്റണമെങ്കിൽ സ്ഥിരം കസ്റ്റമർമാരോട് കാരണം പറഞ്ഞ് മുൻകൂട്ടി അറിയിക്ക്.'), ('A', 'wide', 'പഴയ നിരക്കിൽ പുതിയ ചെലവ് പറ്റില്ല.'), ('V', 'wide', 'കലണ്ടറിൽ ഇടൂ.')],
 'കലണ്ടറിൽ ഒരു\nചെലവ് ചെക്ക്', topics.CTA_PRICING, theme='tip',
 cap_ml='ടിപ്പ്: മൂന്ന് മാസം കൂടുമ്പോൾ ചെലവ് ലിസ്റ്റ് വീണ്ടും നോക്കൂ. മാർജിൻ കുറഞ്ഞെങ്കിൽ നിരക്ക് പുനഃപരിശോധിക്കൂ, മാറ്റം സ്ഥിരം കസ്റ്റമർമാരോട് കാരണം പറഞ്ഞ് മുൻകൂട്ടി അറിയിക്കൂ. അവസാനം എപ്പോഴാണ് നിങ്ങൾ ചെലവ് നോക്കിയത്?',
 cap_en='Tip: every three months, recheck your cost list. If your margin has shrunk, review the price, and tell regular customers in advance with the reason. When did you last check your costs?',
 cap_mg='Tip: moonnu maasam koodumpol chelavu list veendum nokku. Margin kuranjenkil nirakku punaparishodhikku, maattam sthiram customer-maarodu kaaranam paranju munkootti ariyikku. Avasaanam eppozhaanu ningal chelavu nokkiyathu?')
