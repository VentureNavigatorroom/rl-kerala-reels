# fundfit tips 03 (2 Dec, 00:17 slot), theme="tip". Facts only from topics.FACTS_FUNDFIT. Never promise a loan, sanction, subsidy, rate or investor.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CF, CW = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP

duo('fft006', 'profitable_shop', 'A', 'library', 'ഈട് ഇല്ലാത്ത ലോൺ\nചോദിക്കും മുമ്പ്\n3 കാര്യം', [
 ('V', 'V', 'സിനീ, ഈട് ഇല്ലാതെ ലോൺ ചോദിക്കാൻ പോകുന്നു. എന്ത് കൊണ്ടുപോകണം?'),
 ('A', 'A', 'സുനിലേ, ഒന്ന്: ബാങ്ക് സി.ജി.ടി.എം.എസ്.ഇ അംഗമാണോ എന്ന് ചോദിക്ക്. രണ്ട്: നിന്റേത് മൈക്രോ, ചെറുകിട യൂണിറ്റ് ആണെന്ന രേഖ.'),
 ('V', 'V', 'മൂന്ന്?'),
 ('A', 'A', 'ശരിയായ പ്രോജക്ട് റിപ്പോർട്ട്. പിന്നെ തീരുമാനം ബാങ്കിന്റേത്.'),
 ('V', 'wide', 'ഒരുക്കം നമ്മുടേത്, തീരുമാനം ബാങ്കിന്റേത്.'),
 ('A', 'wide', 'കൃത്യം.')],
 'ഒരുക്കം നമ്മുടേത്,\nതീരുമാനം ബാങ്കിന്റേത്', CF, theme='tip',
 cap_ml='ഈട് ഇല്ലാത്ത ലോൺ ചോദിക്കും മുമ്പ്: ബാങ്ക് സി.ജി.ടി.എം.എസ്.ഇ (ക്രെഡിറ്റ് ഗ്യാരന്റി പദ്ധതി) അംഗമാണോ എന്ന് ചോദിക്കുക, മൈക്രോ, ചെറുകിട യൂണിറ്റ് രേഖ കരുതുക, ശരിയായ പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കുക. അനുമതി ബാങ്കിന്റേതാണ്. ഇതിൽ ഏതാണ് നിങ്ങൾക്ക് ഇല്ലാത്തത്?',
 cap_en="Before asking for a collateral-free loan: ask if the bank is a CGTMSE member lender, carry proof that you are a micro or small unit, and prepare a proper project report. Approval is the bank's call. Which one are you missing?",
 cap_mg='Eedu illaattha loan chodikkum mumbu: bank CGTMSE (credit guarantee paddhathi) angamaano ennu chodikkuka, micro, cherukida unit rekha karuthuka, shariyaaya project report thayyaaraakkuka. Anumathi bank-inte thaanu. Ithil ethaanu ningalkku illaatthath?')

duo('fft007', 'profitable_shop', 'B', 'office', 'ഇക്വിറ്റി കൊടുക്കും\nമുമ്പ് ഒരു\nഗുണനം', [
 ('A', 'wide', 'വിഷ്ണൂ, 20% കൊടുത്താൽ പണം കിട്ടും. ഒപ്പിടട്ടെ?'),
 ('V', 'V', 'ലിജീ, ഒരു ഗുണനം ചെയ്യ്: വർഷ ലാഭം ഗുണം 20%. അത് ഓരോ വർഷവും പോകുന്ന തുക.'),
 ('A', 'A', 'എന്നിട്ട്?'),
 ('V', 'V', 'അതേ തുക ലോണായി എടുത്താൽ ഒരു വർഷത്തെ പലിശ എത്രയെന്ന് ബാങ്കിനോട് ചോദിച്ച് രണ്ടും വെച്ച് നോക്ക്.'),
 ('A', 'wide', 'ഒരു ഗുണനം, വലിയ തീരുമാനം.'),
 ('V', 'wide', 'ഒപ്പ് അതിന് ശേഷം.')],
 'ഒരു ഗുണനം,\nവലിയ തീരുമാനം', CF, theme='tip',
 cap_ml='ഇക്വിറ്റി കൊടുക്കും മുമ്പ്: വർഷ ലാഭം ഗുണം കൊടുക്കുന്ന ശതമാനം = ഓരോ വർഷവും പോകുന്ന തുക. അതേ തുകയുടെ ലോണിന് ബാങ്ക് പറയുന്ന ഒരു വർഷത്തെ പലിശയുമായി താരതമ്യം ചെയ്യുക. നിങ്ങൾ ഈ കണക്ക് ചെയ്തിട്ടുണ്ടോ?',
 cap_en="Before giving equity: yearly profit times the share you give = what leaves every year. Compare it with a year's interest your bank quotes for the same amount. Have you done this sum?",
 cap_mg='Equity kodukkum mumbu: varsha laabham gunam kodukkunna shathamaanam = oro varshavum pokunna thuka. Athe thukayude loan-nu bank parayunna oru varshatthe palishayumaayi thaaratamyam cheyyuka. Ningal ee kanakku cheythittundo?')

duo('fft008', 'returnee_expand', 'A', 'home', 'ഗൾഫിൽ നിന്ന്\nതിരിച്ചു വന്നു.\nഏത് പദ്ധതി?', [
 ('V', 'V', 'ശ്രീജേ, ഗൾഫിൽ നിന്ന് വന്നു. എല്ലാവരും ഓരോ പദ്ധതി പറയുന്നു.'),
 ('A', 'A', 'നാസറേ, പ്രവാസികൾക്കുള്ള നോർക്ക പോലുള്ള പദ്ധതികൾക്ക് അവയുടെ സ്വന്തം നിയമങ്ങളുണ്ട്.'),
 ('V', 'V', 'അപ്പോൾ ആദ്യം?'),
 ('A', 'A', 'ഔദ്യോഗിക വെബ്സൈറ്റിൽ നിന്ന് യോഗ്യത വായിക്ക്. പുതിയ യൂണിറ്റോ വികസനമോ എന്ന് നോക്ക്. പിന്നെ ബാങ്കിനോട്.'),
 ('V', 'wide', 'കേട്ടതല്ല, വായിച്ചത്.'),
 ('A', 'wide', 'അതാണ് സുരക്ഷിതം.')],
 'കേട്ടതല്ല,\nവായിച്ചത്', CF, theme='tip',
 cap_ml='നോർക്ക പോലുള്ള പ്രവാസി പദ്ധതികൾക്ക് സ്വന്തം നിയമങ്ങളുണ്ട്. ഔദ്യോഗിക വെബ്സൈറ്റിൽ യോഗ്യത വായിക്കുക, നിങ്ങളുടേത് പുതിയ യൂണിറ്റോ വികസനമോ എന്ന് നോക്കുക, പിന്നെ ബാങ്കിനോട് സംസാരിക്കുക. നിങ്ങൾ ഏത് പദ്ധതി നോക്കുന്നു?',
 cap_en="Returnee schemes such as NORKA's have their own rules. Read eligibility on the official site, check whether yours is a new unit or an expansion, then talk to the bank. Which scheme are you looking at?",
 cap_mg='NORKA polulla pravaasi paddhathikalkku swantham niyamangalundu. Audyogika website-il yogyatha vaayikkuka, ningaludethu puthiya unit-o vikasanamo ennu nokkuka, pinne bank-inodu samsaarikkuka. Ningal ethu paddhathi nokkunnu?')

duo('fft009', 'stock_credit', 'B', 'metro', 'ഇറക്കുമതി\nതുടങ്ങും മുമ്പ്\n3 ചെക്ക്', [
 ('A', 'wide', 'കണ്ണാ, കളിപ്പാട്ടങ്ങൾ നേരിട്ട് ഇറക്കുമതി ചെയ്യാൻ ആലോചിക്കുന്നു.'),
 ('V', 'V', 'രമ്യേ, മൂന്ന് ചെക്ക്: ഐ.ഇ.സി ഉണ്ടോ, കസ്റ്റംസ് ഡ്യൂട്ടി എത്ര, ഉൽപ്പന്നത്തിന് പ്രത്യേക നിയമങ്ങൾ ഉണ്ടോ.'),
 ('A', 'A', 'നിയമങ്ങൾ എന്നാൽ?'),
 ('V', 'V', 'ചില സാധനങ്ങൾക്ക് ഗുണനിലവാര സർട്ടിഫിക്കേഷൻ പോലുള്ളവ. അറിയാതെ ഇറക്കിയാൽ പോർട്ടിൽ കുടുങ്ങാം.'),
 ('A', 'wide', 'ഓർഡറിന് മുമ്പ് ചെക്ക്.'),
 ('V', 'wide', 'അതെ.')],
 'ഓർഡറിന് മുമ്പ്\nചെക്ക്', CW, theme='tip',
 cap_ml='നേരിട്ട് ഇറക്കുമതിക്ക് മുമ്പ് മൂന്ന് ചെക്ക്: ഐ.ഇ.സി (ഇംപോർട്ട് എക്സ്പോർട്ട് കോഡ്), കസ്റ്റംസ് ഡ്യൂട്ടി, ഉൽപ്പന്നത്തിന്റെ പ്രത്യേക നിയമങ്ങൾ. ഓർഡർ കൊടുക്കും മുമ്പ് ഉറപ്പാക്കുക. നിങ്ങൾ എന്ത് ഇറക്കുമതി ചെയ്യാൻ ആലോചിക്കുന്നു?',
 cap_en='Three checks before importing directly: an IEC (Import Export Code), the customs duty, and any product rules. Confirm them before you place the order. What are you thinking of importing?',
 cap_mg='Nerittu irakkumathikku mumbu moonnu check: IEC (Import Export Code), customs duty, ulpannathinte prathyeka niyamangal. Order kodukkum mumbu urappaakkuka. Ningal enthu irakkumathi cheyyaan aalochikkunnu?')
