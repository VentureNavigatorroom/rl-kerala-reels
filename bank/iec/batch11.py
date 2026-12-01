# iec batch 11 (1 Dec): import clearance, from anonymised call C32. Facts only from topics.FACTS_IEC (IMPORT CLEARANCE). No duty rates, no fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('ied201', 'first_import', 'A', 'office', 'IEC ഉണ്ട്.\nഎന്നിട്ടും\nകുടുങ്ങി', [('A', 'wide', 'രാഹുലേ, IEC എടുത്ത് ഫാബ്രിക് ഇറക്കുമതി ചെയ്തു. പോർട്ടിൽ എത്തിയപ്പോൾ ആരും പറയാത്ത കാര്യങ്ങൾ.'), ('V', 'V', 'നേഹ, ഓർഡറിന് മുമ്പ് HS കോഡും ഡ്യൂട്ടിയും നോക്കിയോ?'), ('A', 'A', 'ഇല്ല, IEC മതിയെന്ന് വിചാരിച്ചു.'), ('V', 'V', 'IEC ഒരു തുടക്കം മാത്രം. HS കോഡ്, മൊത്തം ഡ്യൂട്ടി, ഗുണനിലവാര നിയമം, GST, ബിൽ ഓഫ് എൻട്രി, കസ്റ്റംസ് ബ്രോക്കർ: എല്ലാം ഓർഡറിന് മുമ്പ്.'), ('A', 'wide', 'അടുത്ത തവണ ചെക്ക്ലിസ്റ്റ് ആദ്യം.'), ('V', 'wide', 'അതെ.')],
 'IEC തുടക്കം,\nചെക്ക്ലിസ്റ്റ് ബാക്കി', topics.CTA_IEC, theme='crm',
 cap_ml='IEC കിട്ടിയാൽ ഇറക്കുമതി റെഡി എന്നല്ല. ഓർഡറിന് മുമ്പ്: HS കോഡ്, മൊത്തം ഡ്യൂട്ടി (ആന്റി ഡംപിംഗ് ഉൾപ്പെടെ), ഗുണനിലവാര നിയമം, GST രജിസ്ട്രേഷൻ, ബിൽ ഓഫ് എൻട്രി സമയം, കസ്റ്റംസ് ബ്രോക്കർ. നിങ്ങളുടെ ആദ്യ ഇറക്കുമതിക്ക് മുമ്പ് ഇത് നോക്കിയോ?',
 cap_en="Getting an IEC doesn't mean you're ready to import. Before ordering: the HS code, the full duty (including any anti-dumping duty), quality-control rules, GST registration, Bill of Entry timing and a customs broker. Did you check these before your first import?",
 cap_mg='IEC kittiyaal irakkumathi ready ennalla. Order-inu mumbu: HS code, mottham duty (anti dumping ulppede), gunanilavaara niyamam, GST registration, bill of entry samayam, customs broker. Ningalude aadya irakkumathikku mumbu ithu nokkiyo?')

duo('ied202', 'importer', 'B', 'metro', 'ഡ്യൂട്ടി കഴിഞ്ഞ്\nലാഭം\nപോയി', [('A', 'wide', 'കിരണേ, വിദേശത്ത് നിന്ന് വിലകുറഞ്ഞ് കിട്ടി എന്ന് കരുതി. ഡ്യൂട്ടി കഴിഞ്ഞപ്പോൾ ലാഭമില്ല.'), ('V', 'V', 'അഞ്ജലീ, ഓർഡറിന് മുമ്പ് മൊത്തം ചെലവ് കണക്കാക്കിയോ?'), ('A', 'A', 'സപ്ലയറുടെ ബില്ല് മാത്രം നോക്കി.'), ('V', 'V', 'കസ്റ്റംസ് ഡ്യൂട്ടി, സർചെലവ്, IGST, ആന്റി ഡംപിംഗ് ഉണ്ടെങ്കിൽ അത്, ഫ്രൈറ്റ്, പോർട്ട്, ബ്രോക്കർ: ഇതെല്ലാം കൂട്ടിയാണ് യഥാർത്ഥ ചെലവ്.'), ('A', 'wide', 'എന്നിട്ടേ ഓർഡർ.'), ('V', 'wide', 'അതെ.')],
 'സപ്ലയറുടെ ബില്ലല്ല,\nമൊത്തം ചെലവ്', topics.CTA_IEC, theme='faq',
 cap_ml='ഇറക്കുമതിയുടെ യഥാർത്ഥ ചെലവ് സപ്ലയറുടെ ബില്ല് മാത്രമല്ല: കസ്റ്റംസ് ഡ്യൂട്ടി, സർചെലവ്, IGST, ആ സാധനത്തിന് ആന്റി ഡംപിംഗ് ഡ്യൂട്ടി ഉണ്ടെങ്കിൽ അത്, ഫ്രൈറ്റ്, പോർട്ട്, ബ്രോക്കർ ചെലവുകൾ. ഓർഡറിന് മുമ്പ് കണക്കാക്കൂ. നിങ്ങൾ ഇത് കണക്കാക്കിയിട്ടുണ്ടോ?',
 cap_en="An import's real cost isn't just the supplier's bill: customs duty, surcharge, IGST, any anti-dumping duty on that product, freight, port and broker charges. Work it out before you order. Have you?",
 cap_mg='Irakkumathiyude yathaartha chelavu supplier-inte bill maathramalla: customs duty, surcharge, IGST, anti dumping duty undenkil athu, freight, port, broker charges. Order-inu mumbu kanakkaakku. Ningal ithu kanakkaakkiyittundo?')

duo('ied203', 'first_import', 'A', 'office', 'റീട്ടെയിൽ\nപായ്ക്കറ്റിൽ\nലേബൽ ഇല്ല', [('A', 'wide', 'രാഹുലേ, വിദേശത്ത് നിന്ന് പായ്ക്ക് ചെയ്ത് വന്ന സാധനം അതേപടി കടയിൽ വെക്കാൻ പോകുന്നു.'), ('V', 'V', 'നേഹ, പായ്ക്കറ്റിൽ നിന്റെ പേരും അഡ്രസ്സും MRP-യും ഉണ്ടോ?'), ('A', 'A', 'ഇല്ല, വിദേശ ലേബൽ മാത്രം.'), ('V', 'V', 'റീട്ടെയിൽ വിൽക്കാനുള്ള പായ്ക്കറ്റുകൾക്ക് ലീഗൽ മെട്രോളജി ലേബൽ വേണം: ഇറക്കുമതി ചെയ്തയാളുടെ പേര്, അഡ്രസ്, MRP, മറ്റ് വിവരങ്ങൾ.'), ('A', 'wide', 'കടയിൽ എത്തും മുമ്പ് ലേബൽ.'), ('V', 'wide', 'അതെ.')],
 'കടയിൽ എത്തും\nമുമ്പ് ലേബൽ', topics.CTA_IEC, theme='faq',
 cap_ml='ഇറക്കുമതി ചെയ്ത സാധനം റീട്ടെയിൽ പായ്ക്കറ്റിൽ വിൽക്കുന്നെങ്കിൽ ലീഗൽ മെട്രോളജി ലേബൽ വേണം: ഇറക്കുമതി ചെയ്തയാളുടെ പേരും അഡ്രസും, MRP, മറ്റ് നിർബന്ധ വിവരങ്ങൾ. വിദേശ ലേബൽ മാത്രം പോരാ. നിങ്ങളുടെ പായ്ക്കറ്റിൽ ഇത് ഉണ്ടോ?',
 cap_en="If you sell imported goods in retail packs, they need Legal Metrology labels: the importer's name and address, the MRP and the other required details. A foreign label alone isn't enough. Do your packs have this?",
 cap_mg='Irakkumathi cheytha saadhanam retail packet-il vilkkunnenkil Legal Metrology label venam: irakkumathi cheythayaalude perum addressum, MRP, mattu nirbandha vivarangal. Videsha label maathram poraa. Ningalude packet-il ithu undo?')
