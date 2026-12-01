# staff tips 03 (2 Dec, 04:17 slot), theme="tip", duo3d: "What are the Labour Codes?", registrations are separate, no staff poaching during employment, role and reporting. Facts only from topics.FACTS_STAFF. General information only.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CS, CO = topics.CTA_STAFF, topics.CTA_OFFERLETTER

duo('sat006', 'first_hire', 'A', 'library', 'എന്താണ്\nലേബർ കോഡുകൾ?\n20 സെക്കൻഡിൽ', [
 ('A', 'wide', 'അനൂപേ, എല്ലാവരും ലേബർ കോഡ് എന്ന് പറയുന്നു. ഒറ്റ വാക്കിൽ എന്താ?'),
 ('V', 'V', 'ഗ്രീഷ്മേ, രാജ്യത്തെ പുതിയ നാല് തൊഴിൽ നിയമങ്ങൾ. 2025 നവംബർ 21 മുതൽ നിലവിൽ.'),
 ('A', 'A', 'ചെറിയ സ്ഥാപനത്തിന് എന്ത് മാറ്റം?'),
 ('V', 'V', 'ഒന്ന് ഉറപ്പ്: ഓരോ ജീവനക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കണം. ബാക്കി സ്ഥാപനം അനുസരിച്ച് വിദഗ്ധനോട് ചോദിക്കൂ.'),
 ('A', 'wide', 'ആദ്യ പടി: ഓരോരുത്തർക്കും ലെറ്റർ.')],
 'ആദ്യ പടി:\nഓരോരുത്തർക്കും ലെറ്റർ', CO, theme='tip',
 cap_ml='ലേബർ കോഡുകൾ: 2025 നവംബർ 21 മുതൽ നിലവിൽ വന്ന നാല് പുതിയ ദേശീയ തൊഴിൽ നിയമങ്ങൾ. ഒന്ന് ഉറപ്പ്: ഓരോ ജീവനക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കണം. ബാക്കി നിങ്ങളുടെ സ്ഥാപനം അനുസരിച്ച് വിദഗ്ധനോട് ചോദിക്കൂ. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="What are the Labour Codes? The four new national labour laws in force from 21 Nov 2025. One thing is clear for every employer: give each employee an appointment letter. Check the rest for your business with a professional. Save this.",
 cap_mg='Labour Code-ukal: 2025 November 21 muthal nilavil vanna naalu puthiya deshiya thozhil niyamangal. Onnu urappu: oro jeevanakkaaranum appointment letter kodukkanam. Baakki ningalude sthaapanam anusaricchu vidagdhanodu chodikku. Ithu save cheyyu.')

duo('sat007', 'first_hire', 'B', 'juiceshop', '"കരാർ ഒപ്പിട്ടു,\nഇനി രജിസ്ട്രേഷൻ\nഒന്നും വേണ്ട"', [
 ('A', 'wide', 'നൗഷാദിക്കാ, രണ്ട് സ്റ്റാഫിനും കരാർ ഒപ്പിട്ടു. ഇനി എല്ലാം ശരിയായില്ലേ?'),
 ('V', 'V', 'റസിയാ, കരാർ ഒരു ഭാഗം മാത്രം. കടയുടെ ഷോപ്സ് ആൻഡ് എസ്റ്റാബ്ലിഷ്മെന്റ്സ് രജിസ്ട്രേഷൻ വേറെ.'),
 ('A', 'A', 'പി.എഫും ഇ.എസ്.ഐയും?'),
 ('V', 'V', 'അതിന്റെ നിയമങ്ങളും വേറെ. പി.എഫ് ജീവനക്കാരുടെ സമ്പാദ്യ നിധി, ഇ.എസ്.ഐ ചികിത്സാ ഇൻഷുറൻസ്. ബാധകമാണോ എന്ന് നോക്കൂ.'),
 ('A', 'wide', 'കരാർ ഒന്ന്, രജിസ്ട്രേഷൻ വേറെ.')],
 'കരാർ ഒന്ന്,\nരജിസ്ട്രേഷൻ വേറെ', CS, theme='tip',
 cap_ml='സ്റ്റാഫ് കരാർ ഒപ്പിട്ടാലും ഷോപ്സ് ആൻഡ് എസ്റ്റാബ്ലിഷ്മെന്റ്സ് രജിസ്ട്രേഷനും പി.എഫ് (ജീവനക്കാരുടെ സമ്പാദ്യ നിധി), ഇ.എസ്.ഐ (ചികിത്സാ ഇൻഷുറൻസ്) നിയമങ്ങളും വേറെയാണ്. നിങ്ങൾക്ക് ബാധകമായത് ഏതെന്ന് നോക്കൂ. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="Signed staff agreements, so you're done? Shops and Establishments registration and PF (employee provident fund) / ESI (health insurance) rules apply separately. Check which apply to you. Save this.",
 cap_mg='Staff karaar oppittaalum Shops and Establishments registration-um PF (jeevanakkaarude sampaadya nidhi), ESI (chikithsaa insurance) niyamangalum vereyaanu. Ningalkku baadhakamaayathu ethennu nokku. Ithu save cheyyu.')

duo('sat008', 'staff_left', 'A', 'mall', 'സീനിയർ പോകും\nമുമ്പ് രണ്ട്\nജൂനിയർമാരെ വിളിച്ചു', [
 ('A', 'wide', 'ജാഫറിക്കാ, രാജി വെച്ച മാനേജർ നോട്ടീസ് കാലത്ത് തന്നെ രണ്ട് ജൂനിയർമാരെ പുതിയ കടയിലേക്ക് വിളിക്കുന്നു.'),
 ('V', 'V', 'സുമയ്യാ, ലെറ്ററിൽ ജോലിയിലുള്ള കാലത്ത് സ്റ്റാഫിനെയും ക്ലയന്റിനെയും കൊണ്ടുപോകരുത് എന്ന വ്യവസ്ഥ ഉണ്ടോ?'),
 ('A', 'A', 'ഉണ്ട്. നോട്ടീസ് കാലവും ജോലിയല്ലേ?'),
 ('V', 'V', 'അതെ, ആ കാലത്ത് ഇത് ബാധകമാകാം. രേഖകൾ സൂക്ഷിച്ച് ലേബർ നിയമ വിദഗ്ധനോട് ചോദിക്കൂ.'),
 ('A', 'wide', 'ജോലിയിലുള്ളപ്പോഴാണ് ഈ വ്യവസ്ഥയുടെ ശക്തി.')],
 'ജോലിയിലുള്ളപ്പോഴാണ്\nശക്തി', CS, theme='tip',
 cap_ml='ജോലിയിലുള്ള കാലത്ത് (നോട്ടീസ് കാലം ഉൾപ്പെടെ) സ്റ്റാഫിനെയും ക്ലയന്റിനെയും കൊണ്ടുപോകരുത് എന്ന വ്യവസ്ഥ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ എഴുതൂ. പോയ ശേഷമുള്ള നിയന്ത്രണങ്ങൾ പൊതുവെ നിലനിൽക്കില്ല. പൊതുവായ വിവരം മാത്രം. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="A resigning manager is recruiting your juniors during the notice period? Put a no-poaching of staff and clients clause covering the whole employment, notice period included. Post-employment restrictions generally fail. General information only. Save this.",
 cap_mg='Joliyilulla kaalathu (notice kaalam ulppede) staff-ineyum client-ineyum kondupokaruthu enna vyavastha appointment letter-il ezhuthu. Poya shesham ulla niyanthranangal pothuve nilanilkkilla. Pothuvaaya vivaram maathram. Ithu save cheyyu.')

duo('sat009', 'first_hire', 'B', 'kitchen', '"ആരാ എന്റെ\nബോസ്?" പുതിയ\nസ്റ്റാഫിന്റെ ചോദ്യം', [
 ('A', 'wide', 'രാജേഷേ, പുതിയ കുക്ക് ചോദിക്കുന്നു, ആരുടെ നിർദ്ദേശം കേൾക്കണം എന്ന്. നീയോ ഹെഡ് ഷെഫോ?'),
 ('V', 'V', 'ബിന്ദൂ, ലെറ്ററിൽ റോളും ആരോട് റിപ്പോർട്ട് ചെയ്യണം എന്നും എഴുതിയില്ലേ?'),
 ('A', 'A', 'പേര് മാത്രം, "കുക്ക്" എന്ന്.'),
 ('V', 'V', 'എന്തൊക്കെ ചെയ്യണം, ആരോട് പറയണം എന്ന് മൂന്ന് വരി എഴുതൂ. പിന്നീടുള്ള പല തർക്കവും ഇവിടെ തീരും.'),
 ('A', 'wide', 'റോൾ വ്യക്തം, അടുക്കള ശാന്തം.')],
 'റോൾ വ്യക്തം,\nഅടുക്കള ശാന്തം', CO, theme='tip',
 cap_ml='അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ജോലിയുടെ പേര് മാത്രം പോരാ: എന്തൊക്കെ ചെയ്യണം, ആരോട് റിപ്പോർട്ട് ചെയ്യണം എന്ന് രണ്ടോ മൂന്നോ വരി എഴുതൂ. പിന്നീടുള്ള പല തർക്കവും ഒഴിവാകും. ഇത് സേവ് ചെയ്യൂ.',
 cap_en="A job title isn't a role. In the appointment letter, add two or three lines on what the person does and who they report to. It prevents many later disputes. Save this.",
 cap_mg='Appointment letter-il joliyude peru maathram poraa: enthokke cheyyanam, aarodu report cheyyanam ennu rando moonno vari ezhuthu. Pinneedulla pala tharkkavum ozhivaakum. Ithu save cheyyu.')
