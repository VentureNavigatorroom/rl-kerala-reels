# hire tips 01 (1 Dec, 08:17 slot): tip reels as duo3d scenes, theme="tip". Facts only from topics.FACTS_HIRE.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CH, CI = topics.CTA_HIRING, topics.CTA_INTERVIEW

# tip: score sheet, same questions for everyone
duo('hxt001', 'hiring_mistake', 'A', 'office', 'മൂന്ന് പേരെ കണ്ടു.\nആരാ നല്ലത്?\nഓർമ്മയില്ല', [
 ('V', 'V', 'നേഹ, മൂന്ന് ഇന്റർവ്യൂ കഴിഞ്ഞു. ആരാ നല്ലത് എന്ന് ഇപ്പോൾ ഓർമ്മയില്ല.'),
 ('A', 'A', 'രാഹുലേ, ഒരു സ്കോർ ഷീറ്റ് വെക്ക്. എല്ലാവരോടും ഒരേ അഞ്ച് ചോദ്യം, ഓരോന്നിനും മാർക്ക്.'),
 ('V', 'V', 'ഓരോ ഇന്റർവ്യൂ കഴിഞ്ഞ ഉടനെ എഴുതണോ?'),
 ('A', 'A', 'അതെ, അപ്പോൾ തന്നെ. പിന്നെ ഷീറ്റ് നോക്കി തീരുമാനിക്ക്, തോന്നൽ നോക്കിയല്ല.'),
 ('V', 'wide', 'ഒരേ ചോദ്യം, ഒരേ അളവ്.')],
 'ഒരേ ചോദ്യം,\nഒരേ അളവ്', CI, theme='tip',
 cap_ml='ഇന്റർവ്യൂവിൽ എല്ലാവരോടും ഒരേ ചോദ്യങ്ങൾ ചോദിക്കൂ, ഓരോ ഉത്തരത്തിനും അപ്പോൾ തന്നെ മാർക്ക് ഇടൂ. തോന്നലല്ല, ഷീറ്റ് നോക്കി തീരുമാനിക്കൂ. നിങ്ങൾ സ്കോർ ഷീറ്റ് ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en='Ask every candidate the same questions and score each answer right after the interview. Decide from the sheet, not a feeling. Do you use a score sheet?',
 cap_mg='Interview-il ellaavarodum ore chodyangal chodikku, oro utharathinum appol thanne mark idu. Thonnalalla, sheet nokki theerumaanikku. Ningal score sheet upayogikkaarundo?')

# tip: a short job task
duo('hxt002', 'tech_hire', 'B', 'library', 'ഒരാഴ്ചത്തെ\nടെസ്റ്റ് ടാസ്ക്\nഫ്രീ ആയി', [
 ('A', 'wide', 'അനൂപേ, ഡെവലപ്പർമാർക്ക് ഒരാഴ്ചത്തെ പ്രോജക്റ്റ് ടെസ്റ്റ് ആയി കൊടുത്താലോ?'),
 ('V', 'V', 'ഗ്രീഷ്മേ, അത് കൂടുതലാ. ജോലിയോട് ചേർന്ന ചെറിയ ടാസ്ക് മതി, ഒന്നോ രണ്ടോ മണിക്കൂർ.'),
 ('A', 'A', 'അത് മതിയോ?'),
 ('V', 'V', 'മതി. നമ്മുടെ യഥാർത്ഥ പ്രോജക്റ്റിന്റെ പണി ടെസ്റ്റ് എന്ന പേരിൽ ചെയ്യിക്കരുത്.'),
 ('A', 'wide', 'ചെറുത്, ജോലിയോട് ചേർന്നത്.')],
 'ചെറിയ ടാസ്ക്,\nശരിയായ ടെസ്റ്റ്', CI, theme='tip',
 cap_ml='ഇന്റർവ്യൂ ടാസ്ക് ചെറുതും ജോലിയോട് ചേർന്നതുമാകണം. നിങ്ങളുടെ യഥാർത്ഥ പ്രോജക്റ്റിന്റെ പണി ടെസ്റ്റ് എന്ന പേരിൽ സൗജന്യമായി ചെയ്യിക്കരുത്. നിങ്ങളുടെ ടെസ്റ്റ് ടാസ്ക് എത്ര നേരം?',
 cap_en="Keep the interview task short and close to the real job. Don't get real project work done for free under the name of a test. How long is your test task?",
 cap_mg='Interview task cheruthum joliyodu chernnathum aakanam. Ningalude yathaartha project-inte pani test enna peril saujanyamaayi cheyyikkaruthu. Ningalude test task ethra neram?')

# tip: written role before the job post
duo('hxt003', 'first_employee', 'A', 'rooftop', 'എല്ലാം അറിയുന്ന\nഒരാളെ വേണം\nഎന്ന് പോസ്റ്റ്', [
 ('V', 'V', 'ആര്യേ, ജോബ് പോസ്റ്റിൽ എല്ലാം അറിയുന്ന ഒരാളെ വേണം എന്ന് എഴുതി. ആരും ചേരുന്നില്ല.'),
 ('A', 'A', 'ശ്യാമേ, ആദ്യം ആറ് കാര്യം എഴുത്: ജോലികൾ, കഴിവുകൾ, സമയം, സ്ഥലം, ശമ്പള പരിധി, ആർക്ക് റിപ്പോർട്ട്.'),
 ('V', 'V', 'ശമ്പള പരിധിയും പോസ്റ്റിൽ വേണോ?'),
 ('A', 'A', 'നമുക്ക് ഉള്ളിൽ ഒരു പരിധി വേണം. വ്യക്തമായ പോസ്റ്റിന് ശരിയായ ആളുകൾ വരും.'),
 ('V', 'wide', 'വ്യക്തമായി ചോദിച്ചാൽ വ്യക്തമായ ഉത്തരം.')],
 'ആറ് കാര്യം\nആദ്യം എഴുതൂ', CH, theme='tip',
 cap_ml='ജോബ് പോസ്റ്റിന് മുമ്പ് റോൾ എഴുതൂ: ജോലികൾ, കഴിവുകൾ, സമയം, സ്ഥലം, ശമ്പള പരിധി, ആർക്ക് റിപ്പോർട്ട് ചെയ്യണം. വ്യക്തമായ റോളിന് ശരിയായ ആളുകൾ വരും. നിങ്ങളുടെ അടുത്ത റോൾ ഏതാണ്?',
 cap_en='Before the job post, write the role: tasks, skills, hours, place, pay band and who they report to. A clear role brings the right people. What role are you hiring for next?',
 cap_mg='Job post-inu mumbu role ezhuthu: jolikal, kazhivukal, samayam, sthalam, shambala paridhi, aarkku report cheyyanam. Vyakthamaaya role-inu shariyaaya aalukal varum. Ningalude adutha role ethaanu?')

# tip: Shops Act registration when you hire (link kl)
duo('hxt004', 'shop_staff', 'B', 'metro', 'സ്റ്റാഫിനെ എടുത്തു.\nകടയുടെ\nരജിസ്ട്രേഷൻ?', [
 ('A', 'wide', 'കിരണേ, ആദ്യ സ്റ്റാഫിനെ എടുത്തു. ലെറ്റർ കൊടുത്തു. ഇനി ഒന്നും വേണ്ടല്ലോ?'),
 ('V', 'V', 'അഞ്ജലീ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ ഉണ്ടോ? കടയും ഓഫീസും ജോലി സമയവും ലീവും നോക്കുന്ന സംസ്ഥാന നിയമം.'),
 ('A', 'A', 'അത് ഞാൻ നോക്കിയില്ല.'),
 ('V', 'V', 'ആളെ എടുക്കുമ്പോൾ അതും ചെക്ക് ചെയ്യ്. പിന്നെ ഹാജരും ശമ്പളവും എഴുതി വെക്ക്.'),
 ('A', 'wide', 'ആളെ എടുക്കുമ്പോൾ കടലാസും ശരിയാക്കാം.')],
 'ആളെ എടുക്കുമ്പോൾ\nകടലാസും', CH, theme='tip',
 cap_ml='ആദ്യ സ്റ്റാഫിനെ എടുക്കുമ്പോൾ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ (കടകളും ഓഫീസുകളും ജോലി സമയവും നോക്കുന്ന സംസ്ഥാന നിയമം) ഉണ്ടോ എന്ന് നോക്കൂ. ഹാജരും ശമ്പളവും എഴുതി വെക്കൂ. നിങ്ങൾ രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടോ?',
 cap_en="When you hire your first staff, check your Shops Act registration (the state law for shops, offices and working hours), and keep attendance and pay records. Are you registered?",
 cap_mg='Aadya staff-ine edukkumpol Shops Act registration (kadakalum officukalum joli samayavum nokkunna samsthaana niyamam) undo ennu nokku. Haajarum shambalavum ezhuthi vekku. Ningal register cheythittundo?')
