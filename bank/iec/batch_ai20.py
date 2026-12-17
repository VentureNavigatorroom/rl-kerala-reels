# iec: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ied303', 'first_exporter', 'A', 'office', 'IEC കിട്ടി. അത് മതിയല്ലേ? ഇല്ല.\nപേപ്പർ ആവേണ്ടത് കൂടുതലാണ്.\nആദ്യം ആറു കാര്യം പരിശോധിക്കൂ.', [('A', 'wide', 'രാഹുലേ, ചൈനയിൽ നിന്ന് തുണിക്ക് ഓർഡർ ചെയ്തു. IEC കോഡ് ഉണ്ടായിരുന്നു.'), ('V', 'V', 'നേഹ, എങ്കിൽ തുറമുഖത്ത് എന്താണ് പ്രശ്നം? എന്താണ് മാറ്റേണ്ടത്?'), ('A', 'A', 'HS കോഡ് ശരിയാണോ? എന്തൊക്കെ ഡ്യൂട്ടി ചേരുന്നു? ബി.ഐ.എസ്. നിയമം ബാധകമാണോ?'), ('V', 'wide', 'IEC ആരംഭം മാത്രം. റിസർച്ച് മുൻകൂട്ടി ചെയ്യാൻ.')],
 'IEC മതിയല്ല.\nറിസർച്ച് ആണ് കൂടുതൽ പ്രധാനം.', topics.CTAS['iec'][0], theme='new',
 cap_ml='ചൈനയിൽ നിന്ന് തുണി ഇറക്കുമതി ചെയ്യുമ്പോൾ IEC മാത്രം പോരാ. HS കോഡും ഡ്യൂട്ടിയും ബി.ഐ.എസ്. നിയമങ്ങളും മുൻകൂട്ടി പരിശോധിക്കണം. നിങ്ങളുടെ ആദ്യ ഇറക്കുമതിക്ക് ഇത് തയ്യാറാക്കിയിട്ടുണ്ടോ?',
 cap_en="Getting an IEC from China isn't enough. You must check HS codes, duties, and BIS rules beforehand. Are you ready with this for your first import?",
 cap_mg='China-ndil thuni irakkumathi cheyyumbol IEC matham pura. HS kodum dutyum BIS niyamangalum munnkutti parishodikkkan. Ningalude aadya irakkumathikku ithu thayarakkittanceyundo?')

duo('ied305', 'handicraft_export', 'B', 'rooftop', 'കൈത്തറി പാർസൽ യൂറോപ്പിലേക്ക്.\nബാങ്കിൽ നിർത്തി.\nഎന്താണ് കോഡ്?', [('A', 'wide', 'ശ്യാമേ, കൈത്തറി ഉൽപ്പന്നങ്ങൾ യൂറോപ്പിലേക്ക് അയച്ചു. ബാങ്ക് പണം തിരികെ കിട്ടുന്നില്ല.'), ('V', 'V', 'ആര്യേ, എന്തുകൊണ്ട്? IEC ഉണ്ടായിരുന്നില്ലേ?'), ('A', 'A', 'ബാങ്ക് IEC കോഡ് ചോദിക്കും. 10 അക്ക രേഖ. നിങ്ങളുടെ PAN-ലേയ്ക്കാണ്.'), ('V', 'wide', 'കയറ്റുമതി പേയ്മെന്റിന് IEC കോഡ് അത്യാവശ്യം.')],
 'ബാങ്ക് IEC ചോദിക്കും.\nഅത് തയ്യാറാക്കി വെക്കൂ.', topics.CTAS['iec'][0], theme='crm',
 cap_ml='യൂറോപ്പിലേക്ക് കൈത്തറി ഉൽപ്പന്നങ്ങൾ അയച്ചാൽ ബാങ്ക് IEC കോഡ് ചോദിക്കും. 10 അക്ക രേഖ PAN-ലേക്കാണ്. നിങ്ങളുടെ കയറ്റുമതി പേയ്മെന്റിന് IEC കോഡ് തയ്യാറാക്കിയിട്ടുണ്ടോ?',
 cap_en="If you ship handicrafts to Europe, the bank will ask for your IEC code. It's a 10-digit document linked to your PAN. Do you have your IEC code ready for export payments?",
 cap_mg='Eurooppilakke kaitthari ulppanikal ayachal bank IEC kod chodikkum. 10 akk rekha PAN-lekkkan. Ningalude karyathikku IEC kod thayarakeettoondo?')

duo('ied306', 'first_import', 'A', 'classroom', 'IEC ഡിആക്ടിവേറ്റ് ചെയ്തിട്ട്.\nഉൽപ്പന്നങ്ങൾ തുറമുഖത്ത്.\nഎന്താണ് ചെയ്യാൻ?', [('A', 'wide', 'ആദർശേ, IEC കിട്ടി വർഷങ്ങൾക്ക് മുൻപ്. ഇപ്പോൾ ഉൽപ്പന്നങ്ങൾ തുറമുഖത്ത്.'), ('V', 'V', 'നിമ്മീ, എന്താണ് ചെയ്യാൻ? IEC ഇല്ലാതെ എങ്ങനെ ക്ലിയറൻസ്?'), ('A', 'A', 'ഏപ്രിൽ-ജൂൺ മാസങ്ങളിൽ ഓൺലൈൻ അപ്ഡേറ്റ് ചെയ്യാം. അല്ലെങ്കിൽ ഡിആക്ടിവേറ്റ് ആകും.'), ('V', 'wide', 'വർഷം തോറും IEC അപ്ഡേറ്റ് ചെയ്യാൻ മറക്കരുത്.')],
 'ഏപ്രിൽ-ജൂൺ അപ്ഡേറ്റ്.\nഅല്ലെങ്കിൽ ഡിആക്ടിവേറ്റ്.', topics.CTAS['iec'][1], theme='new',
 cap_ml='IEC വർഷം തോറും ഏപ്രിൽ-ജൂൺ മാസങ്ങളിൽ ഓൺലൈൻ അപ്ഡേറ്റ് ചെയ്യണം. അല്ലെങ്കിൽ ഡിആക്ടിവേറ്റ് ആകും. നിങ്ങളുടെ IEC കോഡ് അപ്ഡേറ്റ് ചെയ്തിട്ടുണ്ടോ?',
 cap_en='You must update your IEC online every year between April and June, or it gets deactivated. Have you updated your IEC code yet?',
 cap_mg='IEC varsham thoram April-June maasangil online update cheyyanam. Allengkile deactivate aakum. Ningalude IEC kod update cheyitteeyundo?')

duo('ied307', 'spice_trade', 'B', 'home', 'കുരുമുളകിന് ഒരു IEC.\nകാപ്പിക്ക് വേറൊന്ന്? ഇല്ല.\nഒരു PAN-ലേക്ക് ഒന്ന് മാത്രം.', [('A', 'wide', 'അരുണേ, കുരുമുളകും കാപ്പിയും വിദേശത്തേക്ക് കയറ്റുമതി ചെയ്യാൻ. രണ്ട് IEC വേണോ?'), ('V', 'V', 'സ്നേഹേ, എല്ലാ ഉൽപ്പന്നത്തിനും വേറൊരു കോഡ് വേണ്ടേ?'), ('A', 'A', 'ഒരു PAN-ലേക്ക് ഒരു IEC മാത്രം. കുരുമുളകയ്ക്കും കാപ്പിക്കും അതേ കോഡ് ധാരാളം.'), ('V', 'wide', 'ഒരു IEC എല്ലാ കയറ്റുമതിയും ഇറക്കുമതിയുമായ്. ഒരു PAN-ലേക്ക്.')],
 'ഒരു PAN, ഒരു IEC.\nഎല്ലാ ഉൽപ്പന്നങ്ങൾക്കും.', topics.CTAS['iec'][0], theme='crm',
 cap_ml='വ്യത്യസ്ത ഉൽപ്പന്നങ്ങൾ വിദേശത്തേക്ക് കയറ്റുമതി ചെയ്യുമ്പോൾ ഒരേ IEC കോഡ് തന്നെ ഉപയോഗിക്കാം. ഒരു PAN-ലേക്ക് ഒരു IEC മാത്രം. നിങ്ങളുടെ ബിസിനസ്സിന് ഒരേ IEC മതിയല്ലേ?',
 cap_en='You can use the same IEC code for exporting different products. One PAN gets only one IEC. Is one IEC enough for your business?',
 cap_mg='Vyathishta ulppanikal videshakke karyathi cheyyumbol ore IEC kod thanne upyogikkam. Oru PAN-lekku oru IEC matham. Ningalude businesskku ore IEC mathyanne?')

duo('ied308', 'spice_trade', 'B', 'beach', 'സ്വന്തം ഫോൺ ഗൾഫിൽ നിന്ന്.\nIEC വേണോ? ഇല്ല.\nസ്വന്തം ഉപയോഗത്തിന് മാത്രം.', [('A', 'wide', 'നിഖിലേ, ഗൾഫിൽ നിന്ന് സ്വന്തം ഉപയോഗത്തിന് ഫോൺ കൊണ്ടുവരുന്നു. IEC വേണോ?'), ('V', 'V', 'ദിവ്യേ, എല്ലാ ഇറക്കുമതിക്കും IEC വേണ്ടേ? വിദേശത്ത് നിന്ന് വരുമ്പോൾ?'), ('A', 'A', 'സ്വന്തം ഉപയോഗത്തിനുള്ള ഇറക്കുമതിക്ക് IEC വേണ്ട. ബിസിനസുകാരനല്ല.'), ('V', 'wide', 'സ്വന്തം ഉപയോഗത്തിന് IEC വേണ്ട. ബിസിനസ്സിന് മാത്രം.')],
 'സ്വന്തം ഉപയോഗത്തിന് IEC വേണ്ട.\nബിസിനസ്സിന് മാത്രം.', topics.CTAS['iec'][0], theme='new',
 cap_ml='സ്വന്തം ഉപയോഗത്തിനുള്ള ഇറക്കുമതിക്ക് IEC വേണ്ട. ബിസിനസ്സിനായാൽ മാത്രം IEC ആവശ്യം. നിങ്ങൾ സ്വന്തം ഉപയോഗത്തിനായി ഇറക്കുമതി ചെയ്യുന്നുണ്ടോ?',
 cap_en="You don't need an IEC for personal use imports. Only business imports require an IEC. Are you importing for personal use?",
 cap_mg='Svatham upayogathe irakkumathikku IEC venda. Business-ayalan matram IEC aavashyam. Ningal svatham upayogathiayi irakkumathi cheyyunundo?')
