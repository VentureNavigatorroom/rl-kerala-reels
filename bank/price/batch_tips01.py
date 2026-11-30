# price tips 01 (30 Nov, 19:17 run), theme="tip". Facts only from topics.FACTS_PRICE; percentages only.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('pzt001', 'home_seller_price', 'A', 'home', 'ചെലവിന്റെ\nലിസ്റ്റിൽ\nഏഴ് വരി', [('A', 'wide', 'അരുണേ, ഒരു സാധനത്തിന്റെ ചെലവ് കണക്കാക്കാൻ എന്തൊക്കെ എഴുതണം?'), ('V', 'V', 'സ്നേഹേ, സാധനം, നിന്റെ സമയം, വാടകയും ബില്ലും, പാക്കിങ്, ഡെലിവറി, ഗേറ്റ്‌വേ ചാർജ്, റിട്ടേൺ.'), ('A', 'A', 'പിന്നെ GST?'), ('V', 'V', 'രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ അതും വേറെ കാണിക്കണം. എല്ലാം കഴിഞ്ഞിട്ടേ ലാഭം.'), ('A', 'wide', 'ഒരു വരി വിട്ടാൽ ലാഭം കുറയും.'), ('V', 'wide', 'ലിസ്റ്റ് ആദ്യം.')],
 'ലിസ്റ്റ് ആദ്യം,\nനിരക്ക് പിന്നെ', topics.CTA_PRICING, theme='tip',
 cap_ml='ടിപ്പ്: നിരക്ക് ഇടും മുമ്പ് ചെലവിന്റെ ലിസ്റ്റ്: സാധനം, സ്വന്തം സമയം, വാടകയും ബില്ലും, പാക്കിങ്, ഡെലിവറി, പേയ്‌മെന്റ് ഗേറ്റ്‌വേ ചാർജ്, റിട്ടേൺ. GST രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ GST വേറെ. നിങ്ങളുടെ ലിസ്റ്റിൽ എത്ര വരിയുണ്ട്?',
 cap_en="Tip: before you set a price, list every cost: materials, your time, rent and bills, packing, delivery, payment gateway charges, returns. GST on top if registered. How many lines are on your list?",
 cap_mg='Tip: nirakku idum mumpu chelavinte list: saadhanam, swantham samayam, vaadakayum billum, packing, delivery, payment gateway charge, return. GST registration undenkil GST vere. Ningalude list-il ethra variyundu?')

duo('pzt002', 'price_raise', 'B', 'tailor', 'നിരക്ക് കൂട്ടുമ്പോൾ\nഒരു മാസം\nമുമ്പ് പറയൂ', [('A', 'wide', 'മോഹനേട്ടാ, തുണിക്കൂലി കൂട്ടണം. ഒറ്റയടിക്ക് പറഞ്ഞാൽ ആളുകൾ പോകുമോ?'), ('V', 'V', 'ഉഷേ, മുൻകൂട്ടി അറിയിക്ക്. ഏത് തീയതി മുതൽ, എന്തുകൊണ്ട് എന്ന് ലളിതമായി.'), ('A', 'A', 'കാരണം പറയണോ?'), ('V', 'V', 'ചെലവ് കൂടി എന്ന് സത്യം പറഞ്ഞാൽ സ്ഥിരം കസ്റ്റമർ മനസ്സിലാക്കും. നേരത്തെ ബുക്ക് ചെയ്തവർക്ക് പഴയ നിരക്ക്.'), ('A', 'wide', 'അറിയിപ്പ്, കാരണം, തീയതി.'), ('V', 'wide', 'അത്ര മതി.')],
 'അറിയിപ്പ്,\nകാരണം, തീയതി', topics.CTA_PRICING, theme='tip',
 cap_ml='ടിപ്പ്: നിരക്ക് കൂട്ടുമ്പോൾ മുൻകൂട്ടി അറിയിക്കൂ: ഏത് തീയതി മുതൽ, എന്തുകൊണ്ട്. നേരത്തെ ഏറ്റ ഓർഡറുകൾ പഴയ നിരക്കിൽ തീർക്കൂ. സത്യസന്ധമായ കാരണം സ്ഥിരം കസ്റ്റമർമാർ മനസ്സിലാക്കും. നിങ്ങൾ അവസാനം എപ്പോഴാണ് നിരക്ക് മാറ്റിയത്?',
 cap_en='Tip: when you raise prices, tell customers in advance: from which date and why. Finish orders already taken at the old rate. Regulars understand an honest reason. When did you last change your rates?',
 cap_mg='Tip: nirakku koottumpol munkootti ariyikku: ethu theeyathi muthal, enthukondu. Nerathe etta order-ukal pazhaya nirakkil theerkku. Sathyasandhamaaya kaaranam sthiram customer-maar manassilaakkum. Ningal avasaanam eppozhaanu nirakku maattiyathu?')

duo('pzt003', 'discount_trap', 'A', 'mall', 'ഡിസ്കൗണ്ട്\nഇടും മുമ്പ്\nഒരു ചോദ്യം', [('A', 'wide', 'ജാഫറേ, ഓണം സെയിലിന് എത്ര ശതമാനം ഡിസ്കൗണ്ട് ഇടാം?'), ('V', 'V', 'സുമയ്യേ, ഒരു ചോദ്യം: ഡിസ്കൗണ്ട് കഴിഞ്ഞ് ഓരോ സാധനത്തിനും ചെലവിന് മുകളിൽ എത്ര ബാക്കി?'), ('A', 'A', 'ചിലതിന് ഒന്നും ബാക്കിയില്ല.'), ('V', 'V', 'അവയ്ക്ക് ഡിസ്കൗണ്ട് വേണ്ട. മാർജിൻ ഉള്ളവയ്ക്ക് മാത്രം, കുറച്ച് ദിവസത്തേക്ക് മാത്രം.'), ('A', 'wide', 'എല്ലാത്തിനും ഒരേ ശതമാനം വേണ്ട.'), ('V', 'wide', 'ചെലവിന് മുകളിൽ നിൽക്കണം.')],
 'ഡിസ്കൗണ്ട്\nചെലവിന് മുകളിൽ', topics.CTA_MARGIN, theme='tip',
 cap_ml='ടിപ്പ്: ഡിസ്കൗണ്ട് ഇടും മുമ്പ് ഓരോ സാധനത്തിനും ചോദിക്കൂ: ഡിസ്കൗണ്ട് കഴിഞ്ഞ് ചെലവിന് മുകളിൽ എത്ര ബാക്കി? ഒന്നും ബാക്കിയില്ലാത്തവയ്ക്ക് ഡിസ്കൗണ്ട് വേണ്ട; മാർജിൻ ഉള്ളവയ്ക്ക്, കുറച്ച് ദിവസം മാത്രം. നിങ്ങളുടെ അടുത്ത സെയിൽ എപ്പോഴാണ്?',
 cap_en="Tip: before a discount, ask for each item: after the discount, how much is left above cost? No discount on items with nothing left; only on items with margin, and only for a few days. When's your next sale?",
 cap_mg='Tip: discount idum mumpu oro saadhanathinum chodikku: discount kazhinju chelavinu mukalil ethra baakki? Onnum baakkiyillaathavaykku discount venda; margin ullavaykku, kurachu divasam maathram. Ningalude adutha sale eppozhaanu?')

duo('pzt004', 'service_pricing', 'B', 'homestay', 'ക്വോട്ടിൽ\nഎന്ത് ഇല്ല\nഎന്നും എഴുതൂ', [('A', 'wide', 'ജോമോനേ, ഹോംസ്റ്റേ പാക്കേജിൽ ഭക്ഷണം ഉണ്ടെന്ന് അതിഥി കരുതി. ഞാൻ അങ്ങനെ പറഞ്ഞില്ല.'), ('V', 'V', 'ടീനേ, നിരക്കിൽ എന്ത് ഉൾപ്പെടും എന്ന് മാത്രമല്ല, എന്ത് ഉൾപ്പെടില്ല എന്നും എഴുതണം.'), ('A', 'A', 'ഭക്ഷണം, പിക്കപ്പ്, ട്രെക്കിങ്?'), ('V', 'V', 'അതെ. ഉണ്ട്, ഇല്ല, അധികം എത്ര ശതമാനം എന്ന് വ്യക്തമായി. GST ഉൾപ്പെടെയോ എന്നും.'), ('A', 'wide', 'വ്യക്തമായാൽ തർക്കമില്ല.'), ('V', 'wide', 'നല്ല റിവ്യൂവും.')],
 'ഉണ്ട്, ഇല്ല,\nരണ്ടും എഴുതൂ', topics.CTA_PRICING, theme='tip',
 cap_ml='ടിപ്പ്: സർവീസ് നിരക്കിൽ എന്ത് ഉൾപ്പെടും എന്ന് മാത്രമല്ല, എന്ത് ഉൾപ്പെടില്ല എന്നും എഴുതൂ. GST ഉൾപ്പെടെയോ അധികമോ എന്നും. വ്യക്തമായ ക്വോട്ട് തർക്കം ഒഴിവാക്കും. നിങ്ങളുടെ ക്വോട്ടിൽ "ഉൾപ്പെടില്ല" ഭാഗം ഉണ്ടോ?',
 cap_en="Tip: in a service quote, write what's included AND what isn't, and whether GST is included or extra. A clear quote avoids disputes. Does your quote have a \"not included\" part?",
 cap_mg='Tip: service nirakkil enthu ulppedum ennu maathramalla, enthu ulppedilla ennum ezhuthu. GST ulppedeyo adhikamo ennum. Vyakthamaaya quote tharkkam ozhivaakkum. Ningalude quote-il "ulppedilla" bhaagam undo?')
