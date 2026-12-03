# iec batch 13 (4 Dec): import clearance, SHORT format (3 Dec rule: 4 dialogue lines). CURRICULUM iec add-on angle 12 (mistakes)
# plus new situations on angles 2 (surcharge and IGST stack), 3 (BIS QCO), 6 (HS code per item), 4/7/10 (using the days at sea),
# 8 (sample vs bulk). Facts only from topics.FACTS_IEC (IMPORT CLEARANCE). No duty rates as fixed, no clearance times, no fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('ied210', 'first_import', 'A', 'office', 'ആദ്യ ഇറക്കുമതി.\n3 തെറ്റ്,\nഒരു കണ്ടെയ്നർ', [
 ('A', 'wide', 'അജ്മലേ, കുട ഫ്രെയിം ഇറക്കി. കോഡ് നോക്കിയില്ല, ചെലവ് കൂട്ടിയില്ല, പേപ്പർ വൈകി.'),
 ('V', 'V', 'സുമയ്യാ, മൂന്നും ഓർഡറിന് മുമ്പേ. ആദ്യം എച്ച്എസ് കോഡ്: സാധനത്തിന്റെ കസ്റ്റംസ് നമ്പർ.'),
 ('A', 'A', 'പിന്നെ ഡ്യൂട്ടി, പോർട്ട്, ബ്രോക്കർ ചേർത്ത മൊത്തം ചെലവ്. കപ്പലിന് മുമ്പേ കസ്റ്റംസ് അപേക്ഷ.'),
 ('V', 'wide', 'ഇറക്കുമതിയിൽ ഓർഡർ ആദ്യമല്ല, അവസാനം.')],
 'ഓർഡർ ആദ്യമല്ല,\nഅവസാനം', topics.CTA_IEC, theme='faq', names=('സുമയ്യ', 'അജ്മൽ'),
 cap_ml='ആദ്യ ഇറക്കുമതിയിലെ 3 സാധാരണ തെറ്റുകൾ: എച്ച്എസ് കോഡ് (ഓരോ സാധനത്തിനും കസ്റ്റംസ് ഉപയോഗിക്കുന്ന നമ്പർ) നോക്കാതെ ഓർഡർ, ഡ്യൂട്ടി, പോർട്ട്, ബ്രോക്കർ ചെലവുകൾ ചേർത്ത മൊത്തം ചെലവ് കണക്കാക്കാതിരിക്കൽ, ബിൽ ഓഫ് എൻട്രി (കസ്റ്റംസിനുള്ള ഇറക്കുമതി അപേക്ഷ) വൈകൽ. മൂന്നും ഓർഡറിന് മുമ്പ് തീർക്കാം. ഇതിൽ ഏത് തെറ്റാണ് നിങ്ങൾക്ക് പറ്റിയത്?',
 cap_en="Three common first-import mistakes: ordering without checking the HS code (the number customs uses for each kind of goods), not adding duty, port and broker costs into the total landed cost, and filing the Bill of Entry (the import declaration to customs) late. All three can be settled before you order. Which one happened to you?",
 cap_mg='Aadya irakkumathiyile 3 saadhaarana thettukal: HS code (oro saadhanathinum customs upayogikkunna number) nokkaathe order, duty, port, broker chelavukal chertha mottham chelavu kanakkaakkaathirikkal, bill of entry (customs-inulla import apeksha) vaikal. Moonnum order-inu mumbu theerkkaam. Ithil ethu thettaanu ningalkku pattiyathu?')

duo('ied211', 'importer', 'B', 'library', 'സപ്ലയർ: "ബിഐഎസ്\nഎന്റെ പ്രശ്നമല്ല"', [
 ('A', 'wide', 'ഹാരിസേ, സോക്സിന് പോളിസ്റ്റർ നൂൽ ഓർഡർ ചെയ്തു. ബിഐഎസ് തന്റെ പ്രശ്നമല്ലെന്ന് സപ്ലയർ.'),
 ('V', 'V', 'നസ്രിനേ, നോക്കേണ്ടത് നീയാണ്. ചില പോളിസ്റ്റർ നൂലിന് ബിഐഎസ് നിലവാര മുദ്ര നിർബന്ധം.'),
 ('A', 'A', 'ആ ലിസ്റ്റ് ഇടയ്ക്കിടെ മാറും എന്നല്ലേ? അപ്പോ ഓർഡർ ഇടുന്ന ദിവസം തന്നെ നോക്കണം.'),
 ('V', 'wide', 'പഴയ ഓർമ്മയല്ല, ഇന്നത്തെ ലിസ്റ്റ്.')],
 'പഴയ ഓർമ്മയല്ല,\nഇന്നത്തെ ലിസ്റ്റ്', topics.CTA_IEC, theme='crm', names=('നസ്രിൻ', 'ഹാരിസ്'),
 cap_ml='ബിഐഎസ് ക്വാളിറ്റി കൺട്രോൾ ഓർഡർ (ലിസ്റ്റിലുള്ള സാധനങ്ങൾക്ക് ഇന്ത്യൻ നിലവാര സർട്ടിഫിക്കേഷൻ നിർബന്ധമാക്കുന്ന ഉത്തരവ്) ചില പോളിസ്റ്റർ നൂലുകൾ പോലുള്ള തുണിത്തരങ്ങൾക്കും ബാധകമാണ്. ലിസ്റ്റ് ഇടയ്ക്കിടെ മാറും, അതുകൊണ്ട് ഓർഡർ ഇടുന്ന സമയത്ത് തന്നെ പരിശോധിക്കുക. നിങ്ങളുടെ സാധനം ലിസ്റ്റിലുണ്ടോ എന്ന് നോക്കിയോ?',
 cap_en="A BIS Quality Control Order (an order that makes Indian standards certification compulsory for the listed goods) covers some textile items such as certain polyester yarns. The list changes often, so check it when you place the order. Have you checked whether your product is on it?",
 cap_mg='BIS Quality Control Order (listil ulla saadhanangalkku Indian nilavaara certification nirbandhamaakkunna uttharavu) chila polyester noolukal polulla thunitharangalkkum baadhakamaanu. List idaykkide maarum, athukondu order idunna samayathu thanne parishodhikkuka. Ningalude saadhanam list-il undo ennu nokkiyo?')

duo('ied212', 'importer', 'A', 'metro', 'ഇൻവോയ്സിൽ ഒറ്റ\nവരി: "ആക്സസറീസ്".\nഉള്ളിൽ 12 തരം', [
 ('A', 'wide', 'ആഷിക്കേ, സലൂൺ സാധനങ്ങൾ 12 തരം. സപ്ലയർ ഇൻവോയ്സിൽ ഒറ്റ വരി എഴുതി: ആക്സസറീസ്.'),
 ('V', 'V', 'ഷബ്നേ, ഓരോ തരം സാധനത്തിനും വെവ്വേറെ എച്ച്എസ് കോഡ് വേണം. ഡ്യൂട്ടിയും അതനുസരിച്ച്.'),
 ('A', 'A', 'അപ്പോ 12 വരി, 12 കോഡ്. പായ്ക്കിംഗ് ലിസ്റ്റിലും അതുപോലെ. അയക്കും മുമ്പ് തിരുത്തിക്കാം.'),
 ('V', 'wide', 'ഒറ്റ വാക്കിൽ എഴുതിയാൽ, ഒരുപാട് ചോദ്യം.')],
 'ഒറ്റ വാക്ക്,\nഒരുപാട് ചോദ്യം', topics.CTA_IEC, theme='faq', names=('ഷബ്ന', 'ആഷിക്'),
 cap_ml='ഒരു ഷിപ്പ്മെന്റിൽ പല തരം സാധനങ്ങളുണ്ടെങ്കിൽ ഓരോന്നിനും ശരിയായ എച്ച്എസ് കോഡ് (കസ്റ്റംസ് ഉപയോഗിക്കുന്ന സാധന നമ്പർ) വേണം; ഡ്യൂട്ടി അതനുസരിച്ചാണ്. ഇൻവോയ്സും പായ്ക്കിംഗ് ലിസ്റ്റും ബിൽ ഓഫ് ലേഡിംഗും ഒരുപോലെ ആകണം. അയക്കും മുമ്പ് സപ്ലയറോട് ഓരോ ഇനവും വെവ്വേറെ എഴുതാൻ പറയൂ. നിങ്ങളുടെ ഇൻവോയ്സിൽ എത്ര വരിയുണ്ട്?',
 cap_en="If one shipment has several kinds of goods, each needs its correct HS code (the number customs uses for each kind of goods), and the duty follows it. The invoice, packing list and bill of lading must match. Ask your supplier to list each item separately before shipping. How many lines does your invoice have?",
 cap_mg='Oru shipment-il pala tharam saadhanangal undenkil oronninum shariyaaya HS code (customs upayogikkunna saadhana number) venam; duty athanusarichaanu. Invoice-um packing list-um bill of lading-um orupole aakanam. Ayakkum mumbu supplier-odu oro inavum vevvere ezhuthaan parayoo. Ningalude invoice-il ethra variyundu?')

duo('ied213', 'first_import', 'B', 'rooftop', 'കപ്പൽ കടലിൽ\n20 ദിവസം.\nഞാൻ വെറുതെ ഇരിക്കണോ?', [
 ('A', 'wide', 'മുഹ്സിനേ, കിച്ചൺ റാക്കിന്റെ കണ്ടെയ്നർ കടലിൽ ഇരുപത് ദിവസം. അതുവരെ എനിക്ക് പണിയില്ലല്ലോ.'),
 ('V', 'V', 'റസിയാ, ബ്രോക്കർക്ക് രേഖ കൊടുക്ക്. ബിൽ ഓഫ് എൻട്രി 30 ദിവസം മുമ്പ് വരെ ഫയൽ ചെയ്യാം.'),
 ('A', 'A', 'കടയിൽ വെക്കാനുള്ള പായ്ക്കറ്റിലെ ലേബലും ഇപ്പോൾ തന്നെ റെഡിയാക്കാം.'),
 ('V', 'wide', 'കപ്പൽ ഓടുമ്പോൾ പേപ്പറും ഓടണം.')],
 'കപ്പൽ ഓടുമ്പോൾ\nപേപ്പറും ഓടണം', topics.CTA_IEC, theme='new', names=('റസിയ', 'മുഹ്സിൻ'),
 cap_ml='ബിൽ ഓഫ് എൻട്രി (കസ്റ്റംസിനുള്ള ഇറക്കുമതി അപേക്ഷ) കപ്പൽ എത്തുന്നതിന് 30 ദിവസം മുമ്പ് വരെ ഫയൽ ചെയ്യാം; തലേന്ന് തീരും മുമ്പ് ഫയൽ ചെയ്യണം. കപ്പൽ കടലിലുള്ള ദിവസങ്ങളിൽ ബ്രോക്കർക്ക് രേഖകൾ കൊടുക്കാം, റീട്ടെയിൽ പായ്ക്കറ്റിന് ലീഗൽ മെട്രോളജി ലേബൽ (ഇറക്കുമതി ചെയ്തയാളുടെ പേര്, അഡ്രസ്, എംആർപി) റെഡിയാക്കാം. നിങ്ങളുടെ കപ്പൽ എന്ന് എത്തും?',
 cap_en="The Bill of Entry (the import declaration to customs) can be filed up to 30 days before the ship arrives, and must be filed by the end of the day before arrival. Use the days at sea to hand your documents to the broker and get Legal Metrology labels (importer's name, address, MRP) ready for retail packs. When does your ship arrive?",
 cap_mg='Bill of entry (customs-inulla import apeksha) kappal ethunnathinu 30 divasam mumbu vare file cheyyaam; thalennu theerum mumbu file cheyyanam. Kappal kadalil ulla divasangalil broker-kku rekhakal kodukkaam, retail packet-inu Legal Metrology label (irakkumathi cheythayaalude peru, address, MRP) ready aakkaam. Ningalude kappal ennu ethum?')

duo('ied214', 'importer', 'A', 'home', 'ഡ്യൂട്ടി മാത്രം\nകൂട്ടി. ബില്ലിൽ\n2 വരി കൂടി', [
 ('A', 'wide', 'ഷിനോജേ, ഡെനിം ഇറക്കിയപ്പോൾ ഡ്യൂട്ടി മാത്രം കൂട്ടി. കസ്റ്റംസ് ബില്ലിൽ വേറെ രണ്ട് വരി!'),
 ('V', 'V', 'ഡെയ്സീ, ഡ്യൂട്ടിയുടെ 10% സോഷ്യൽ വെൽഫെയർ സർചാർജ്. പിന്നെ എല്ലാം ചേർത്ത തുകയിൽ ഐജിഎസ്ടി.'),
 ('A', 'A', 'ഐജിഎസ്ടി, അതായത് ഇറക്കുമതി ജിഎസ്ടി. രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ ക്രെഡിറ്റ് എടുക്കാം, അല്ലേ?'),
 ('V', 'wide', 'ഡ്യൂട്ടി ഒരു വരിയല്ല, ഒരു ഗോവണിയാണ്.')],
 'ഡ്യൂട്ടി ഒരു വരിയല്ല,\nഒരു ഗോവണി', topics.CTA_IEC, theme='crm', names=('ഡെയ്സി', 'ഷിനോജ്'),
 cap_ml='ഇറക്കുമതി ചെലവ് പടിപടിയായാണ്: അടിസ്ഥാന കസ്റ്റംസ് ഡ്യൂട്ടി, അതിന്റെ 10% സോഷ്യൽ വെൽഫെയർ സർചാർജ്, പിന്നെ (സാധന മൂല്യം + ഡ്യൂട്ടി + സർചാർജ്) എന്ന തുകയിൽ ഐജിഎസ്ടി (ഇറക്കുമതിക്കുള്ള ജിഎസ്ടി). ഡ്യൂട്ടി നിരക്ക് എച്ച്എസ് കോഡും നിലവിലെ നോട്ടിഫിക്കേഷനും അനുസരിച്ച് മാറും. ജിഎസ്ടി രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ ഐജിഎസ്ടി ക്രെഡിറ്റ് എടുക്കാം. നിങ്ങൾ എല്ലാ പടിയും കണക്കിൽ ചേർത്തോ?',
 cap_en="Import costs stack up: Basic Customs Duty, a Social Welfare Surcharge of 10% of that duty, then IGST (GST on imports) on value + duty + surcharge. The duty rate depends on the HS code and current notifications. If you are GST-registered, you can claim the IGST as credit. Did you count every step?",
 cap_mg='Irakkumathi chelavu padipadiyaayaanu: adisthaana customs duty, athinte 10% Social Welfare Surcharge, pinne (saadhana moolyam + duty + surcharge) enna thukayil IGST (import-inulla GST). Duty nirakku HS code-um nilavile notification-um anusarichu maarum. GST registration undenkil IGST credit edukkaam. Ningal ella padiyum kanakkil chertho?')

duo('ied215', 'first_import', 'B', 'gym', 'സാമ്പിൾ കൊറിയറിൽ\nഈസിയായി വന്നു.\n500 കിലോയും?', [
 ('A', 'wide', 'റിഷാദേ, മുള ടൂത്ത്ബ്രഷ് സാമ്പിൾ കൊറിയറിൽ ഈസിയായി വന്നു. 500 കിലോയും അങ്ങനെ തന്നെ.'),
 ('V', 'V', 'ശ്രുതീ, കച്ചവട ബൾക്കിന് ഐഇസി, എച്ച്എസ് കോഡ്, ഡ്യൂട്ടി, ബിൽ ഓഫ് എൻട്രി: എല്ലാം വേണം.'),
 ('A', 'A', 'ഇറക്കുമതി-കയറ്റുമതി കോഡ്, ഐഇസി, ഉണ്ട്. ബാക്കി ഇപ്പോഴേ കസ്റ്റംസ് ബ്രോക്കറുമായി നോക്കാം.'),
 ('V', 'wide', 'സാമ്പിൾ ഒരു പൊതി, ബൾക്ക് ഒരു ഫയൽ.')],
 'സാമ്പിൾ ഒരു പൊതി,\nബൾക്ക് ഒരു ഫയൽ', topics.CTA_IEC, theme='faq', names=('ശ്രുതി', 'റിഷാദ്'),
 cap_ml='സാമ്പിൾ എളുപ്പം വന്നു എന്നതുകൊണ്ട് ബൾക്ക് ഓർഡറും അങ്ങനെ ആകില്ല. കച്ചവടത്തിനുള്ള ഇറക്കുമതിക്ക് ഐഇസി (ഇറക്കുമതി-കയറ്റുമതി കോഡ്), ശരിയായ എച്ച്എസ് കോഡ്, ഡ്യൂട്ടി, ബിൽ ഓഫ് എൻട്രി എന്നിവ വേണം; സാധാരണ ലൈസൻസുള്ള കസ്റ്റംസ് ബ്രോക്കർ വഴി. ബൾക്കിന് മുമ്പ് നിങ്ങൾ ഇത് നോക്കിയോ?',
 cap_en="A sample arriving easily doesn't mean the bulk order will. A commercial import needs an IEC (Import Export Code), the correct HS code, duty and a Bill of Entry, usually through a licensed customs broker. Did you check this before your bulk order?",
 cap_mg='Sample eluppam vannu ennathukondu bulk order-um angane aakilla. Kachavadathinulla irakkumathikku IEC (Import Export Code), shariyaaya HS code, duty, bill of entry enniva venam; saadhaarana license ulla customs broker vazhi. Bulk-inu mumbu ningal ithu nokkiyo?')
