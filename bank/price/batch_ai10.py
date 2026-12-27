# price: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd072', 'new_product_price', 'B', 'office', 'പുതിയ ഉൽപ്പന്നത്തിന്\nവിലയിടുമ്പോൾ ഈ ചെലവ്\nകൂട്ടിയോ?', [('A', 'wide', 'രാഹുലേ, പാക്കിംഗും ഡെലിവറിയും കൂട്ടിയാൽ മാത്രം ഉൽപ്പന്നത്തിന്റെ വില ശരിയാകില്ല.'), ('V', 'V', 'നേഹ, പിന്നെ വേറെ എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('A', 'A', 'ഓരോ സാധനത്തിന്റെയും സ്റ്റോക്കും നിങ്ങളുടെ സമയവും കറന്റ് ബില്ലും വരെ കണക്കാക്കണം.'), ('V', 'wide', 'എല്ലാ ചെലവും അറിഞ്ഞാൽ മാത്രമേ ലാഭം എത്രയാണെന്ന് ഉറപ്പിക്കാൻ കഴിയൂ.')],
 'ചെലവുകൾ എല്ലാം കൂട്ടുക\nഎന്നിട്ട് വിലയിടുക', topics.CTAS['price'][0], theme='faq',
 cap_ml='പുതിയ ഉൽപ്പന്നത്തിന് വിലയിടുമ്പോൾ പലരും ചെറിയ ചെലവുകൾ വിട്ടുപോകാറുണ്ട്. പാക്കിംഗ്, ഡെലിവറി എന്നിവയ്ക്ക് പുറമെ നിങ്ങളുടെ സ്വന്തം അധ്വാനവും മറ്റ് ബില്ലുകളും കണക്കിലെടുക്കണം. നിങ്ങളുടെ ലാഭം കൃത്യമായി അറിയാൻ ഇത് സഹായിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='When pricing a new product, many forget to include small costs. Besides packing and delivery, consider your own time and utility bills. This helps you know your actual profit. What doubts do you have about this? Comment below and we will make a reel for the best questions.',
 cap_mg='Puthiya productinu vilayidumbol palarum cheriya chilavukal vittu pokaarundu. Packing, delivery ennivaykku purame ningalude swantham adhwanaum billukalum kanakkiledukanam. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('pzd073', 'discount_trap', 'B', 'home', 'എല്ലാ ദിവസവും ഡിസ്കൗണ്ട്\nനൽകിയാൽ ബിസിനസ്\nപൂട്ടുമോ?', [('A', 'wide', 'അരുണേ, കച്ചവടം കൂടാൻ എപ്പോഴും ഡിസ്കൗണ്ട് കൊടുത്താലോ?'), ('V', 'V', 'സ്നേഹേ, അത് വലിയ കെണിയാണ്, ഡിസ്കൗണ്ട് എപ്പോഴും സ്റ്റോക്കിന് മുകളിൽ ആയിരിക്കണം.'), ('A', 'A', 'നഷ്ടം വരാത്ത രീതിയിൽ മാത്രം കുറവ് നൽകിയാൽ മതിയോ?'), ('V', 'wide', 'അതെ, ലാഭം തീരെ ഇല്ലാതാക്കുന്ന രീതിയിൽ കുറവ് നൽകുന്നത് അപകടമാണ്.')],
 'ഡിസ്കൗണ്ട് നൽകുമ്പോൾ\nലാഭം മറക്കരുത്', topics.CTAS['price'][1], theme='crm',
 cap_ml='കച്ചവടം കൂട്ടാൻ ഡിസ്കൗണ്ട് നൽകുന്നത് നല്ലതാണ്, പക്ഷേ അത് ലാഭത്തെ ബാധിക്കരുത്. ഉൽപ്പന്നത്തിന്റെ യഥാർത്ഥ വിലയേക്കാൾ താഴെ ഒരിക്കലും ഡിസ്കൗണ്ട് നൽകരുത്. നിങ്ങളുടെ ബിസിനസ് ലാഭകരമായി മുന്നോട്ട് പോകാൻ ഇത് ശ്രദ്ധിക്കണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Offering discounts to increase sales is good, but it should not affect your profit. Never offer a discount below the actual cost of the product. This is essential to keep your business profitable. Do you want to know more about this?',
 cap_mg='Kachavadam koottan discount nalkunnath nallathaanu, pakshe athu laabhathe baadhikaruth. Productinte costinekkal thaazhe orikkalum discount nalkaruth. Ithinekkurichu kooduthal ariyanon?')

duo('pzd075', 'home_seller_price', 'B', 'beach', 'ജിഎസ്ടി രജിസ്ട്രേഷൻ\nഎടുത്താൽ വില\nമാറ്റണോ?', [('A', 'wide', 'നിഖിലേ, ജിഎസ്ടി എടുത്ത ശേഷം പഴയ വിലയ്ക്ക് തന്നെ വിൽക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ദിവ്യേ, ഇല്ല, നിങ്ങൾ നൽകുന്ന ബില്ലിൽ ഇനി മുതൽ ജിഎസ്ടി കൃത്യമായി കാണിക്കണം.'), ('A', 'A', 'അപ്പോൾ കസ്റ്റമർ കൂടുതൽ തുക നൽകേണ്ടി വരുമല്ലോ?'), ('V', 'wide', 'അതെ, അതുകൊണ്ട് ടാക്സ് ഉൾപ്പെടെയുള്ള പുതിയ നിരക്ക് വേണം നിശ്ചയിക്കാൻ.')],
 'ജിഎസ്ടി ബില്ലിൽ\nകൃത്യമായി കാണിക്കണം', topics.CTAS['price'][1], theme='crm',
 cap_ml='ജിഎസ്ടി രജിസ്ട്രേഷൻ എടുത്തു കഴിഞ്ഞാൽ നിങ്ങളുടെ ഇൻവോയ്സിൽ നികുതി പ്രത്യേകം കാണിച്ചിരിക്കണം. ടാക്സ് ഉൾപ്പെടുത്തിയുള്ള പുതിയ നിരക്ക് കസ്റ്റമറെ അറിയിക്കുന്നത് നന്നായിരിക്കും. ഇത് കൃത്യമായ കണക്കുകൾ സൂക്ഷിക്കാൻ സഹായിക്കും. ഈ വിവരം ഒരു കട തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Once you have GST registration, the tax must be shown separately on your invoice. It is better to inform customers of the new rate including tax. This helps in maintaining accurate accounts. Send this to a friend starting a shop.',
 cap_mg='GST registration eduthu kazhinjal ningalude invoicil tax prathyekam kaanichirikkanam. Tax ulppeduthiyulla puthiya nirakku customeriye ariyikkanam. Ee vivaram oru kada thudanguna suhruthinu ayachu kodukkoo.')

duo('pzd076', 'price_raise', 'B', 'rooftop', 'ഉൽപ്പന്നത്തിന്റെ വില\nകൂട്ടുമ്പോൾ കസ്റ്റമേഴ്സ്\nപോകുമോ?', [('A', 'wide', 'ശ്യാമേ, ചെലവ് കൂടിയതുകൊണ്ട് വില കൂട്ടണം, പക്ഷേ കസ്റ്റമേഴ്സിനെ പേടിയാണ്.'), ('V', 'V', 'ആര്യേ, പെട്ടെന്ന് കൂട്ടാതെ കൃത്യമായ കാരണം പറഞ്ഞ് മുൻകൂട്ടി അറിയിക്കുക.'), ('A', 'A', 'അറിയിപ്പ് കൊടുത്താൽ അവർക്ക് വിഷമം ഉണ്ടാകില്ലേ?'), ('V', 'wide', 'ഒരു മാസം മുൻപ് നോട്ടീസ് നൽകിയാൽ അവർക്ക് ആ മാറ്റം ഉൾക്കൊള്ളാൻ എളുപ്പമാകും.')],
 'വില കൂട്ടും മുൻപ്\nനോട്ടീസ് നൽകാം', topics.CTAS['price'][0], theme='faq',
 cap_ml='ബിസിനസ്സിൽ ചെലവ് കൂടുമ്പോൾ വില കൂട്ടേണ്ടി വരുന്നത് സ്വാഭാവികമാണ്. കസ്റ്റമേഴ്സിനെ മുൻകൂട്ടി അറിയിക്കുകയും കാരണം വ്യക്തമാക്കുകയും ചെയ്താൽ അവർക്ക് അത് ബോധ്യപ്പെടും. വിശ്വസ്തരായ കസ്റ്റമേഴ്സിനെ നിലനിർത്താൻ ഇത് സഹായിക്കും. നിങ്ങൾക്ക് ഇതിനെക്കുറിച്ച് എന്ത് സംശയമാണ്?',
 cap_en='It is natural to increase prices when business costs rise. Informing customers in advance and explaining the reason will help them understand. This helps in retaining loyal customers. What doubts do you have about this?',
 cap_mg='Businessil chilavu koodumbol vila koottendi varunnath swabhavikam aanu. Customeriye munkootti ariyichal avarkku athu manassilakum. Ningalkku ithinekkurichu enthu samshayam aanu?')

duo('pzd077', 'service_pricing', 'A', 'metro', 'മാർജിനും മാർക്കപ്പും\nഒന്നല്ല എന്ന്\nഅറിയാമോ?', [('A', 'wide', 'കിരണേ, ലാഭം കൂട്ടാൻ 50% മാർക്കപ്പ് ഇട്ടാൽ 50% ലാഭം കിട്ടില്ലേ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, 50% മാർക്കപ്പ് എന്ന് പറഞ്ഞാൽ ഏകദേശം 33% മാർജിൻ മാത്രമേ ലഭിക്കൂ.'), ('A', 'A', 'ഇത് രണ്ടും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?'), ('V', 'wide', 'മാർക്കപ്പ് ചെലവിനെ അടിസ്ഥാനമാക്കിയും മാർജിൻ വിൽപന വിലയെ അടിസ്ഥാനമാക്കിയുമാണ് കാണുന്നത്.')],
 'മാർജിനും മാർക്കപ്പും\nവ്യത്യാസം തിരിച്ചറിയുക', topics.CTAS['price'][1], theme='new',
 cap_ml='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം പല ബിസിനസ്സുകാരെയും കുഴപ്പിക്കാറുണ്ട്. 50% മാർക്കപ്പ് ഇട്ടാൽ അത് 50% ലാഭമല്ല എന്ന് തിരിച്ചറിയുക. ഇത് കൃത്യമായി കണക്കാക്കിയാൽ മാത്രമേ നിങ്ങളുടെ ലാഭം ശരിയായി അറിയാൻ കഴിയൂ. ഇതിനെക്കുറിച്ച് കൂടുതൽ സംശയമുണ്ടോ?',
 cap_en='The difference between margin and markup confuses many business owners. Realize that a 50% markup is not a 50% profit. Only by calculating this correctly can you know your true profit. Do you have more doubts about this?',
 cap_mg='Marginum markupum thammilulla vyathyasam palareyum kuzhappikkarundu. 50% markup ittal athu 50% laabham alla. Ithinekkurichu kooduthal samshayam undo?')

duo('pzd078', 'new_product_price', 'B', 'classroom', 'പാക്കറ്റ് സാധനങ്ങൾ\nMRP-യേക്കാൾ കൂടുതൽ\nവിലയ്ക്ക് വിൽക്കാമോ?', [('A', 'wide', 'ആദർശേ, ഹോട്ടലുകളിൽ പാക്കറ്റ് സാധനങ്ങൾക്ക് MRP-യേക്കാൾ കൂടുതൽ വാങ്ങാൻ പറ്റുമോ?'), ('V', 'V', 'നിമ്മീ, ഇല്ല, നിയമപ്രകാരം പാക്കറ്റ് സാധനങ്ങൾ MRP-യേക്കാൾ കൂടുതൽ വിലയ്ക്ക് വിൽക്കാൻ പാടില്ല.'), ('A', 'A', 'ടാക്സ് ഇതിന് പുറമെ വാങ്ങാൻ പറ്റില്ലേ?'), ('V', 'wide', 'MRP എന്ന് പറഞ്ഞാൽ എല്ലാ ടാക്സും ഉൾപ്പെടെയുള്ള വിലയാണ്, അതിൽ കൂടുതൽ വാങ്ങുന്നത് തെറ്റാണ്.')],
 'MRP-യേക്കാൾ കൂടുതൽ\nവില ഈടാക്കരുത്', topics.CTAS['price'][0], theme='faq',
 cap_ml='പാക്കറ്റ് ചെയ്ത സാധനങ്ങൾ വിൽക്കുമ്പോൾ MRP-യേക്കാൾ കൂടുതൽ വില ഈടാക്കുന്നത് നിയമവിരുദ്ധമാണ്. എല്ലാ ടാക്സും ഉൾപ്പെടെയുള്ള വിലയാണ് MRP. ഷോപ്പുടമകൾക്കും ഡിസ്ട്രിബ്യൂട്ടർമാർക്കും ഇതിനുള്ളിൽ നിന്നുള്ള ലാഭം മുൻകൂട്ടി നിശ്ചയിക്കണം. ഈ വിവരം പ്രവാസിയായ സഹോദരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='It is illegal to charge more than the MRP for packaged goods. MRP is the price inclusive of all taxes. Shop owners and distributors must determine their margin within this. Send this to your brother in the Gulf.',
 cap_mg='Packet cheytha sadhanangal vilkkumbol MRP-yekkal kooduthal vila eedakkunnath niyamaviruddham aanu. Ee vivaram pravasiyaaya sahodharanu ayachu kodukkoo.')

