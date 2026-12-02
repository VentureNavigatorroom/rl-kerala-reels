# jobsafe batch 03 (3 Dec): 4 3D reels (3 employer / HR side, 1 job-seeker side). Facts only from topics.FACTS_JOBSAFE.
# No company names, no blame, no money asked of anyone. Invented names, sectors and towns.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

# employer: a training bond tied to real training cost
duo('jsd007', 'employer_fix', 'A', 'classroom', '3 മാസം ട്രെയിനിംഗ്.\nപോയാൽ\n"വലിയ ബോണ്ട് തുക"?', [
 ('A', 'wide', 'ആദർശേ, എന്റെ ഡെന്റൽ ലാബിൽ പുതിയവർക്ക് മൂന്ന് മാസം ട്രെയിനിംഗ്. എന്നിട്ട് പോകും. ഒരു വലിയ ബോണ്ട് തുക എഴുതിയാലോ?'),
 ('V', 'V', 'നിമ്മീ, വെറും പിഴ പോലെ എഴുതിയ ബോണ്ടിന് സാധാരണ ബലമില്ല. യഥാർത്ഥ ട്രെയിനിംഗ് ചെലവിനോട് ചേർന്ന ന്യായമായ തുകയാണ് നിൽക്കുക.'),
 ('A', 'A', 'അപ്പോ ആദ്യം ചെലവ് കണക്കാക്കണം, അല്ലേ?'),
 ('V', 'V', 'അതെ. ട്രെയിനറുടെ സമയം, മെറ്റീരിയൽ, എല്ലാം എഴുതി വെക്ക്. ലെറ്ററിൽ കാരണം തുറന്ന് പറയ്.'),
 ('A', 'wide', 'പേടിപ്പിക്കാനല്ല, കണക്ക് കാണിക്കാൻ.'),
 ('V', 'wide', 'ന്യായമായ ബോണ്ട്, നല്ല ടീം.')],
 'ന്യായമായ ബോണ്ട്,\nനല്ല ടീം', topics.CTA_OFFERCHECK, theme='faq',
 cap_ml='ട്രെയിനിംഗ് ബോണ്ട് സാധാരണ നിൽക്കുന്നത് യഥാർത്ഥ ട്രെയിനിംഗ് ചെലവിനോട് ചേർന്ന ന്യായമായ തുകയ്ക്ക് മാത്രമാണ്, പിഴയായിട്ടല്ല. ചെലവ് എഴുതി കണക്കാക്കി, ലെറ്ററിൽ കാരണം വ്യക്തമാക്കുക. നിങ്ങളുടെ ബോണ്ട് എങ്ങനെയാണ്?',
 cap_en='A training bond usually holds only for a reasonable amount tied to the real training cost, not as a penalty. Work out the cost in writing and explain the reason in the letter. How is your bond written?',
 cap_mg='Training bond saadhaarana nilkkunnathu yathaartha training chelavinodu chernna nyaayamaaya thukaykku maathramaanu, pizhayaayittalla. Chelavu ezhuthi kanakkaakki, letter-il kaaranam vyakthamaakkuka. Ningalude bond enganeyaanu?')

# employer: post-exit non-compete
duo('jsd008', 'bond_clause', 'B', 'office', '"ജോലി വിട്ടാൽ\n2 വർഷം എതിരാളിയിൽ\nചേരരുത്"', [
 ('V', 'V', 'നേഹേ, എന്റെ ട്രാവൽ ഏജൻസിയിലെ ഓഫർ ലെറ്ററിൽ ഒരു വരി ചേർക്കണം. പോയാൽ രണ്ട് വർഷം വേറെ ഏജൻസിയിൽ ചേരരുത്.'),
 ('A', 'A', 'രാഹുലേ, ജോലി വിട്ട ശേഷമുള്ള ഇത്തരം വിലക്കുകൾ ഇന്ത്യയിൽ സാധാരണ സാധുവല്ല. എഴുതിയാലും ബലമുണ്ടാകില്ല.'),
 ('V', 'V', 'അപ്പോ ക്ലയന്റിനെ കൊണ്ടുപോയാലോ?'),
 ('A', 'A', 'ജോലി ചെയ്യുന്ന കാലത്തെ നിയമങ്ങൾ വ്യക്തമായി എഴുത്. പിന്നെ നല്ല ജോലിസ്ഥലം ഉണ്ടാക്ക്. അതാണ് വലിയ സംരക്ഷണം.'),
 ('V', 'wide', 'വേലി കെട്ടുന്നതിനേക്കാൾ നല്ലത് വീട് നന്നാക്കുന്നത്.'),
 ('A', 'wide', 'കറക്റ്റ്, രാഹുലേ.')],
 'വേലിയല്ല,\nവീടാണ് പിടിച്ചു നിർത്തുക', topics.CTA_OFFERCHECK, theme='faq',
 cap_ml='ജോലി വിട്ട ശേഷം എതിരാളിയിൽ ചേരരുത് എന്ന നോൺ-കോംപീറ്റ് ക്ലോസ് ഇന്ത്യയിൽ സാധാരണ സാധുവല്ല. ജോലി സമയത്തെ നിയമങ്ങൾ വ്യക്തമായി എഴുതുകയും നല്ല ജോലിസ്ഥലം ഒരുക്കുകയുമാണ് നല്ല വഴി. നിങ്ങളുടെ ലെറ്ററിൽ ഇത് ഉണ്ടോ?',
 cap_en='A clause stopping staff from joining a competitor after they leave (a post-employment non-compete) is generally void in India. Clear rules for the time they work with you, and a good workplace, protect you better. Is there one in your letter?',
 cap_mg='Joli vitta shesham ethiraaliyil chererutu enna non-compete clause Indiayil saadhaarana saadhuvalla. Joli samayathe niyamangal vyakthamaayi ezhuthukayum nalla jolisthalam orukkukayumaanu nalla vazhi. Ningalude letter-il ithu undo?')

# employer: make your company details easy to verify
duo('jsd009', 'employer_fix', 'A', 'library', '5 പേർക്ക് ഓഫർ.\n3 പേർ\nവന്നില്ല', [
 ('V', 'V', 'ഗ്രീഷ്മേ, എന്റെ പുതിയ സോളാർ ഫിറ്റിംഗ് സ്ഥാപനത്തിൽ അഞ്ച് പേർക്ക് ഓഫർ കൊടുത്തു. മൂന്ന് പേർ ജോയിൻ ചെയ്തില്ല.'),
 ('A', 'A', 'അനൂപേ, ലെറ്ററിൽ സ്ഥാപനത്തിന്റെ മുഴുവൻ പേരും വിലാസവും ഉണ്ടായിരുന്നോ? നോക്കി ഉറപ്പാക്കാൻ പറ്റാത്ത ജോലി ഇന്ന് ആളുകൾക്ക് പേടിയാണ്.'),
 ('V', 'V', 'വാട്സാപ്പിൽ ഒരു മെസേജ് മാത്രം അയച്ചു.'),
 ('A', 'A', 'ശരിയായ ലെറ്റർ കൊട്: രജിസ്റ്റർ ചെയ്ത പേര്, വിലാസം, ബന്ധപ്പെടാനുള്ള ആൾ. ജോയിൻ ചെയ്യും മുമ്പ് ഓഫീസ് കാണാൻ വിളിക്ക്.'),
 ('V', 'wide', 'നമ്മൾ സത്യമാണെന്ന് അവർക്ക് കാണാൻ പറ്റണം.'),
 ('A', 'wide', 'തെളിയുന്ന സ്ഥാപനത്തിലേ ആള് വരൂ.')],
 'തെളിയുന്ന സ്ഥാപനത്തിലേ\nആള് വരൂ', topics.CTA_OFFERCHECK, theme='new',
 cap_ml='നോക്കി ഉറപ്പാക്കാൻ പറ്റാത്ത സ്ഥാപന വിവരം ജോലി അന്വേഷകർക്ക് ഒരു റെഡ് ഫ്ലാഗ് ആണ്. ഓഫർ ലെറ്ററിൽ രജിസ്റ്റർ ചെയ്ത പേര്, വിലാസം, ബന്ധപ്പെടാനുള്ള ആൾ എന്നിവ കൊടുക്കുക; ഓഫീസ് കാണാൻ വിളിക്കുക. നിങ്ങളുടെ ഓഫർ എങ്ങനെയാണ് അയക്കുന്നത്?',
 cap_en='Company details a candidate cannot verify are a red flag for job seekers. Put your registered name, address and a contact person in the offer letter, and invite them to see the office. How do you send offers?',
 cap_mg='Nokki urappaakkaan pattaattha sthaapana vivaram joli anweshakarkku oru red flag aanu. Offer letter-il register cheytha peru, vilaasam, bandhappedaanulla aal enniva kodukkuka; office kaanaan vilikkuka. Ningalude offer enganeyaanu ayakkunnath?')

# job seeker: big CTC, ask for the split
duo('jsd010', 'fresher_offer', 'B', 'rooftop', 'ഓഫറിൽ ഒരു\nവലിയ സംഖ്യ.\nബേസിക് എത്ര?', [
 ('A', 'wide', 'ശ്യാമേ, ഓഫറിൽ വർഷം ഒരു വലിയ സംഖ്യ ഉണ്ട്. പക്ഷേ മാസം കയ്യിൽ എത്ര കിട്ടും എന്ന് അറിയില്ല.'),
 ('V', 'V', 'ആര്യേ, ആ സംഖ്യ സിടിസി ആണ്, കമ്പനി ഒരു വർഷം നിനക്ക് ചെലവാക്കുന്ന ആകെ തുക. ബേസിക്, അലവൻസ്, പിഎഫ് എന്ന് പിരിവ് ചോദിക്ക്.'),
 ('A', 'A', 'അലവൻസ് കൂടുതലാണെങ്കിൽ?'),
 ('V', 'V', 'ലേബർ കോഡ് പ്രകാരം അലവൻസ് ശമ്പളത്തിന്റെ പകുതിക്ക് മുകളിൽ പോയാൽ ആ ഭാഗം വേജസിലേക്ക് തിരിച്ചു കൂട്ടും. പിരിവ് എഴുതി വാങ്ങ്.'),
 ('A', 'wide', 'വലിയ സംഖ്യ കണ്ട് ചാടില്ല.'),
 ('V', 'wide', 'സംഖ്യയല്ല, പിരിവ് നോക്ക്.')],
 'സംഖ്യയല്ല,\nപിരിവ് നോക്ക്', topics.CTA_OFFERCHECK, theme='faq',
 cap_ml='ഓഫറിലെ സിടിസി (കമ്പനി ഒരു വർഷം നിങ്ങൾക്കായി ചെലവാക്കുന്ന ആകെ തുക) കയ്യിൽ കിട്ടുന്ന ശമ്പളമല്ല. ബേസിക്, അലവൻസ്, പിഎഫ് പിരിവ് എഴുതി ചോദിക്കുക; ലേബർ കോഡ് പ്രകാരം പകുതിക്ക് മുകളിലുള്ള അലവൻസ് വേജസിലേക്ക് തിരിച്ചു കൂട്ടും. നിങ്ങൾ പിരിവ് ചോദിച്ചോ?',
 cap_en="The CTC in an offer (the total the company spends on you in a year) is not your take-home pay. Ask in writing for the split into basic, allowances and PF; under the Labour Codes, allowances above half of pay are added back to wages. Did you ask for the split?",
 cap_mg='Offer-ile CTC (company oru varsham ningalkkaayi chelavaakkunna aake thuka) kayyil kittunna shambalamalla. Basic, allowance, PF pirivu ezhuthi chodikkuka; labour code prakaaram pakuthikku mukalilulla allowance wages-ilekku thirichu koottum. Ningal pirivu chodicho?')
