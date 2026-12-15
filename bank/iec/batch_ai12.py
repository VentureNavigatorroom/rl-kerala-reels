# iec: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied274', 'first_import', 'A', 'beach', 'പഴയ IEC കോഡ്\nപെട്ടെന്ന് ബ്ലോക്ക് ആയോ?', [('A', 'wide', 'നിഖിലേ, മൂന്ന് വർഷം മുൻപ് എടുത്ത ഐഇസി ഇപ്പോൾ പ്രവർത്തിക്കുന്നില്ല.'), ('V', 'V', 'ദിവ്യേ, എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെ അപ്ഡേറ്റ് ചെയ്യണം.'), ('A', 'A', 'അപ്ഡേറ്റ് ചെയ്തില്ലെങ്കിൽ സിസ്റ്റം താനേ ഡിആക്ടിവേറ്റ് ആക്കും.'), ('V', 'wide', 'ഓൺലൈനായി അപ്ഡേറ്റ് ചെയ്താൽ കോഡ് വീണ്ടും സജീവമാകും.')],
 'വർഷത്തിൽ ഒരിക്കൽ\nഐഇസി അപ്ഡേറ്റ് ചെയ്യൂ', topics.CTAS['iec'][0], theme='new',
 cap_ml='ഐഇസി കോഡിന് കാലാവധി ഇല്ലെങ്കിലും എല്ലാ വർഷവും ഏപ്രിൽ-ജൂൺ മാസങ്ങളിൽ DGFT പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്യണം. ഇല്ലെങ്കിൽ കോഡ് ഡിആക്ടിവേറ്റ് ആകും. നിങ്ങളുടെ കോഡ് അപ്ഡേറ്റ് ചെയ്തോ?',
 cap_en='IEC never expires, but it must be updated online every year between April and June to stay active. Otherwise, it will be deactivated. Have you updated yours this year?',
 cap_mg='IEC codinu kalavadhi illenkilum ella varshavum April-June masangalil DGFT portalil update cheyyanam. Illenkil code deactivate aakum. Ningalude code update cheytho?')

duo('ied275', 'spice_trade', 'B', 'library', 'മസാല വിൽക്കുന്ന കൂട്ടുകാരന്\nഈ വിവരം അറിയാമോ?', [('A', 'wide', 'അനൂപേ, യൂറോപ്പിലേക്ക് സുഗന്ധവ്യഞ്ജനങ്ങൾ അയക്കാൻ സുഹൃത്ത് പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, കമ്പനിയുടെ പാൻ കാർഡിൽ ഒരു ഐഇസി മാത്രമേ എടുക്കാനാകൂ.'), ('A', 'A', 'ഒരൊറ്റ ഐഇസി ഉപയോഗിച്ച് എത്ര ഉൽപ്പന്നവും കയറ്റുമതി ചെയ്യാം.'), ('V', 'wide', 'വേറെ വേറെ കോഡുകൾ എടുക്കേണ്ട യാതൊരു ആവശ്യവുമില്ല.')],
 'ഒരു പാനിന് ഒരൊറ്റ\nഐഇസി മാത്രം മതി', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ഒരു സ്ഥാപനത്തിന്റെ പാൻ കാർഡിൽ ഒരൊറ്റ ഐഇസി മാത്രമേ ലഭിക്കൂ. അത് വച്ച് എല്ലാത്തരം സാധനങ്ങളും കയറ്റുമതി ചെയ്യാം. കയറ്റുമതി ചെയ്യാൻ ആഗ്രഹിക്കുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='Only one Import Export Code is issued per PAN card, and it can be used for all types of goods export. Send this to a friend who is starting an export business.',
 cap_mg='Oru sthapanathinte PAN cardil orotta IEC mathrame labhikku. Athu vechu ellatharam sadhanangalum export cheyyam. Export cheyyan aagrahikkunna koottukaranu ithu ayachukodukku.')

duo('iet277', 'first_import', 'A', 'office', 'ഇറക്കുമതി ചെയ്യുമ്പോൾ ഓർക്കാൻ\n3 കാര്യങ്ങൾ:', [('A', 'wide', 'രാഹുലേ, ചൈനയിൽ നിന്ന് തുണി ഇറക്കുമതി ചെയ്യുമ്പോൾ ഐഇസി മാത്രം മതിയോ?'), ('V', 'V', 'നേഹ, പോരാ, ഉൽപ്പന്നത്തിന്റെ ശരിയായ HS കോഡ് ആദ്യം കണ്ടെത്തണം.'), ('A', 'A', 'കസ്റ്റംസ് ഡ്യൂട്ടിയും ടാക്സും ചേർത്തുള്ള ആകെ ചെലവ് കണക്കാക്കണം.'), ('V', 'wide', 'ഐജിഎസ്ടി ക്രെയിം ചെയ്യാൻ ജിഎസ്ടി രജിസ്ട്രേഷനും വേണം.')],
 'കൃത്യമായ കണക്കുകൂട്ടലോടെ\nഇറക്കുമതി തുടങ്ങാം', topics.CTAS['iec'][0], theme='tip',
 cap_ml='ഇറക്കുമതി ചെയ്യുമ്പോൾ ഐഇസി മാത്രം പോരാ. ഉൽപ്പന്നത്തിന്റെ HS കോഡ്, കസ്റ്റംസ് ഡ്യൂട്ടി, ജിഎസ്ടി ക്രെഡിറ്റ് എന്നിവ മുൻകൂട്ടി മനസ്സിലാക്കണം. ഇറക്കുമതി സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='IEC is just the first step in importing. Always check the correct HS code, calculate customs duties, and get GST registered to claim IGST credit. Planning to import?',
 cap_mg='Irakkumathi cheyyumbol IEC mathram pora. Productinte HS code, customs duty, GST credit enniva munkrootti manassilakanam. Irakkumathi doubts undo?')

