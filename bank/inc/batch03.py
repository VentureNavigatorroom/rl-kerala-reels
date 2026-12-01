# inc batch 03 (2 Dec, 00:17 slot): 3D explainers + agreement angles. CURRICULUM inc angles 1, 5, 6, 7, 9 (deeper). Facts only from topics.FACTS_INC. No amounts, never promise selection or a grant, never say a scheme is open.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CI, CS = topics.CTA_INCUBATION, topics.CTA_SCHEME

duo('ibd012', 'campus_founder', 'A', 'classroom', '"ടി.ബി.ഐ-യിൽ\nഅപേക്ഷിക്ക്"\nഎന്താ ടി.ബി.ഐ?', [
 ('V', 'V', 'നിമിഷേ, സാർ പറഞ്ഞു ടി.ബി.ഐ-യിൽ അപേക്ഷിക്കാൻ. അത് എന്താ?'),
 ('A', 'A', 'ആദർശേ, ടെക്നോളജി ബിസിനസ് ഇൻകുബേറ്റർ. ഡി.എസ്.ടി നിധി പദ്ധതിയിൽ സ്ഥാപനങ്ങളിൽ നടത്തുന്ന ഇൻകുബേറ്ററുകൾ.'),
 ('V', 'V', 'അവിടെ പണം കിട്ടുമോ?'),
 ('A', 'A', 'ഉറപ്പില്ല. സ്ഥലം, മെന്റർമാർ, ലാബ്, ഇൻവെസ്റ്റർ ബന്ധം. ചില ഗ്രാന്റുകൾ ഇൻകുബേറ്റർ വഴി മാത്രം വരും.'),
 ('V', 'wide', 'ഇൻകുബേഷൻ ഒരു തുടക്കം, ഫണ്ട് അല്ല.'),
 ('A', 'wide', 'അതാണ് സത്യം.')],
 'ഇൻകുബേഷൻ ഒരു\nതുടക്കം, ഫണ്ട് അല്ല', CI, theme='faq',
 cap_ml='ടി.ബി.ഐ എന്നാൽ ടെക്നോളജി ബിസിനസ് ഇൻകുബേറ്റർ: ഡി.എസ്.ടി നിധി (ശാസ്ത്ര സാങ്കേതിക വകുപ്പിന്റെ പദ്ധതി) വഴി സ്ഥാപനങ്ങളിൽ നടത്തുന്നവ. സ്ഥലം, മെന്റർമാർ, ലാബ്, ഇൻവെസ്റ്റർ ബന്ധം തരും; പണം ഉറപ്പില്ല. നിങ്ങളുടെ അടുത്ത് ഒരു ടി.ബി.ഐ ഉണ്ടോ?',
 cap_en="A TBI is a Technology Business Incubator, run at institutions under DST's NIDHI programme. It offers space, mentors, labs and investor connects; cash isn't guaranteed. Is there a TBI near you?",
 cap_mg='TBI ennaal Technology Business Incubator: DST NIDHI (shaasthra saankethika vakuppinte paddhathi) vazhi sthaapanangalil nadatthunnava. Sthalam, mentor-maar, lab, investor bandham tharum; panam urappilla. Ningalude adutthu oru TBI undo?')

duo('ibd013', 'incubator_offer', 'B', 'office', '"അടലിന് സർക്കാർ\nഗ്രാന്റ്, നമുക്കും\nകിട്ടും"', [
 ('A', 'wide', 'ഫൈസലേ, അടൽ ഇൻകുബേഷൻ സെന്ററിന് സർക്കാർ ഗ്രാന്റ് ഉണ്ട്. അപ്പോൾ നമുക്കും കിട്ടുമല്ലോ?'),
 ('V', 'V', 'അനഘേ, അടൽ ഇന്നൊവേഷൻ മിഷന്റെ ഗ്രാന്റ് പോകുന്നത് ഇൻകുബേറ്ററിനാണ്, സ്റ്റാർട്ടപ്പിനല്ല.'),
 ('A', 'A', 'അപ്പോൾ നമുക്ക് എന്ത്?'),
 ('V', 'V', 'അവരുടെ സൗകര്യങ്ങൾ, മെന്റർമാർ, ബന്ധങ്ങൾ. ചേരും മുമ്പ് ഇൻകുബേഷൻ എഗ്രിമെന്റ് വായിക്ക്.'),
 ('A', 'wide', 'ഇൻകുബേറ്ററിന്റെ ഗ്രാന്റ്, നമ്മുടെ ഗ്രാന്റല്ല.'),
 ('V', 'wide', 'വ്യത്യാസം ഓർക്കുക.')],
 'ഇൻകുബേറ്ററിന്റെ ഗ്രാന്റ്\nനമ്മുടേതല്ല', CI, theme='faq',
 cap_ml='അടൽ ഇൻകുബേഷൻ സെന്ററുകൾക്ക് അടൽ ഇന്നൊവേഷൻ മിഷൻ നൽകുന്ന ഗ്രാന്റ് ഇൻകുബേറ്ററിനാണ്, സ്റ്റാർട്ടപ്പിനല്ല. സ്റ്റാർട്ടപ്പിന് കിട്ടുന്നത് സൗകര്യങ്ങളും മെന്റർമാരും ബന്ധങ്ങളും. ചേരും മുമ്പ് എഗ്രിമെന്റ് വായിക്കുക. ഇത് നിങ്ങൾക്ക് അറിയാമായിരുന്നോ?',
 cap_en="The Atal Innovation Mission's grant to Atal Incubation Centres goes to the incubator, not to the startups in it. Startups get facilities, mentors and connections. Read the agreement before joining. Did you know this?",
 cap_mg='Atal Incubation Centre-ukalkku Atal Innovation Mission nalkunna grant incubator-nu aanu, startup-nalla. Startup-nu kittunnathu saukaryangalum mentor-maarum bandhangalum. Cherum mumbu agreement vaayikkuka. Ithu ningalkku ariyaamaayirunno?')

duo('ibd014', 'grant_hunt', 'A', 'library', 'നിധി-പ്രയാസ്\nനേരിട്ട്\nഅപേക്ഷിക്കാമോ?', [
 ('V', 'V', 'സനിതേ, പ്രോട്ടോടൈപ്പിന് നിധി-പ്രയാസ് എന്ന് കേട്ടു. ഞാൻ നേരിട്ട് അപേക്ഷിക്കട്ടെ?'),
 ('A', 'A', 'ഷമീറേ, അത് പ്രയാസ് സെന്ററുകളായ ഇൻകുബേറ്ററുകൾ വഴിയാണ് വരുന്നത്.'),
 ('V', 'V', 'അപ്പോൾ ആദ്യം ഇൻകുബേറ്റർ?'),
 ('A', 'A', 'അതെ, ബയോടെക്കിൽ ബിറാക് ബിഗ് പോലുള്ളവയും പങ്കാളി ഇൻകുബേറ്റർ വഴി. ഇപ്പോൾ കോൾ തുറന്നോ എന്ന് ഔദ്യോഗികമായി നോക്ക്.'),
 ('V', 'wide', 'വഴി അറിഞ്ഞാൽ പകുതി ജോലി കഴിഞ്ഞു.'),
 ('A', 'wide', 'ബാക്കി നല്ല അപേക്ഷ.')],
 'വഴി അറിഞ്ഞാൽ\nപകുതി ജോലി', CS, theme='faq',
 cap_ml='ചില ഗ്രാന്റുകൾ ഇൻകുബേറ്റർ വഴി മാത്രം: നിധി-പ്രയാസ് പ്രയാസ് സെന്ററുകൾ വഴി, ബിറാക് ബിഗ് (ബയോടെക്നോളജി ഇഗ്നിഷൻ ഗ്രാന്റ്) പങ്കാളി ഇൻകുബേറ്ററുകൾ വഴി. അപേക്ഷിക്കും മുമ്പ് ഇപ്പോൾ കോൾ തുറന്നിട്ടുണ്ടോ എന്ന് ഔദ്യോഗികമായി പരിശോധിക്കുക. നിങ്ങളുടേത് ഏത് മേഖലയാണ്?',
 cap_en='Some grants only reach you through an incubator: NIDHI-PRAYAS through PRAYAS centres, BIRAC BIG (Biotechnology Ignition Grant) through partner incubators. Check the official site for a live call before applying. What sector are you in?',
 cap_mg='Chila grant-ukal incubator vazhi maathram: NIDHI-PRAYAS PRAYAS centre-ukal vazhi, BIRAC BIG (Biotechnology Ignition Grant) pankaali incubator-ukal vazhi. Apekshikkum mumbu ippol call thurannittundo ennu audyogikamaayi parishodhikkuka. Ningaludethu ethu mekhalayaanu?')

duo('ibd015', 'grant_hunt', 'B', 'metro', '"ഫണ്ട് ഓഫ് ഫണ്ട്സിൽ\nനേരിട്ട്\nഅപേക്ഷിച്ചു"', [
 ('A', 'wide', 'റോഷനേ, സ്റ്റാർട്ടപ്പ് ഇന്ത്യ ഫണ്ട് ഓഫ് ഫണ്ട്സിൽ ഞാൻ നേരിട്ട് അപേക്ഷിക്കാൻ നോക്കുന്നു.'),
 ('V', 'V', 'ജിൻസീ, അത് ഗ്രാന്റല്ല. സെബി രജിസ്റ്റർ ചെയ്ത ഫണ്ടുകൾ വഴിയാണ് അത് നിക്ഷേപിക്കുന്നത്.'),
 ('A', 'A', 'അപ്പോൾ സ്റ്റാർട്ടപ്പിന് നേരിട്ട് പറ്റില്ലേ?'),
 ('V', 'V', 'ഇല്ല. ആ ഫണ്ടുകൾ ഇക്വിറ്റി എടുത്താണ് നിക്ഷേപിക്കുന്നത്. സെബി എന്നാൽ ഓഹരി വിപണി നിയന്ത്രിക്കുന്ന ബോർഡ്.'),
 ('A', 'wide', 'പേരിൽ ഫണ്ട്, പക്ഷേ ഗ്രാന്റല്ല.'),
 ('V', 'wide', 'അതാണ്.')],
 'പേരിൽ ഫണ്ട്,\nപക്ഷേ ഗ്രാന്റല്ല', CS, theme='faq',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഇന്ത്യ ഫണ്ട് ഓഫ് ഫണ്ട്സ് ഗ്രാന്റല്ല: സെബി (ഓഹരി വിപണി നിയന്ത്രണ ബോർഡ്) രജിസ്റ്റർ ചെയ്ത ഫണ്ടുകൾ വഴിയാണ് നിക്ഷേപം; സ്റ്റാർട്ടപ്പുകൾക്ക് നേരിട്ട് അപേക്ഷിക്കാനാവില്ല. ഇത് ആശയക്കുഴപ്പമായിരുന്നോ?',
 cap_en="Startup India Fund of Funds is not a grant: it invests through SEBI-registered funds (SEBI is the securities market regulator), and startups can't apply to it directly. Was this confusing for you?",
 cap_mg='Startup India Fund of Funds grant-alla: SEBI (ohari vipani niyanthrana board) register cheytha fund-ukal vazhiyaanu nikshepam; startup-ukalkku nerittu apekshikkaanaavilla. Ithu aashayakkuzhappamaayirunno?')

duo('ibd016', 'grant_hunt', 'A', 'rooftop', 'പഴയ വീഡിയോ കണ്ട്\nസീഡ് ഫണ്ട് സ്കീമിന്\nഅപേക്ഷിക്കാൻ പോയി', [
 ('V', 'V', 'ഗ്രീഷ്മേ, ഒരു പഴയ വീഡിയോയിൽ സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട് സ്കീം കണ്ടു. ഇന്ന് അപേക്ഷിക്കാം.'),
 ('A', 'A', 'വിജയേ, ആ സ്കീം 2026 മെയ് 31-ന് പുതിയ സ്റ്റാർട്ടപ്പ് അപേക്ഷകൾ എടുക്കുന്നത് നിർത്തി.'),
 ('V', 'V', 'വീഡിയോയിൽ അത് പറഞ്ഞില്ലല്ലോ!'),
 ('A', 'A', 'അതാണ് കാര്യം. ഏത് സ്കീമും ഔദ്യോഗിക സൈറ്റിൽ ഇപ്പോഴത്തെ കോൾ നോക്കിയിട്ട് മാത്രം.'),
 ('V', 'wide', 'വീഡിയോ പഴയതാകും, സൈറ്റ് പുതിയത്.'),
 ('A', 'wide', 'അവിടെ നോക്ക്.')],
 'വീഡിയോ പഴയതാകും,\nസൈറ്റ് പുതിയത്', CS, theme='faq',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട് സ്കീം 2026 മെയ് 31-ന് പുതിയ സ്റ്റാർട്ടപ്പ് അപേക്ഷകൾ എടുക്കുന്നത് നിർത്തി. പഴയ വീഡിയോയോ പോസ്റ്റോ നോക്കി അപേക്ഷിക്കരുത്; ഔദ്യോഗിക സൈറ്റിൽ ഇപ്പോഴത്തെ കോൾ പരിശോധിക്കുക. നിങ്ങൾ ഏത് സ്കീം നോക്കുന്നു?',
 cap_en="The Startup India Seed Fund Scheme stopped taking new startup applications on 31 May 2026. Don't apply from an old video or post; check the live call on the official site. Which scheme are you looking at?",
 cap_mg='Startup India Seed Fund Scheme 2026 May 31-nu puthiya startup apekshakal edukkunnathu nirtthi. Pazhaya video-yo post-o nokki apekshikkaruth; audyogika site-il ippozhatthe call parishodhikkuka. Ningal ethu scheme nokkunnu?')

duo('ibd017', 'incubator_offer', 'B', 'home', 'ഇൻകുബേറ്റർ\nഎഗ്രിമെന്റിൽ:\n"ഐ.പി ഞങ്ങൾക്ക്"', [
 ('A', 'wide', 'ടോണീ, ഇൻകുബേഷൻ എഗ്രിമെന്റിൽ ഉണ്ടാക്കുന്ന ഐ.പി ഇൻകുബേറ്ററിന്റേത് എന്ന് എഴുതിയിരിക്കുന്നു.'),
 ('V', 'V', 'മിനീ, ഐ.പി എന്നാൽ നിന്റെ കോഡ്, ഡിസൈൻ, ബ്രാൻഡ് പോലുള്ള ബൗദ്ധിക സ്വത്ത്. അത് സ്റ്റാർട്ടപ്പിന്റേതായി നിൽക്കണം.'),
 ('A', 'A', 'ഒപ്പിട്ടാൽ എന്ത് സംഭവിക്കും?'),
 ('V', 'V', 'പിന്നീട് ഇൻവെസ്റ്റർ ചോദിക്കും: ഈ ഉൽപ്പന്നം ആരുടേത്? ഒപ്പിടും മുമ്പ് ചോദിച്ച് മാറ്റാൻ ശ്രമിക്ക്.'),
 ('A', 'wide', 'ഐ.പി നമ്മുടെ വീട്.'),
 ('V', 'wide', 'വാടകയ്ക്ക് കൊടുക്കരുത്.')],
 'ഐ.പി നമ്മുടെ വീട്,\nവാടകയ്ക്ക് കൊടുക്കരുത്', CI, theme='faq',
 cap_ml='ഇൻകുബേഷൻ എഗ്രിമെന്റിൽ ഐ.പി (കോഡ്, ഡിസൈൻ, ബ്രാൻഡ് പോലുള്ള ബൗദ്ധിക സ്വത്ത്) ആരുടേത് എന്ന് വായിക്കുക. ഐ.പി സ്റ്റാർട്ടപ്പിന്റേതായി നിൽക്കണം; ഇല്ലെങ്കിൽ പിന്നീട് ഇൻവെസ്റ്റർമാർ ചോദ്യം ചെയ്യും. ഇത് പൊതുവായ വിവരമാണ്, നിയമോപദേശമല്ല. നിങ്ങളുടെ എഗ്രിമെന്റ് എന്ത് പറയുന്നു?',
 cap_en="In an incubation agreement, read who owns the IP (code, designs, brand). IP should stay with the startup; otherwise investors will question it later. General information, not legal advice. What does yours say?",
 cap_mg='Incubation agreement-il IP (code, design, brand polulla bauddhika swatthu) aarudethu ennu vaayikkuka. IP startup-intethaayi nilkkanam; illenkil pinneedu investor-maar chodyam cheyyum. Ithu pothuvaaya vivaramaanu, niyamopadeshamalla. Ningalude agreement enthu parayunnu?')

duo('ibd018', 'incubator_offer', 'A', 'gym', '"അടുത്ത റൗണ്ടിൽ\nആദ്യ അവകാശം\nഞങ്ങൾക്ക്"', [
 ('V', 'V', 'ദേവികേ, കോർപ്പറേറ്റ് ഇൻകുബേറ്ററിന്റെ എഗ്രിമെന്റിൽ: അടുത്ത റൗണ്ടിൽ ആദ്യ അവകാശം അവർക്ക്.'),
 ('A', 'A', 'സജീ, അതിനർത്ഥം പുതിയ ഇൻവെസ്റ്റർ വന്നാലും ആദ്യം അവരോട് ചോദിക്കണം. ചിലപ്പോൾ മറ്റുള്ളവർ മടിക്കും.'),
 ('V', 'V', 'വേറെ എന്ത് നോക്കണം?'),
 ('A', 'A', 'ബോർഡ് സീറ്റ്, വീറ്റോ, എക്സ്ക്ലൂസിവിറ്റി, ലോക്ക്-ഇൻ. എല്ലാം ചോദിച്ച് മനസ്സിലാക്കി ഒപ്പിടുക.'),
 ('V', 'wide', 'ഇന്നത്തെ ഒപ്പ്, നാളത്തെ റൗണ്ട്.'),
 ('A', 'wide', 'രണ്ടും ബന്ധമുണ്ട്.')],
 'ഇന്നത്തെ ഒപ്പ്,\nനാളത്തെ റൗണ്ട്', CI, theme='faq',
 cap_ml='ചില ഇൻകുബേറ്റർ എഗ്രിമെന്റുകളിൽ അടുത്ത റൗണ്ടിൽ ആദ്യ അവകാശം, ബോർഡ് സീറ്റ്, വീറ്റോ (തടയാനുള്ള അവകാശം), എക്സ്ക്ലൂസിവിറ്റി, ലോക്ക്-ഇൻ എന്നിവ ഉണ്ടാകാം. ഇവ പിന്നീടുള്ള റൗണ്ടുകളെ ബാധിക്കാം; ഒപ്പിടും മുമ്പ് ചോദിക്കുക. ഇത് പൊതുവായ വിവരമാണ്. നിങ്ങളുടെ എഗ്രിമെന്റിൽ ഇവ ഉണ്ടോ?',
 cap_en='Some incubation agreements include a first right on your next round, a board seat, veto rights, exclusivity or a lock-in. These can affect later rounds, so ask before you sign. General information only. Does yours have any?',
 cap_mg='Chila incubator agreement-ukalil aduttha round-il aadya avakaasham, board seat, veto (thadayaanulla avakaasham), exclusivity, lock-in enniva undaakaam. Iva pinneedulla round-ukale baadhikkaam; oppidum mumbu chodikkuka. Ithu pothuvaaya vivaramaanu. Ningalude agreement-il iva undo?')

duo('ibd019', 'grant_received', 'B', 'hospital', '"യൂട്ടിലൈസേഷൻ\nസർട്ടിഫിക്കറ്റ്\nഅയക്കൂ" എന്ന് മെയിൽ', [
 ('A', 'wide', 'അനീഷേ, ഗ്രാന്റ് കൊടുത്തവർ യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് ചോദിക്കുന്നു. അത് എന്താ?'),
 ('V', 'V', 'സുമീ, കിട്ടിയ പണം എന്തിന് ചെലവാക്കി എന്ന് കാണിക്കുന്ന രേഖ. ബില്ലുകളും കണക്കും ചേർത്ത്.'),
 ('A', 'A', 'അത് വൈകിയാൽ?'),
 ('V', 'V', 'അടുത്ത ഗഡു വൈകാം. ഗ്രാന്റ് പലപ്പോഴും ഘട്ടങ്ങളായാണ് വരുന്നത്, ഓരോന്നും മൈൽസ്റ്റോണിനും രേഖയ്ക്കും ശേഷം.'),
 ('A', 'wide', 'ബില്ല് സൂക്ഷിച്ചാൽ ഗഡു വരും.'),
 ('V', 'wide', 'കൃത്യം.')],
 'ബില്ല് സൂക്ഷിച്ചാൽ\nഗഡു വരും', CS, theme='faq',
 cap_ml='യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ് എന്നാൽ ഗ്രാന്റ് പണം എന്തിന് ചെലവാക്കി എന്ന് ബില്ലുകളോടെ കാണിക്കുന്ന രേഖ. ഗ്രാന്റുകൾ പലപ്പോഴും ഘട്ടങ്ങളായി വരും; രേഖ വൈകിയാൽ അടുത്ത ഗഡുവും വൈകാം. ഉപയോഗിക്കാത്ത പണം തിരിച്ചു നൽകേണ്ടി വരാം. നിങ്ങൾ ബില്ലുകൾ എങ്ങനെ സൂക്ഷിക്കുന്നു?',
 cap_en="A utilisation certificate shows, with bills, what the grant money was spent on. Grants often come in tranches, and a late certificate can delay the next one. Unused money may have to be returned. How do you keep your bills?",
 cap_mg='Utilisation certificate ennaal grant panam enthinu chelavaakki ennu bill-ukalode kaanikkunna rekha. Grant-ukal palappozhum ghattangalaayi varum; rekha vaikiyaal aduttha gaduvum vaikaam. Upayogikkaattha panam thirichu nalkendi varaam. Ningal bill-ukal engane sookshikkunnu?')
