# team tips 01 (1 Dec, 08:17 slot): tip reels as duo3d scenes, theme="tip". Facts only from topics.FACTS_TEAM.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CP, CE = topics.CTA_POSH, topics.CTA_EXIT

# tip: who sits on the Internal Committee
duo('wxt001', 'posh_ten', 'A', 'classroom', 'കമ്മിറ്റിയിൽ\nഉടമയും\nഭാര്യയും മാത്രം', [
 ('V', 'V', 'നിമ്മീ, പോഷ് കമ്മിറ്റി ഉണ്ടാക്കി. ഞാനും ഭാര്യയും. മതിയോ?'),
 ('A', 'A', 'ആദർശേ, പോരാ. ഒരു മുതിർന്ന സ്ത്രീ ജീവനക്കാരി നയിക്കണം, പുറത്തുനിന്ന് ഒരു അംഗവും വേണം.'),
 ('V', 'V', 'എന്തിനാ പുറത്തുള്ള ആൾ?'),
 ('A', 'A', 'പരാതി പറയുന്നവർക്ക് ഭയമില്ലാതെ വരാൻ. കമ്മിറ്റി ആരെന്ന് എല്ലാവർക്കും കാണുന്നിടത്ത് എഴുതി വെക്ക്.'),
 ('V', 'wide', 'വിശ്വാസമുള്ള കമ്മിറ്റി വേണം.')],
 'വിശ്വാസമുള്ള\nകമ്മിറ്റി', CP, theme='tip',
 cap_ml='പോഷ് ഇന്റേണൽ കമ്മിറ്റി ഒരു മുതിർന്ന സ്ത്രീ ജീവനക്കാരി നയിക്കണം, പുറത്തുനിന്ന് ഒരു അംഗവും വേണം. കമ്മിറ്റി അംഗങ്ങൾ ആരെന്ന് എല്ലാവരും കാണുന്നിടത്ത് എഴുതി വെക്കൂ. നിങ്ങളുടെ ടീമിന് കമ്മിറ്റി അറിയാമോ?',
 cap_en="A POSH Internal Committee must be led by a senior woman employee and include one external member. Display who the members are where everyone can see. Does your team know theirs?",
 cap_mg='POSH Internal Committee oru muthirnna sthree jeevanakkaari nayikkanam, purathu ninnu oru angavum venam. Committee angangal aarennu ellaavarum kaanunnidathu ezhuthi vekku. Ningalude team-inu committee ariyaamo?')

# tip: the fine for not forming it
duo('wxt002', 'posh_ten', 'B', 'office', 'പരാതി വന്നില്ല.\nഅതുകൊണ്ട്\nകമ്മിറ്റി വേണ്ട?', [
 ('A', 'wide', 'രാഹുലേ, പന്ത്രണ്ട് പേരുണ്ട്. ഇതുവരെ ഒരു പരാതിയും ഇല്ല. കമ്മിറ്റി എന്തിനാ?'),
 ('V', 'V', 'നേഹ, പരാതി വന്നിട്ടല്ല ഉണ്ടാക്കേണ്ടത്. പത്തോ കൂടുതലോ ആയാൽ കമ്മിറ്റി നിർബന്ധം.'),
 ('A', 'A', 'ഇല്ലെങ്കിലോ?'),
 ('V', 'V', 'അമ്പതിനായിരം രൂപ വരെ പിഴ. അതിനേക്കാൾ വലുത്, പരാതി പറയാൻ ഒരിടം ഇല്ലാത്തത്.'),
 ('A', 'wide', 'പരാതിക്ക് മുമ്പേ ഒരുങ്ങാം.')],
 'പരാതിക്ക്\nമുമ്പേ ഒരുങ്ങൂ', CP, theme='tip',
 cap_ml='പരാതി വന്നിട്ടല്ല പോഷ് കമ്മിറ്റി ഉണ്ടാക്കേണ്ടത്. പത്തോ കൂടുതലോ ജീവനക്കാർ (ഇന്റേൺ, പാർട്ട് ടൈം ഉൾപ്പെടെ) ആയാൽ ഇന്റേണൽ കമ്മിറ്റി നിർബന്ധം; ഇല്ലെങ്കിൽ 50,000 രൂപ വരെ പിഴ. നിങ്ങൾ കമ്മിറ്റി ഉണ്ടാക്കിയോ?',
 cap_en="Don't wait for a complaint to form the POSH committee. With 10 or more employees (interns and part-time included) an Internal Committee is mandatory; not forming it can mean a fine of up to Rs 50,000. Have you formed yours?",
 cap_mg='Paraathi vannittalla POSH committee undaakkendathu. Patho kooduthalo jeevanakkaar (intern, part time ulppede) aayaal Internal Committee nirbandham; illenkil 50,000 roopa vare pizha. Ningalude committee roopeekarichcho?')

# tip: written warnings
duo('wxt003', 'warning_process', 'A', 'library', 'മൂന്ന് തവണ\nപറഞ്ഞു.\nതെളിവ് ഇല്ല', [
 ('V', 'V', 'ഗ്രീഷ്മേ, സ്ഥിരം വൈകി വരുന്ന ആളോട് മൂന്ന് തവണ പറഞ്ഞു. എല്ലാം വാക്കാൽ.'),
 ('A', 'A', 'അനൂപേ, ഓരോ തവണയും ഒരു ചെറിയ ഇമെയിൽ: തീയതി, എന്ത് പ്രശ്നം, എന്ത് മാറണം.'),
 ('V', 'V', 'അത് കുറച്ച് കടുപ്പമല്ലേ?'),
 ('A', 'A', 'ശാന്തമായി എഴുതിയാൽ മതി. അവരുടെ മറുപടിയും സൂക്ഷിക്ക്. പിന്നീട് തർക്കം വന്നാൽ അതാണ് രേഖ.'),
 ('V', 'wide', 'പറഞ്ഞതും എഴുതി വെക്കാം.')],
 'പറഞ്ഞതും\nഎഴുതി വെക്കൂ', CE, theme='tip',
 cap_ml='വാണിംഗ് വാക്കാൽ മാത്രം കൊടുക്കരുത്. ഓരോ തവണയും ഒരു ചെറിയ എഴുത്ത്: തീയതി, പ്രശ്നം, എന്ത് മാറണം. മറുപടിയും സൂക്ഷിക്കൂ. നിങ്ങൾ വാണിംഗുകൾ എങ്ങനെ രേഖപ്പെടുത്തുന്നു?',
 cap_en="Don't give warnings by word of mouth only. Each time, a short written note: date, issue, what must change, and keep their reply. How do you record warnings?",
 cap_mg='Warning vaakkaal maathram kodukkaruthu. Oro thavanayum oru cheriya ezhuthu: theeyathi, prashnam, enthu maaranam. Marupadiyum sookshikku. Ningal warnings engane rekhappeduthunnu?')

# tip: last-day access checklist
duo('wxt004', 'final_settlement', 'B', 'cafe', 'പോയ സ്റ്റാഫ്\nഇപ്പോഴും\nഗ്രൂപ്പിൽ', [
 ('A', 'wide', 'റോഷനേ, രണ്ട് മാസം മുമ്പ് പോയ ആൾക്ക് ഇപ്പോഴും കസ്റ്റമർ ഗ്രൂപ്പും ഡ്രൈവും കാണാം.'),
 ('V', 'V', 'ആൽവിനേ, അവസാന ദിവസം ഒരു ചെക്ക്ലിസ്റ്റ് വേണം: ലാപ്ടോപ്പ്, ഫോൺ, താക്കോൽ.'),
 ('A', 'A', 'അക്കൗണ്ടുകളോ?'),
 ('V', 'V', 'ഇമെയിൽ, ഡ്രൈവ്, സോഷ്യൽ പേജുകൾ, ഗ്രൂപ്പുകൾ: എല്ലാം അന്ന് തന്നെ മാറ്റ്. പാസ്‌വേഡുകളും.'),
 ('A', 'wide', 'അവസാന ദിവസം, അവസാന ലോഗിൻ.')],
 'അവസാന ദിവസം,\nഅവസാന ലോഗിൻ', CE, theme='tip',
 cap_ml='സ്റ്റാഫ് പോകുന്ന ദിവസം: ലാപ്ടോപ്പ്, ഫോൺ, താക്കോൽ തിരികെ വാങ്ങൂ; ഇമെയിൽ, ഡ്രൈവ്, സോഷ്യൽ പേജുകൾ, ഗ്രൂപ്പുകൾ എന്നിവയുടെ ആക്സസ് അന്ന് തന്നെ മാറ്റൂ. നിങ്ങളുടെ എക്സിറ്റ് ചെക്ക്ലിസ്റ്റിൽ എന്തൊക്കെ?',
 cap_en="On an employee's last day, recover the laptop, phone and keys, and remove access to email, drives, social pages and groups that same day. What is on your exit checklist?",
 cap_mg='Staff pokunna divasam: laptop, phone, thaakkol thirike vaangu; email, drive, social pages, groups ennivayude access annu thanne maattu. Ningalude exit checklist-il enthokke?')
