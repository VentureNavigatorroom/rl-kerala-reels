# team tips 02 (3 Dec, 08:17 slot, session B): tip reels as duo3d scenes, theme="tip". Facts only from topics.FACTS_TEAM.
# Curriculum angles: 7 leave and hours, 9 notice periods, 10 relieving / experience letters, 4 gratuity fixed-term.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CP, CE = topics.CTA_POSH, topics.CTA_EXIT

# tip: leave and hours on paper (angle 7)
duo('wxt005', 'hr_policy', 'A', 'salon', '"ഇന്ന് ലീവ് വേണം"\n"എത്ര ലീവ് ബാക്കി?"\nആർക്കും അറിയില്ല', [
 ('A', 'wide', 'വിനീത്, സലൂണിൽ ആര് എത്ര ലീവ് എടുത്തു എന്ന് ഒരു കണക്കും ഇല്ല. എന്നും തർക്കം.'),
 ('V', 'V', 'സോണിയ, ഒരു പേജ് HR പോളിസി എഴുത്: ജോലി സമയം, ലീവ് തരം, എങ്ങനെ ചോദിക്കണം, ഹാജർ എങ്ങനെ എഴുതും.'),
 ('A', 'A', 'കണക്ക് എവിടെ വെക്കും?'),
 ('V', 'V', 'ഒരു ലളിതമായ ലീവ് രജിസ്റ്റർ, എല്ലാവർക്കും കാണാവുന്നത്. ഓർമ്മയല്ല, രേഖ പറയട്ടെ.'),
 ('A', 'wide', 'ഓർമ്മയല്ല, രജിസ്റ്റർ.')],
 'ഓർമ്മയല്ല,\nരജിസ്റ്റർ', CE, theme='tip',
 cap_ml='ലീവിന്റെ പേരിൽ എന്നും തർക്കമാണോ? ജോലി സമയം, ലീവ് തരം, ചോദിക്കേണ്ട രീതി, ഹാജർ എന്നിവ ഒരു പേജ് HR പോളിസിയിൽ എഴുതൂ; എല്ലാവർക്കും കാണാവുന്ന ലീവ് രജിസ്റ്റർ വെക്കൂ. നിങ്ങളുടെ ലീവ് കണക്ക് എവിടെയാ?',
 cap_en='Fighting about leave every week? Write hours, leave types, how to ask and attendance into a one-page HR policy, and keep a leave register everyone can see. Where is your leave record?',
 cap_mg='Leave-inte peril ennum tharkkamaano? Joli samayam, leave tharam, chodikkenda reethi, haajar ennivaye oru page HR policy-il ezhuthu; ellaavarkkum kaanaavunna leave register vekku. Ningalude leave kanakku evideya?')

# tip: notice period comes from the appointment letter (angle 9)
duo('wxt006', 'resignation', 'B', 'mobileshop', '"നാളെ മുതൽ വരില്ല"\nമൊബൈൽ ഷോപ്പിലെ\nടെക്നീഷ്യൻ', [
 ('A', 'wide', 'ഫഹദ്, ടെക്നീഷ്യൻ ഇന്നലെ രാത്രി മെസേജ് അയച്ചു, നാളെ മുതൽ വരില്ല എന്ന്. നോട്ടീസ് ഒന്നും ഇല്ലേ?'),
 ('V', 'V', 'ഹന്ന, നോട്ടീസ് കാലാവധി അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ എഴുതിയതാണ് നോക്കുക. അവന്റെ കത്തിൽ എന്താ?'),
 ('A', 'A', 'കത്ത് കൊടുത്തിട്ടേയില്ല.'),
 ('V', 'V', 'അതാ കുഴപ്പം. ഇനി എടുക്കുന്ന ഓരോരുത്തർക്കും കത്തിൽ നോട്ടീസ് ഇരുവശത്തേക്കും എഴുതിവെക്ക്.'),
 ('A', 'wide', 'നോട്ടീസ് കത്തിലാ, മെസേജിലല്ല.')],
 'നോട്ടീസ് കത്തിലാ,\nമെസേജിലല്ല', CE, theme='tip',
 cap_ml='സ്റ്റാഫ് പെട്ടെന്ന് പോയാൽ എത്ര നോട്ടീസ് വേണം? അത് അപ്പോയിന്റ്മെന്റ് ലെറ്ററിലെ വ്യവസ്ഥ പറയും. ഓരോ ജീവനക്കാരന്റെയും കത്തിൽ ഇരുവശത്തേക്കുമുള്ള നോട്ടീസ് എഴുതൂ. നിങ്ങളുടെ കത്തിൽ നോട്ടീസ് ഉണ്ടോ?',
 cap_en="How much notice must a leaving employee give? The appointment letter decides. Write notice terms for both sides into every employee's letter. Does yours have one?",
 cap_mg='Staff pettennu poyaal ethra notice venam? Athu appointment letter-ile vyavastha parayum. Oro jeevanakkaarantheyum kathil iruvashathekkumulla notice ezhuthu. Ningalude kathil notice undo?')

# tip: relieving and experience letters (angle 10)
duo('wxt007', 'resignation', 'A', 'hotellobby', 'പുതിയ ജോലി കിട്ടി.\nപഴയ സ്ഥലം\nറിലീവിംഗ് ലെറ്റർ തരുന്നില്ല', [
 ('A', 'wide', 'ജെയ്സൺ, റിസപ്ഷനിസ്റ്റ് പോയിട്ട് ഒരു മാസം. പുതിയ ഹോട്ടൽ റിലീവിംഗ് ലെറ്റർ ചോദിക്കുന്നു എന്ന് പറഞ്ഞ് വിളിച്ചു.'),
 ('V', 'V', 'നീതു, റിലീവിംഗ് ലെറ്റർ എന്നാൽ ജോലി വിട്ടു, ബാധ്യതകൾ തീർന്നു എന്ന കത്ത്. എക്സ്പീരിയൻസ് ലെറ്റർ ചെയ്ത ജോലിയും കാലവും.'),
 ('A', 'A', 'എപ്പോൾ കൊടുക്കണം?'),
 ('V', 'V', 'അവസാന ദിവസം, സാധനങ്ങളും അക്സസും തിരിച്ചു വാങ്ങിയ ശേഷം. എക്സിറ്റ് ചെക്ക്ലിസ്റ്റിൽ അതും ചേർക്ക്.'),
 ('A', 'wide', 'നല്ല പിരിയലിന് ഒരു കത്ത്.')],
 'നല്ല പിരിയലിന്\nഒരു കത്ത്', CE, theme='tip',
 cap_ml='റിലീവിംഗ് ലെറ്റർ (ജോലി വിട്ടു, ബാധ്യതകൾ തീർന്നു എന്ന കത്ത്), എക്സ്പീരിയൻസ് ലെറ്റർ (ചെയ്ത ജോലിയും കാലവും) അവസാന ദിവസം തന്നെ കൊടുക്കൂ, സാധനങ്ങളും അക്കൗണ്ട് അക്സസും തിരിച്ചെടുത്ത ശേഷം. നിങ്ങളുടെ എക്സിറ്റ് ചെക്ക്ലിസ്റ്റിൽ ഇത് ഉണ്ടോ?',
 cap_en="Give the relieving letter (left the job, nothing pending) and experience letter (role and period) on the last day, after the laptop and account access are back. Is it on your exit checklist?",
 cap_mg='Relieving letter (joli vittu, baadhyathakal theernnu enna kathu), experience letter (cheytha joliyum kaalavum) avasaana divasam thanne kodukku, saadhanangalum account access-um thirichedutha shesham. Ningalude exit checklist-il ithu undo?')

# tip: fixed-term gratuity after one year (angle 4)
duo('wxt008', 'final_settlement', 'C', 'canteen', 'ഒന്നര വർഷത്തെ കരാർ.\n"ഗ്രാറ്റുവിറ്റി\nഅഞ്ച് വർഷം കഴിഞ്ഞല്ലേ?"', [
 ('A', 'wide', 'അമൽ, പ്രോജക്റ്റിന് എടുത്ത കരാർ ജീവനക്കാരി ഒന്നര വർഷം കഴിഞ്ഞ് പോകുന്നു. ഗ്രാറ്റുവിറ്റി അഞ്ച് വർഷം കഴിഞ്ഞല്ലേ?'),
 ('V', 'V', 'ആതിര, സ്ഥിരം ജീവനക്കാർക്ക് അഞ്ച് വർഷം. ഫിക്സഡ് ടേം, അതായത് നിശ്ചിത കാലത്തേക്കുള്ള കരാർ ജീവനക്കാർക്ക് ഒരു വർഷം മതി.'),
 ('A', 'A', 'അത് എന്ന് മുതൽ?'),
 ('V', 'V', 'ലേബർ കോഡുകൾ വന്ന 2025 നവംബർ 21 മുതൽ. കണക്ക് നേരത്തെ ഒരുക്കി വെക്ക്.'),
 ('A', 'wide', 'കരാർ ചെറുതായാലും അവകാശം ചെറുതല്ല.')],
 'കരാർ ചെറുതായാലും\nഅവകാശം ചെറുതല്ല', CE, theme='tip',
 cap_ml='ഗ്രാറ്റുവിറ്റി: സ്ഥിരം ജീവനക്കാർക്ക് 5 വർഷം തുടർച്ചയായ സേവനം; ഫിക്സഡ് ടേം (നിശ്ചിത കാല കരാർ) ജീവനക്കാർക്ക് 1 വർഷം. നിങ്ങളുടെ ടീമിൽ കരാർ ജീവനക്കാർ ഉണ്ടോ?',
 cap_en='Gratuity: 5 years of continuous service for permanent staff; 1 year for fixed-term (set-period contract) staff. Do you have fixed-term staff?',
 cap_mg='Gratuity: sthiram jeevanakkaarkku 5 varsham thudarchayaaya sevanam; fixed term (nishchitha kaala karaar) jeevanakkaarkku 1 varsham. Ningalude team-il karaar jeevanakkaar undo?')
