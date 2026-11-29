# sweat tips 02 (29 Nov), theme="tip", as duo3d scenes. Facts only from topics.FACTS_SWEAT. No standard %, never "no tax", no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_SWEAT, CTA_DEVSHARE = topics.CTA_SWEAT, topics.CTA_DEVSHARE

duo('swt002', 'left_halfway', 'A', 'park', 'ഗുഡ് ലീവർ,\nബാഡ് ലീവർ:\n30 സെക്കൻഡിൽ', [('A', 'wide', 'അനന്തൂ, ഷെയർ കരാറിലെ ഗുഡ് ലീവർ, ബാഡ് ലീവർ എന്താ?'), ('V', 'V', 'ഗായത്രീ, നല്ല കാരണത്താൽ പോകുന്നവർ ഗുഡ് ലീവർ. വെസ്റ്റ് ആയ ഷെയർ അവർക്ക് സൂക്ഷിക്കാം.'), ('A', 'A', 'ബാഡ് ലീവർ?'), ('V', 'V', 'കരാർ ലംഘിച്ചോ മോശം കാരണത്താലോ പോകുന്നവർ. അവരുടെ ഷെയർ കമ്പനിക്ക് തിരിച്ചെടുക്കാം. നിബന്ധന കരാറിൽ എഴുതണം.'), ('A', 'wide', 'രണ്ടിലും വെസ്റ്റ് ആകാത്ത ഷെയർ കമ്പനിക്ക് തിരിച്ചെടുക്കാം.')],
 'പോകുന്ന വഴി\nമുമ്പേ എഴുതൂ', CTA_DEVSHARE, theme='tip',
 cap_ml='ഗുഡ് ലീവർ: നല്ല കാരണത്താൽ പോകുന്നവർ വെസ്റ്റ് ആയ ഷെയർ സൂക്ഷിക്കും. ബാഡ് ലീവർ: കരാർ ലംഘിച്ച് പോകുന്നവരുടെ ഷെയർ കമ്പനിക്ക് തിരിച്ചെടുക്കാം. വെസ്റ്റ് ആകാത്തത് ബൈബാക്ക്. നിബന്ധനകൾ കരാറിൽ എഴുതൂ. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Good leaver, bad leaver in 30 seconds: someone who leaves for a good reason keeps vested shares; someone who breaks the agreement can have theirs bought back; unvested shares come back either way. The terms must be written in. Save this.",
 cap_mg='Good leaver: nalla kaaranathaal pokunnavar vest aaya share sookshikkum. Bad leaver: karaar langhichu pokunnavarude share company-kku thiricchedukkaam. Vest aakaathathu buyback. Nibandhanakal karaaril ezhuthu. Ithu save cheyyu.')

duo('swt003', 'dev_for_equity', 'B', 'shop', 'മൂന്ന് മാസത്തെ\nപണിക്ക്\nഎന്നേക്കുമുള്ള ഷെയർ', [('V', 'wide', 'ബിനൂ, ഡെവലപ്പർക്ക് പണം ഇല്ല, ഷെയർ കൊടുക്കാം. അതല്ലേ എളുപ്പം?'), ('A', 'A', 'സുരേഷേ, പണി മൂന്ന് മാസം. ഷെയർ എന്നേക്കും. കമ്പനി വളർന്നാൽ ആ ഷെയറാണ് ഏറ്റവും ചെലവേറിയ ശമ്പളം.'), ('V', 'V', 'അപ്പോ എന്ത് ചെയ്യും?'), ('A', 'A', 'ആദ്യം പണവും ചെറിയ പങ്കും നോക്കൂ. ഷെയർ കൊടുത്താൽ വെസ്റ്റിംഗ് നിർബന്ധം.'), ('V', 'wide', 'വേഗം കൊടുത്ത ഷെയർ പതുക്കെ തിരിച്ചുവരില്ല.')],
 'ഷെയർ ഏറ്റവും\nചെലവേറിയ ശമ്പളം', CTA_SWEAT, theme='tip',
 cap_ml='പണത്തിന് പകരം ഷെയർ കൊടുക്കുന്നത് പലപ്പോഴും ഏറ്റവും ചെലവേറിയ വഴിയാണ്: പണി കുറച്ച് മാസം, ഷെയർ എന്നേക്കും. ആദ്യം പണവും ചെറിയ പങ്കും നോക്കൂ; ഷെയർ കൊടുത്താൽ വെസ്റ്റിംഗ് നിർബന്ധം. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Three months of work, shares forever. Giving equity instead of paying is often the most expensive way to pay if the company grows. Look at cash plus a smaller stake first, and if you give shares, always add vesting. Save this.",
 cap_mg='Panathinu pakaram share kodukkunnathu palappozhum ettavum chelaveriya vazhiyaanu: pani kurachu maasam, share ennekkum. Aadyam panavum cheriya pankum nokku; share koduthaal vesting nirbandham. Ithu save cheyyu.')

duo('swt004', 'left_halfway', 'A', 'salon', 'ഡെവലപ്പർ തുടങ്ങും\nമുമ്പ്: 5\nഅക്കൗണ്ട്', [('A', 'wide', 'വിനീതേ, പുതിയ ഡെവലപ്പർ നാളെ തുടങ്ങും. അവൻ തന്നെ അക്കൗണ്ടുകൾ ഉണ്ടാക്കിക്കോളും.'), ('V', 'V', 'സോണിയേ, വേണ്ട. ഡൊമെയ്ൻ, ക്ലൗഡ്, കോഡ് റിപ്പോസിറ്ററി, പ്ലേ സ്റ്റോർ, ആപ്പ് സ്റ്റോർ: അഞ്ചും കമ്പനിയുടെ പേരിൽ.'), ('A', 'A', 'അവന് ആക്സസ് വേണ്ടേ?'), ('V', 'V', 'വേണം, മെമ്പർ ആയി. അഡ്മിൻ എപ്പോഴും ഫൗണ്ടർ. പോകുമ്പോൾ ആക്സസ് മാത്രം മാറ്റിയാൽ മതി.'), ('A', 'wide', 'ആദ്യ ദിവസം ശരിയാക്കിയാൽ അവസാന ദിവസം സമാധാനം.')],
 'അഡ്മിൻ എപ്പോഴും\nഫൗണ്ടർ', CTA_DEVSHARE, theme='tip',
 cap_ml='ഡെവലപ്പർ തുടങ്ങും മുമ്പ്: ഡൊമെയ്ൻ, ക്ലൗഡ്, കോഡ് റിപ്പോസിറ്ററി, പ്ലേ സ്റ്റോർ, ആപ്പ് സ്റ്റോർ അക്കൗണ്ടുകൾ കമ്പനിയുടെ പേരിൽ, അഡ്മിൻ ഫൗണ്ടർ. ഡെവലപ്പർ മെമ്പർ മാത്രം. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Before a developer starts: domain, cloud, code repository, Play Store and App Store accounts in the company's name with the founder as admin, and the developer added as a member. When they leave, you only change access. Save this.",
 cap_mg='Developer thudangum mumpu: domain, cloud, code repository, Play Store, App Store account-ukal company-yude peril, admin founder. Developer member maathram. Ithu save cheyyu.')

duo('swt005', 'left_halfway', 'B', 'metro', 'ഫണ്ടിംഗിന് മുമ്പ്:\nപോയവരുടെ കയ്യിൽ\nഷെയർ ഉണ്ടോ?', [('V', 'wide', 'അഞ്ജലീ, അടുത്ത മാസം ഇൻവെസ്റ്റർ മീറ്റിംഗ്. ക്യാപ് ടേബിൾ ഒന്ന് നോക്കണോ?'), ('A', 'A', 'കിരണേ, നോക്കണം. ഇപ്പോൾ കമ്പനിയിൽ ഇല്ലാത്ത ആരുടെയെങ്കിലും കയ്യിൽ ഷെയർ ഉണ്ടോ?'), ('V', 'V', 'പഴയ ഒരു ഡിസൈനറും ഒരു ഫ്രീലാൻസറും.'), ('A', 'A', 'അതാണ് ഡെഡ് ഇക്വിറ്റി. ഇൻവെസ്റ്റർമാർ ചോദിക്കും. കരാറിൽ ബൈബാക്ക് ഉണ്ടോ എന്ന് നോക്കി ഇപ്പോൾ തന്നെ സംസാരിക്കൂ.'), ('V', 'wide', 'ഇൻവെസ്റ്റർ ചോദിക്കും മുമ്പ് നീ ചോദിക്കൂ.')],
 'ഇൻവെസ്റ്റർ ചോദിക്കും\nമുമ്പ് നീ ചോദിക്കൂ', CTA_SWEAT, theme='tip',
 cap_ml='ഫണ്ടിംഗിന് മുമ്പ് ക്യാപ് ടേബിൾ നോക്കൂ: ഇപ്പോൾ കമ്പനിയിൽ ഇല്ലാത്തവരുടെ കയ്യിൽ ഷെയർ ഉണ്ടോ? അതാണ് ഡെഡ് ഇക്വിറ്റി, ഇൻവെസ്റ്റർമാർ ചോദിക്കും. ബൈബാക്ക് വ്യവസ്ഥ നോക്കി ഇപ്പോൾ തന്നെ സംസാരിക്കൂ. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Investor meeting next month? Check the cap table first: does anyone who no longer works with you still hold shares? That's dead equity, and investors will ask. Look for a buy-back clause and talk to them now. Save this.",
 cap_mg='Funding-inu mumpu cap table nokku: ippol company-yil illaathavarude kayyil share undo? Athaanu dead equity, investors chodikkum. Buyback vyavastha nokki ippol thanne samsaarikku. Ithu save cheyyu.')
