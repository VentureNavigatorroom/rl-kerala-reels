# staff tips 02 (29 Nov), theme="tip", as duo3d scenes. Facts only from topics.FACTS_STAFF. General information; no salary figures, stamp duty amounts or prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_STAFF, CTA_OFFERLETTER = topics.CTA_STAFF, topics.CTA_OFFERLETTER

duo('sat002', 'staff_left', 'A', 'courier', 'സ്റ്റാഫ് പോകുന്ന\nദിവസം: 4\nചെക്ക്', [('A', 'wide', 'അരവിന്ദേ, നാളെ നമ്മുടെ അക്കൗണ്ടന്റിന്റെ അവസാന ദിവസം. എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ജയേ, നാല് ചെക്ക്. ലാപ്ടോപ്പും ഫോണും തിരിച്ച്. ഫയലുകളും ഡാറ്റയും സ്ഥാപനത്തിന്റെ ഫോൾഡറിൽ.'), ('A', 'A', 'ബാക്കി രണ്ട്?'), ('V', 'V', 'എല്ലാ പാസ്‌വേഡും ആക്സസും മാറ്റുക. രഹസ്യ ക്ലോസ് ഓർമിപ്പിച്ച് ഒരു എക്സിറ്റ് കത്തിൽ ഒപ്പ്.'), ('A', 'wide', 'ഈ ലിസ്റ്റ് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലും ചേർക്കാം.')],
 'പോകുന്ന ദിവസം\nലിസ്റ്റ് കയ്യിൽ', CTA_STAFF, theme='tip',
 cap_ml='സ്റ്റാഫ് പോകുന്ന ദിവസം 4 ചെക്ക്: ലാപ്ടോപ്പും ഫോണും തിരിച്ച്, ഫയലുകളും ഡാറ്റയും സ്ഥാപനത്തിന്റെ ഫോൾഡറിൽ, പാസ്‌വേഡും ആക്സസും മാറ്റുക, രഹസ്യ ക്ലോസ് ഓർമിപ്പിക്കുന്ന എക്സിറ്റ് കത്ത്. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Four checks on a staff member's last day: laptop and phone back, files and data in the company's folder, every password and access changed, and an exit letter that recalls the confidentiality clause. Save this.",
 cap_mg='Staff pokunna divasam 4 check: laptop-um phone-um thiricchu, files-um data-yum sthaapanathinte folder-il, password-um access-um maattuka, rahasya clause ormippikkunna exit kathu. Ithu save cheyyu.')

duo('sat003', 'tech_team', 'B', 'hostel', 'നോൺ-കോംപീറ്റിന്\nപകരം 3\nസംരക്ഷണം', [('V', 'wide', 'അലീനേ, പോയ ശേഷമുള്ള നോൺ-കോംപീറ്റ് പൊതുവെ സാധുവല്ലെങ്കിൽ ടെക് ടീമിനെ എങ്ങനെ കരാറിൽ കെട്ടും?'), ('A', 'A', 'സഞ്ജൂ, മൂന്ന് വഴി. ഒന്ന്, രഹസ്യ ക്ലോസ്: കോഡും ക്ലയന്റ് വിവരവും പുറത്ത് പോകരുത്.'), ('V', 'V', 'രണ്ട്?'), ('A', 'A', 'ജോലിയിൽ ഉണ്ടാക്കുന്ന എല്ലാ IP-യും സ്ഥാപനത്തിന്. മൂന്ന്, ജോലി കാലത്ത് ക്ലയന്റിനെയും സ്റ്റാഫിനെയും വലിക്കരുത്.'), ('V', 'wide', 'ഇവ ആദ്യ ദിവസം തന്നെ ഒപ്പിടീക്കണം.')],
 'നിയന്ത്രണമല്ല,\nസംരക്ഷണം', CTA_OFFERLETTER, theme='tip',
 cap_ml='പോയ ശേഷമുള്ള നോൺ-കോംപീറ്റ് പൊതുവെ സാധുവല്ല. പകരം 3 സംരക്ഷണം: രഹസ്യ ക്ലോസ്, ജോലിയിലെ എല്ലാ IP-യും സ്ഥാപനത്തിന്, ജോലി കാലത്ത് നോൺ-സോളിസിറ്റേഷൻ. പൊതു വിവരം മാത്രം. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="If post-employment non-competes are generally void, how do you protect the business? Three ways: confidentiality, assignment of all IP made on the job, and non-solicitation of clients and staff during employment. General information, not legal advice. Save this.",
 cap_mg='Poya sheshamulla non-compete poothuve saadhuvalla. Pakaram 3 samrakshanam: rahasya clause, joliyile ella IP-yum sthaapanathinu, joli kaalathu non-solicitation. Pothu vivaram maathram. Ithu save cheyyu.')

duo('sat004', 'consultant_intern', 'A', 'cafe', 'ഫ്രീലാൻസർ\nഎഗ്രിമെന്റ്:\n3 വരി മതി', [('A', 'wide', 'റോഷനേ, പുതിയ വീഡിയോ എഡിറ്റർ ഫ്രീലാൻസ് ആണ്. എന്ത് എഴുതി വാങ്ങണം?'), ('V', 'V', 'ആൽവിനേ, കൺസൾട്ടന്റ് എഗ്രിമെന്റിൽ മൂന്ന് കാര്യം നിർബന്ധം. എന്താണ് പണി, ഏതൊക്കെ ഡെലിവറി.'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'എപ്പോൾ എങ്ങനെ പണം. ഉണ്ടാക്കുന്ന വീഡിയോകളുടെ IP നമുക്ക്. രഹസ്യ വ്യവസ്ഥയും ചേർത്താൽ നല്ലത്.'), ('A', 'wide', 'ഫ്രീലാൻസർക്ക് അപ്പോയിന്റ്മെന്റ് ലെറ്റർ അല്ല, ഈ എഗ്രിമെന്റ്.')],
 'പണി, പണം, IP', CTA_STAFF, theme='tip',
 cap_ml='ഫ്രീലാൻസർക്ക് കൺസൾട്ടന്റ് എഗ്രിമെന്റിൽ 3 കാര്യം: പണിയും ഡെലിവറിയും, എപ്പോൾ എങ്ങനെ പണം, ഉണ്ടാക്കുന്നതിന്റെ IP സ്ഥാപനത്തിന്. രഹസ്യ വ്യവസ്ഥയും ചേർക്കൂ. പൊതു വിവരം മാത്രം. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Hiring a freelance video editor? A consultant agreement needs three things: the scope and deliverables, when and how payment happens, and IP in the work assigned to your business. Add confidentiality too. General information, not legal advice. Save this.",
 cap_mg='Freelancer-kku consultant agreement-il 3 kaaryam: paniyum delivery-yum, eppol engane panam, undaakkunnathinte IP sthaapanathinu. Rahasya vyavasthayum cherkku. Pothu vivaram maathram. Ithu save cheyyu.')

duo('sat005', 'first_hire', 'B', 'homestay', 'ആദ്യ സ്റ്റാഫിനെ\nഎടുക്കും മുമ്പ്\n4 പേപ്പർ', [('V', 'wide', 'ടീനേ, ഹോംസ്റ്റേയിൽ ആദ്യമായി രണ്ട് സ്റ്റാഫ് വരുന്നു. എന്തൊക്കെ പേപ്പർ വേണം?'), ('A', 'A', 'ജോമോനേ, ഒന്ന്, ഓരോരുത്തർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ. രണ്ട്, അത് ശരിയായി സ്റ്റാമ്പ് ചെയ്ത അഗ്രിമെന്റ്.'), ('V', 'V', 'ബാക്കി?'), ('A', 'A', 'മൂന്ന്, ഷോപ്സ് ആൻഡ് എസ്റ്റാബ്ലിഷ്മെന്റ്സ് രജിസ്ട്രേഷൻ. നാല്, പിഎഫ്, ഇഎസ്ഐ ബാധകമാണോ എന്ന പരിശോധന.'), ('V', 'wide', 'സ്റ്റാഫ് വരും മുമ്പ് പേപ്പർ റെഡി.')],
 'സ്റ്റാഫ് വരും മുമ്പ്\nപേപ്പർ റെഡി', CTA_STAFF, theme='tip',
 cap_ml='ആദ്യ സ്റ്റാഫിനെ എടുക്കും മുമ്പ് 4 പേപ്പർ: അപ്പോയിന്റ്മെന്റ് ലെറ്റർ, ശരിയായി സ്റ്റാമ്പ് ചെയ്ത അഗ്രിമെന്റ്, ഷോപ്സ് ആൻഡ് എസ്റ്റാബ്ലിഷ്മെന്റ്സ് രജിസ്ട്രേഷൻ, പിഎഫ്/ഇഎസ്ഐ ബാധകമാണോ എന്ന പരിശോധന. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Hiring your first staff? Four papers first: an appointment letter for each, a properly stamped agreement, Shops and Establishments registration, and a check of whether PF and ESI apply. Save this.",
 cap_mg='Aadya staff-ine edukkum mumpu 4 paper: appointment letter, shariyaayi stamp cheytha agreement, Shops and Establishments registration, PF/ESI baadhakamaano enna parishodhana. Ithu save cheyyu.')
