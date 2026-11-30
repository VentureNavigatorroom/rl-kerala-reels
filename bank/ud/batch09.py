# Udyam batch 09 (1 Dec): fix-it reels for unpaid micro / small suppliers (MSME Samadhaan, facilitation council, interest).
# Facts only from topics.FACTS_UD. Never promise recovery or an outcome. People, firms, towns and numbers invented.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_UDYAM, CTA_MSME = topics.CTA_UDYAM, topics.CTA_MSME

duo("yd057", "supplier_unpaid", "A", "library", "60 ദിവസം കഴിഞ്ഞു.\nബയർ ഫോൺ എടുക്കുന്നില്ല.\nഇനി എവിടെ പരാതി?", [
 ("A","wide","അനൂപേ, കോളേജിന് 80 ഷെൽഫ് ഉണ്ടാക്കി കൊടുത്തിട്ട് 60 ദിവസം. ഫോൺ എടുക്കുന്നില്ല. വക്കീലിനെ കാണണോ?"),
 ("V","V","ഗ്രീഷ്മേ, നിന്റെ വർക്ക്ഷോപ്പിന് ഉദ്യം ഉണ്ടല്ലോ, മൈക്രോ വിഭാഗത്തിൽ. എങ്കിൽ ആദ്യം MSME സമാധാൻ പോർട്ടൽ നോക്ക്."),
 ("A","A","സമാധാൻ? അത് എന്താ?"),
 ("V","wide","വൈകിയ പണത്തിന് മൈക്രോ, സ്മോൾ സംരംഭങ്ങൾ പരാതി കൊടുക്കുന്ന സർക്കാർ പോർട്ടൽ. പരാതി ഫെസിലിറ്റേഷൻ കൗൺസിലിലേക്ക് പോകും."),
 ("A","A","ഇൻവോയ്സും ഡെലിവറി രേഖയും എടുത്തു വെക്കാം."),
 ("V","V","പരാതി ഉറക്കെയല്ല, രേഖയോടെ.")],
 "വൈകിയ പണം:\nMSME സമാധാൻ പോർട്ടൽ", CTA_MSME, theme="faq",
 cap_ml="ഉദ്യം ഉള്ള മൈക്രോ, സ്മോൾ നിർമ്മാണ, സേവന യൂണിറ്റിന് ബയർ 45 ദിവസത്തിനപ്പുറം പണം വൈകിച്ചാൽ MSME സമാധാൻ പോർട്ടലിൽ പരാതി നൽകാം; അത് ഫെസിലിറ്റേഷൻ കൗൺസിലിലേക്ക് പോകും. ഇൻവോയ്സ്, ഡെലിവറി രേഖ കയ്യിൽ വെക്കൂ. ഫലം ഉറപ്പല്ല. നിങ്ങളുടെ പണം എത്ര ദിവസമായി വൈകുന്നു?",
 cap_en="If a buyer delays payment beyond 45 days, a micro or small manufacturing or service unit with Udyam can complain on the MSME Samadhaan portal, which goes to the facilitation council. Keep invoices and delivery proof. No outcome is guaranteed. How late is your payment?",
 cap_mg="Udyam ulla micro, small nirmmaana, sevana unit-inu buyer 45 divasathinappuram panam vaikichaal MSME Samadhaan portal-il paraathi nalkaam; athu facilitation council-ilekku pokum. Invoice, delivery rekha kayyil vekkoo. Phalam urappalla. Ningalude panam ethra divasamaayi vaikunnu?")

duo("yd058", "supplier_unpaid", "B", "rooftop", "ബയർ: \"90 ദിവസം\nഞങ്ങളുടെ രീതിയാ\"\nഎഴുതിയത് 30", [
 ("A","wide","ശ്യാമേ, ഹോട്ടൽ ചെയിൻ പറയുന്നു 90 ദിവസം അവരുടെ രീതിയാണ് എന്ന്. പർച്ചേസ് ഓർഡറിൽ 30 ദിവസം എന്നാണ് എഴുതിയത്."),
 ("V","V","ആര്യേ, നിന്റെ ബേക്കറി യൂണിറ്റിന് ഉദ്യം ഉണ്ടല്ലോ. എഴുതി സമ്മതിച്ച സമയം കഴിഞ്ഞാൽ നിയമം നിന്റെ പക്ഷത്താണ്."),
 ("A","A","അതായത് പലിശ ചോദിക്കാമോ?"),
 ("V","wide","നിയമപ്രകാരം ബയർ RBI ബാങ്ക് നിരക്കിന്റെ മൂന്നിരട്ടി കൂട്ടുപലിശ തരണം. ഇൻവോയ്സിൽ ഇത് ഓർമ്മിപ്പിച്ച് എഴുതാം."),
 ("A","A","അവരുടെ രീതി അല്ല, എഴുതിയ തീയതി."),
 ("V","V","ഓർഡറിലെ അക്കം ആണ് നിയമം വായിക്കുന്നത്.")],
 "വൈകിയാൽ\nമൂന്നിരട്ടി കൂട്ടുപലിശ", CTA_UDYAM, theme="faq",
 cap_ml="ഉദ്യം ഉള്ള മൈക്രോ, സ്മോൾ നിർമ്മാണ, സേവന യൂണിറ്റുകൾക്ക് ബയർ 15 ദിവസത്തിനകം, അല്ലെങ്കിൽ എഴുതി സമ്മതിച്ച സമയത്ത് (45 ദിവസം വരെ) പണം തരണം; വൈകിയാൽ RBI ബാങ്ക് നിരക്കിന്റെ മൂന്നിരട്ടി കൂട്ടുപലിശ. പിരിച്ചെടുക്കൽ ഉറപ്പല്ല. നിങ്ങളുടെ ഓർഡറിൽ പേയ്‌മെന്റ് ദിവസം എഴുതാറുണ്ടോ?",
 cap_en="Buyers must pay micro and small manufacturing and service units with Udyam within 15 days, or the agreed time up to 45 days; after that they owe compound interest at three times the RBI bank rate. Recovery is not guaranteed. Do your orders state the payment days?",
 cap_mg="Udyam ulla micro, small nirmmaana, sevana unit-ukalkku buyer 15 divasathinakam, allenkil ezhuthi sammathicha samayathu (45 divasam vare) panam tharanam; vaikiyaal RBI bank nirakkinte moonniratti koottupalisha. Pirichedukkal urappalla. Ningalude order-il payment divasam ezhuthaarundo?")

duo("yd059", "supplier_unpaid", "C", "beach", "\"പരാതി കൊടുത്താൽ\nബയർ പിന്നെ\nഓർഡർ തരില്ല\"", [
 ("A","wide","നിഖിലേ, റിസോർട്ട് മൂന്ന് മാസമായി ലോൺഡ്രി ബിൽ തന്നിട്ടില്ല. പരാതി കൊടുത്താൽ പിന്നെ അവർ വിളിക്കില്ല."),
 ("V","V","ദിവ്യേ, പരാതിക്ക് മുമ്പ് ഒരു പടി ഉണ്ട്. ഇൻവോയ്സ് തീയതിയും നിയമപ്രകാരമുള്ള സമയവും ഓർമ്മിപ്പിച്ച് ഒരു മാന്യമായ കത്ത്."),
 ("A","A","കത്ത് കൊണ്ട് എന്ത് മാറും?"),
 ("V","wide","അവരുടെ അക്കൗണ്ട്സിന് അറിയാം, വൈകിയാൽ പലിശയും നികുതി ഇളവ് പോകലും വരും എന്ന്. പലപ്പോഴും അവിടെ തന്നെ തീരും."),
 ("A","A","തീർന്നില്ലെങ്കിൽ സമാധാൻ പോർട്ടൽ."),
 ("V","V","ബന്ധം സൂക്ഷിക്കാം, പക്ഷേ ബിൽ മറക്കരുത്.")],
 "ആദ്യം കത്ത്,\nപിന്നെ പോർട്ടൽ", CTA_MSME, theme="faq",
 cap_ml="വൈകിയ പണത്തിന് പരാതിക്ക് മുമ്പ്, ഇൻവോയ്സ് തീയതിയും നിയമപ്രകാരമുള്ള സമയവും പലിശയും ഓർമ്മിപ്പിച്ച് ഒരു രേഖാമൂലമുള്ള കത്ത്. തീർന്നില്ലെങ്കിൽ ഉദ്യം ഉള്ള മൈക്രോ, സ്മോൾ യൂണിറ്റിന് MSME സമാധാൻ പോർട്ടൽ. ഫലം ഉറപ്പല്ല. നിങ്ങൾ ആദ്യം വിളിക്കുമോ, എഴുതുമോ?",
 cap_en="Before a complaint, send a polite written reminder with the invoice date, the legal payment time and the interest. If that fails, a micro or small unit with Udyam can use the MSME Samadhaan portal. No outcome is guaranteed. Do you call first or write first?",
 cap_mg="Vaikiya panathinu paraathikku mumpu, invoice theeyathiyum niyamaprakaaramulla samayavum palishayum ormmippichu oru rekhaamoolamulla kathu. Theernnillenkil Udyam ulla micro, small unit-inu MSME Samadhaan portal. Phalam urappalla. Ningal aadyam vilikkumo, ezhuthumo?")
