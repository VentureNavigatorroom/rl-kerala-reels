# jobsafe batch 02 (2 Dec, 00:17 slot): 4 3D reels (3 employer / HR side, 1 job-seeker side). Facts only from topics.FACTS_JOBSAFE. No company names, no blame.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

# employer: appointment letter for every employee
duo('jsd003', 'employer_fix', 'A', 'office', '8 സ്റ്റാഫ്.\nഒരാൾക്കും\nലെറ്റർ ഇല്ല', [
 ('V', 'V', 'ശ്രുതീ, എന്റെ ബേക്കറിയിൽ എട്ട് പേരുണ്ട്. എല്ലാം വാക്കാലാണ്, ലെറ്റർ ഒന്നും കൊടുത്തിട്ടില്ല.'),
 ('A', 'A', 'അരുണേ, പുതിയ ലേബർ കോഡ് പ്രകാരം ഓരോ ജീവനക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കണം.'),
 ('V', 'V', 'അതിൽ എന്തൊക്കെ എഴുതണം?'),
 ('A', 'A', 'റോൾ, ശമ്പളവും അതിന്റെ പിരിവും, ജോലി സമയം, പ്രൊബേഷൻ, നോട്ടീസ്. തർക്കം വന്നാൽ രണ്ട് പേർക്കും അതാണ് രേഖ.'),
 ('V', 'wide', 'ഈ മാസം തന്നെ എല്ലാവർക്കും കൊടുക്കാം.'),
 ('A', 'wide', 'വാക്ക് മറക്കും, കടലാസ് മറക്കില്ല.')],
 'വാക്ക് മറക്കും,\nകടലാസ് മറക്കില്ല', topics.CTA_OFFERCHECK, theme='faq',
 cap_ml='ലേബർ കോഡ് പ്രകാരം ഓരോ ജീവനക്കാരനും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം: റോൾ, ശമ്പളവും പിരിവും, ജോലി സമയം, പ്രൊബേഷൻ, നോട്ടീസ്. തർക്കം വന്നാൽ തൊഴിലുടമയ്ക്കും ജീവനക്കാരനും അതാണ് രേഖ. നിങ്ങളുടെ സ്റ്റാഫിന് ലെറ്റർ ഉണ്ടോ?',
 cap_en='Under the Labour Codes every employee must get an appointment letter: role, pay and its split, hours, probation and notice. If a dispute comes up, it is the record for both employer and employee. Do all your staff have one?',
 cap_mg='Labour code prakaaram oro jeevanakkaaranum appointment letter nalkanam: role, shambalavum pirivum, joli samayam, probation, notice. Tharkkam vannaal thozhiludamaykkum jeevanakkaaranum athaanu rekha. Ningalude staff-nu letter undo?')

# employer: final wages within two working days
duo('jsd004', 'employer_fix', 'B', 'metro', 'സ്റ്റാഫ് രാജി വെച്ചു.\nശമ്പളം\nഅടുത്ത മാസം?', [
 ('A', 'wide', 'വിനോദേ, ഒരു സ്റ്റാഫ് ഇന്നലെ പോയി. ബാക്കി ശമ്പളം അടുത്ത മാസത്തെ ശമ്പള ദിവസം കൊടുക്കാം എന്ന് വിചാരിച്ചു.'),
 ('V', 'V', 'മീരേ, കോഡ് ഓൺ വേജസ് പ്രകാരം ജോലി വിട്ടാൽ ബാക്കി ശമ്പളം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം കൊടുക്കണം.'),
 ('A', 'A', 'രണ്ട് ദിവസത്തിനകം? അത് അറിഞ്ഞില്ല.'),
 ('V', 'V', 'വൈകിയാൽ തർക്കവും പരാതിയും വരാം. അവസാന ദിവസം തന്നെ കണക്ക് റെഡിയാക്കി വെക്ക്.'),
 ('A', 'wide', 'നല്ല രീതിയിൽ പിരിഞ്ഞാൽ നല്ല പേരും.'),
 ('V', 'wide', 'പോയവരും നിങ്ങളെ പറ്റി സംസാരിക്കും.')],
 'നല്ല പിരിയൽ,\nനല്ല പേര്', topics.CTA_PFCHECK, theme='faq',
 cap_ml='കോഡ് ഓൺ വേജസ് പ്രകാരം ജീവനക്കാരൻ ജോലി വിട്ടാൽ ബാക്കി ശമ്പളം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം നൽകണം; അടുത്ത ശമ്പള ദിവസം വരെ കാത്തിരിക്കരുത്. അവസാന ദിവസം തന്നെ കണക്ക് തയ്യാറാക്കുക. നിങ്ങൾ ഇത് എങ്ങനെയാണ് ചെയ്യുന്നത്?',
 cap_en="Under the Code on Wages, dues must be paid within two working days after an employee leaves, not on the next payday. Get the final settlement ready on the last day. How do you handle exits today?",
 cap_mg='Code on Wages prakaaram jeevanakkaaran joli vittaal baakki shambalam randu pravruthi divasathinakam nalkanam; aduttha shambala divasam vare kaathirikkaruth. Avasaana divasam thanne kanakku thayyaaraakkuka. Ningal ithu enganeyaanu cheyyunnath?')

# employer: original certificates
duo('jsd005', 'employer_fix', 'A', 'library', 'ഒറിജിനൽ\nസർട്ടിഫിക്കറ്റ്\nഓഫീസിൽ വെക്കാം?', [
 ('V', 'V', 'ദിവ്യേ, പുതിയ സ്റ്റാഫ് പെട്ടെന്ന് പോകാതിരിക്കാൻ ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് വാങ്ങി വെച്ചാലോ?'),
 ('A', 'A', 'സുരേഷേ, രസീത് ഇല്ലാതെ ഒറിജിനൽ വാങ്ങി വെക്കുന്നത് ജോലി അന്വേഷകർ ഒരു റെഡ് ഫ്ലാഗ് ആയി കാണുന്നു.'),
 ('V', 'V', 'അപ്പോൾ എന്ത് ചെയ്യും?'),
 ('A', 'A', 'നോക്കി പരിശോധിച്ച് തിരിച്ചു കൊടുക്ക്, കോപ്പി വെക്ക്. നിൽക്കാൻ കാരണം കൊടുക്ക്: നല്ല ലെറ്റർ, കൃത്യ ശമ്പളം, പഠിക്കാൻ അവസരം.'),
 ('V', 'wide', 'പിടിച്ചു വെക്കലല്ല, നിൽക്കാൻ തോന്നിക്കൽ.'),
 ('A', 'wide', 'അതാണ് ശരിയായ റിട്ടൻഷൻ.')],
 'പിടിച്ചു വെക്കലല്ല,\nനിൽക്കാൻ തോന്നിക്കൽ', topics.CTA_OFFERCHECK, theme='faq',
 cap_ml='ഒറിജിനൽ സർട്ടിഫിക്കറ്റ് രസീത് ഇല്ലാതെ വാങ്ങി വെക്കുന്നത് ജോലി അന്വേഷകർ റെഡ് ഫ്ലാഗ് ആയി കാണുന്നു. പരിശോധിച്ച് തിരിച്ചു നൽകി കോപ്പി സൂക്ഷിക്കുക. നല്ല ലെറ്ററും കൃത്യ ശമ്പളവുമാണ് സ്റ്റാഫിനെ നിർത്തുന്നത്. നിങ്ങളുടെ രീതി എന്താണ്?',
 cap_en="Keeping original certificates without a written receipt is a red flag for job seekers. Check them, return them and keep copies. A clear letter and pay on time keep staff better than held documents. What do you do?",
 cap_mg='Original certificate raseethu illaathe vaangi vekkunnathu joli anweshakar red flag aayi kaanunnu. Parishodhichu thirichu nalki copy sookshikkuka. Nalla letter-um kruthya shambalavum aanu staff-ne nirtthunnath. Ningalude reethi enthaanu?')

# job seeker: same-day pressure
duo('jsd006', 'job_seeker', 'B', 'beach', 'ഇന്ന് വൈകിട്ട്\nഒപ്പിട്ടില്ലെങ്കിൽ\nഓഫർ പോകും', [
 ('A', 'wide', 'അഖിലേ, ഇന്ന് വൈകിട്ടിനകം ഒപ്പിട്ടില്ലെങ്കിൽ ഓഫർ പോകും എന്ന് പറഞ്ഞു. കോപ്പി പോലും തന്നില്ല.'),
 ('V', 'V', 'ലക്ഷ്മീ, ഒരു ദിവസം ചോദിക്ക്. നല്ല തൊഴിലുടമ വായിക്കാൻ സമയം തരും.'),
 ('A', 'A', 'എന്താണ് നോക്കേണ്ടത്?'),
 ('V', 'V', 'കമ്പനിയുടെ വിവരം ഉറപ്പാക്ക്, ശമ്പള പിരിവ്, നോട്ടീസ്, ബോണ്ട്. കോപ്പി കയ്യിൽ വേണം.'),
 ('A', 'wide', 'തിരക്ക് കൂടിയാൽ ഞാൻ പതുക്കെ.'),
 ('V', 'wide', 'അതാണ് മിടുക്ക്.')],
 'തിരക്ക് കൂടിയാൽ\nപതുക്കെ', topics.CTA_OFFERCHECK, theme='faq',
 cap_ml='ഇന്ന് തന്നെ ഒപ്പിടണം എന്ന തിരക്ക് ഒരു സൂചനയാണ്. വായിക്കാൻ ഒരു ദിവസം ചോദിക്കുക, കോപ്പി വാങ്ങുക, കമ്പനി വിവരവും ശമ്പള പിരിവും നോട്ടീസും ബോണ്ടും നോക്കുക. നിങ്ങൾ സമയം ചോദിക്കാറുണ്ടോ?',
 cap_en='Pressure to sign the same day is a warning sign. Ask for a day to read, keep a copy, and check the company details, pay split, notice and any bond. Do you ask for time?',
 cap_mg='Innu thanne oppidanam enna thirakku oru soochanayaanu. Vaayikkaan oru divasam chodikkuka, copy vaanguka, company vivaravum shambala pirivum notice-um bond-um nokkuka. Ningal samayam chodikkaarundo?')
