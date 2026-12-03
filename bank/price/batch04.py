# price batch 04 (4 Dec, 04:17 refill): 5 3D reels, SHORT format (3 Dec rule). New situations beyond CURRICULUM price angles
# 1-23: markup then discount (24), combo packs (25), rush orders (26), friends-and-family discounts (27), free samples as a cost
# (28). Facts only from topics.FACTS_PRICE. Method and percentages only: never a rupee price, never our fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

# faq (angle 24): 30% markup, then a 30% sale discount; she thinks she is back at cost
duo("pzd020", "discount_trap", "A", "foodcourt", "30% കൂട്ടി, 30% കുറച്ചു.\nഒപ്പമെത്തിയോ?", [
 ("A","wide","ഡെന്നിസേ, ചെലവിൽ 30% കൂട്ടിയാണ് വിറ്റത്. സെയിലിന് 30% കുറച്ചു. ചെലവിൽ തന്നെയല്ലേ?"),
 ("V","V","മരിയേ, അല്ല. 30% കുറവ് കൂടിയ നിരക്കിലാണ്. ചെലവിലും ഏകദേശം 9% താഴെ പോകും."),
 ("A","A","അയ്യോ. എങ്കിൽ ഡിസ്കൗണ്ട് എപ്പോഴും ചെലവിന് മുകളിൽ നിർത്തണം."),
 ("V","wide","ശതമാനം ഒന്ന്, അടിത്തറ രണ്ട്.")],
 "ശതമാനം ഒന്ന്,\nഅടിത്തറ രണ്ട്", topics.CTA_MARGIN, theme="faq",
 cap_ml="ചെലവിൽ 30% മാർക്കപ്പ് (ചെലവിന് മുകളിൽ ചേർക്കുന്ന ലാഭം) ചേർത്ത ശേഷം 30% ഡിസ്കൗണ്ട് കൊടുത്താൽ ചെലവിൽ തിരിച്ചെത്തില്ല: ചെലവ് 100 ആണെങ്കിൽ 130, അതിൽ 30% കുറച്ചാൽ 91, അതായത് ചെലവിലും 9% താഴെ. ഡിസ്കൗണ്ട് ചെലവിന് മുകളിൽ മാത്രം. ഈ കണക്ക് നിങ്ങൾക്ക് അറിയാമായിരുന്നോ?",
 cap_en="A 30% markup (profit added on top of cost) followed by a 30% discount does not bring you back to cost: cost 100 becomes 130, and 30% off 130 is 91, about 9% below cost. Keep every discount above cost. Did you know this?",
 cap_mg="Chelavil 30% markup (chelavinu mukalil cherkkunna laabham) chertha shesham 30% discount koduthaal chelavil thirichetthilla: chelavu 100 aanenkil 130, athil 30% kurachaal 91, athaayathu chelavilum 9% thaazhe. Discount chelavinu mukalil maathram. Ee kanakku ningalkku ariyaamaayirunno?")

# new (angle 25): a tea-snack-juice combo sells well but the month's margin falls
duo("pzd021", "new_product_price", "B", "canteen", "കോംബോ ഹിറ്റ്.\nപക്ഷേ ലാഭം താഴെ", [
 ("A","wide","അമലേ, ചായ, കട്ലറ്റ്, ജ്യൂസ് കോംബോ നന്നായി പോകുന്നു. പക്ഷേ മാസാവസാനം ലാഭം കുറവ്."),
 ("V","V","ആതിരേ, മൂന്നിന്റെയും ചെലവ് കൂട്ടി നോക്കിയോ? ജ്യൂസിനാണ് ചെലവ് കൂടുതൽ."),
 ("A","A","ഇല്ല. കോംബോ നിരക്ക് മൂന്ന് ചെലവും ചേർത്തതിന് മുകളിലാക്കാം."),
 ("V","wide","കോംബോയിലും ഓരോ ചെലവും എണ്ണണം.")],
 "കോംബോയിലും\nഓരോ ചെലവും എണ്ണൂ", topics.CTA_PRICING, theme="new",
 cap_ml="കോംബോ ഓഫർ ഒരുതരം ഡിസ്കൗണ്ടാണ്. കോംബോയിലെ ഓരോ സാധനത്തിന്റെയും ചെലവ് (സാധനം, പാക്കിംഗ്, ഗ്യാസ്, ജോലി) കൂട്ടി, ആ ആകെ ചെലവിന് മുകളിലാണ് കോംബോ നിരക്ക് എന്ന് ഉറപ്പാക്കൂ; ഏറ്റവും ചെലവേറിയ സാധനം ആദ്യം നോക്കൂ. നിങ്ങളുടെ കടയിൽ കോംബോ ഉണ്ടോ?",
 cap_en="A combo offer is a kind of discount. Add up the cost of every item in it (materials, packing, gas, labour) and make sure the combo rate stays above that total; check the costliest item first. Do you sell combos?",
 cap_mg="Combo offer oruthharam discount-aanu. Combo-yile oro saadhanathinteyum chelavu (saadhanam, packing, gas, joli) kootti, aa aake chelavinu mukalilaanu combo nirakku ennu urappaakkoo; ettavum chelavereeya saadhanam aadyam nokkoo. Ningalude kadayil combo undo?")

# new (angle 26): a client wants a logo by tomorrow morning at the normal rate
duo("pzd022", "service_pricing", "A", "gulfoffice", "\"നാളെ രാവിലെ വേണം\".\nഅതേ നിരക്കോ?", [
 ("A","wide","ആസിഫേ, ക്ലയന്റിന് ലോഗോ നാളെ രാവിലെ വേണം. സാധാരണ മൂന്ന് ദിവസം. നിരക്ക് അതേ മതിയോ?"),
 ("V","V","ഷഹാനേ, രാത്രി പണി, മറ്റ് ജോലികൾ മാറ്റിവെക്കൽ. അതും ചെലവാണ്. അർജന്റിന് വേറെ നിരക്ക്."),
 ("A","A","ശരി. ക്വോട്ടിൽ സാധാരണ സമയവും അർജന്റ് നിരക്കും രണ്ടും എഴുതാം."),
 ("V","wide","വേഗത്തിനും ഒരു നിരക്കുണ്ട്.")],
 "വേഗത്തിനും\nഒരു നിരക്കുണ്ട്", topics.CTA_PRICING, theme="new",
 cap_ml="സർവീസ് ബിസിനസിൽ 'നാളെ തന്നെ വേണം' എന്ന ജോലിക്ക് രാത്രി പണിയും മറ്റ് ജോലികൾ മാറ്റിവെക്കലും ചെലവാണ്; ക്ലയന്റിന് കിട്ടുന്ന ഗുണവും കൂടുതലാണ്. ക്വോട്ടിൽ സാധാരണ സമയവും അർജന്റ് നിരക്കും രണ്ടും എഴുതൂ, ജിഎസ്ടി ഉൾപ്പെടെയാണോ എന്നും. ഫ്രീലാൻസ് ചെയ്യുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="In a service business, a 'need it tomorrow' job costs you night work and pushed-back projects, and it is worth more to the client. Put both the normal timeline and an urgent rate in your quote, and say whether GST is included. Send this to a freelancer.",
 cap_mg="Service business-il 'naale thanne venam' enna jolikku raathri paniyum mattu jolikal maattivekkalum chelavaanu; client-inu kittunna gunavum kooduthalaanu. Quote-il saadhaarana samayavum urgent nirakkum randum ezhuthoo, GST ulppedeyaano ennum. Freelance cheyyunna oraalkku ayakkoo.")

# new (angle 27): half the home-baking orders are friends and relatives, all at a special rate below cost
duo("pzd023", "home_seller_price", "B", "balcony", "കൂട്ടുകാർക്ക് സ്പെഷ്യൽ നിരക്ക്.\nകച്ചവടം നഷ്ടത്തിൽ", [
 ("A","wide","വിവേകേ, ഹോം ബേക്കിംഗ് ഓർഡറിൽ പകുതിയും കൂട്ടുകാരും ബന്ധുക്കളും. എല്ലാവർക്കും കുറച്ചു."),
 ("V","V","അമ്മൂ, ആ കുറവ് ചെലവിന് മുകളിലാണോ? താഴെയാണെങ്കിൽ ഓരോ ഓർഡറും നഷ്ടം."),
 ("A","A","താഴെയാ. ഇനി ചെലവിന് മുകളിൽ ഒരു ചെറിയ കുറവ് മാത്രം, എല്ലാവർക്കും ഒന്ന്."),
 ("V","wide","കുറവ് കൊടുക്കാം, നഷ്ടം കൊടുക്കരുത്.")],
 "കുറവ് കൊടുക്കാം,\nനഷ്ടം കൊടുക്കരുത്", topics.CTA_PRICING, theme="faq",
 cap_ml="വീട്ടിൽ നിന്ന് വിൽക്കുന്നവർക്ക് ആദ്യ ഓർഡറുകൾ കൂടുതലും കൂട്ടുകാരും ബന്ധുക്കളുമാകും. അവർക്ക് കുറവ് കൊടുക്കാം, പക്ഷേ ചെലവിന് മുകളിൽ മാത്രം: സാധനം, ഗ്യാസ്, പാക്കിംഗ്, ഡെലിവറി, നിങ്ങളുടെ സമയം. എല്ലാവർക്കും ഒരേ കുറവ്, പിന്നെ പരാതിയില്ല. ഹോം ബിസിനസ് നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="For home sellers, the first orders are mostly friends and relatives. You can give them a discount, but only above cost: materials, gas, packing, delivery and your own time. One discount for all, so nobody feels left out. Send this to someone running a home business.",
 cap_mg="Veettil ninnu vilkkunnavarkku aadya order-ukal kooduthalum koottukaarum bandhukkalumaakum. Avarkku kuravu kodukkaam, pakshe chelavinu mukalil maathram: saadhanam, gas, packing, delivery, ningalude samayam. Ellaavarkkum ore kuravu, pinne paraathiyilla. Home business nadathunna oraalkku ayakkoo.")

# new (angle 28): a new honey brand gave away a hundred free samples and left them out of the cost
duo("pzd024", "new_product_price", "A", "farm", "നൂറ് ഫ്രീ സാമ്പിൾ.\nചെലവ് ആരുടെ കണക്കിൽ?", [
 ("A","wide","ഗോപീ, പുതിയ തേൻ ബ്രാൻഡിന് നൂറ് ഫ്രീ സാമ്പിൾ കൊടുത്തു. നിരക്കിൽ അത് കൂട്ടിയില്ല."),
 ("V","V","വാസുവേ, സാമ്പിളും ചെലവാണ്. ആദ്യ മാസങ്ങളിലെ വിൽപ്പനയിൽ അതും തിരിച്ചു പിടിക്കണം."),
 ("A","A","ശരി. സാമ്പിൾ എണ്ണം ആദ്യമേ നിശ്ചയിച്ച് ചെലവിന്റെ ലിസ്റ്റിൽ ചേർക്കാം."),
 ("V","wide","ഫ്രീ കൊടുത്തതും കണക്കിൽ വരണം.")],
 "ഫ്രീ കൊടുത്തതും\nകണക്കിൽ വരണം", topics.CTA_MARGIN, theme="new",
 cap_ml="പുതിയ ഉൽപ്പന്നം പരിചയപ്പെടുത്താൻ കൊടുക്കുന്ന ഫ്രീ സാമ്പിളുകളും ചെലവാണ്. എത്ര സാമ്പിൾ എന്ന് ആദ്യമേ നിശ്ചയിക്കൂ, അത് ചെലവിന്റെ ലിസ്റ്റിൽ ചേർക്കൂ, ആദ്യ മാസങ്ങളിലെ മാർജിനിൽ (വിൽക്കുന്ന നിരക്കിലെ ലാഭ ശതമാനം) അത് തിരിച്ചു പിടിക്കുന്നുണ്ടോ എന്ന് നോക്കൂ. നിങ്ങൾ സാമ്പിൾ കൊടുക്കാറുണ്ടോ?",
 cap_en="Free samples to launch a new product are a cost too. Decide upfront how many you will give, add them to your cost list, and check that your first months' margin (profit as a share of the selling price) wins them back. Do you give samples?",
 cap_mg="Puthiya ulppannam parichayappeduthaan kodukkunna free sample-ukalum chelavaanu. Ethra sample ennu aadyame nishchayikkoo, athu chelavinte list-il cherkkoo, aadya maasangalile margin-il (vilkkunna nirakkile laabha shathamaanam) athu thirichu pidikkunnundo ennu nokkoo. Ningal sample kodukkaarundo?")
