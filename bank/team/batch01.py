# team batch 01 (1 Dec): 2 3D reels. Facts only from topics.FACTS_TEAM.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('wxd001', 'hr_policy', 'A', 'office', 'ലീവ് ചോദിച്ചു.\nനിയമം\nഎവിടെ?', [('A', 'wide', 'രാഹുലേ, ഒരു സ്റ്റാഫ് ലീവ് ചോദിച്ചു. മറ്റൊരാൾക്ക് കൊടുത്തത്ര കൊടുക്കണോ എന്ന് തർക്കം.'), ('V', 'V', 'നേഹ, എഴുതിയ HR പോളിസി ഉണ്ടോ?'), ('A', 'A', 'ഇല്ല, ഓരോ തവണയും തീരുമാനിക്കും.'), ('V', 'V', 'അതാണ് പ്രശ്നം. സമയം, ലീവ്, ഹാജർ, പെരുമാറ്റം, ലാപ്ടോപ്പ്, ഡാറ്റ: ഇതൊക്കെ എഴുതി എല്ലാവർക്കും കൊടുക്കൂ.'), ('A', 'wide', 'എല്ലാവർക്കും ഒരേ നിയമം.'), ('V', 'wide', 'തർക്കം കുറയും.')],
 'എല്ലാവർക്കും\nഒരേ നിയമം', topics.CTA_POSH, theme='faq',
 cap_ml='എഴുതിയ HR പോളിസി ഇല്ലെങ്കിൽ ഓരോ ലീവും തർക്കമാകും. സമയം, ലീവ്, ഹാജർ, പെരുമാറ്റം, ലാപ്ടോപ്പ്, ഡാറ്റ: ഇതൊക്കെ എഴുതി എല്ലാവർക്കും കൊടുക്കൂ. നിങ്ങൾക്ക് എഴുതിയ HR പോളിസി ഉണ്ടോ?',
 cap_en='Without written HR policies, every leave request turns into an argument. Write down hours, leave, attendance, conduct, devices and data rules, and give them to everyone. Do you have written HR policies?',
 cap_mg='Ezhuthiya HR policy illenkil oro leave-um tharkkamaakum. Samayam, leave, haajar, perumaattam, laptop, data: ithokke ezhuthi ellaavarkkum kodukku. Ningalkku ezhuthiya HR policy undo?')

duo('wxd002', 'resignation', 'B', 'metro', 'രാജി വെച്ചു.\nലാപ്ടോപ്പ്\nകൂടെ പോയി', [('A', 'wide', 'കിരണേ, രാജി വെച്ച സ്റ്റാഫ് പോയി. ലാപ്ടോപ്പും കസ്റ്റമർ ലിസ്റ്റുള്ള ഇമെയിലും ഇപ്പോഴും അവന്റെ കയ്യിൽ.'), ('V', 'V', 'അഞ്ജലീ, അവസാന ദിവസം ഒന്നും തിരികെ വാങ്ങിയില്ലേ?'), ('A', 'A', 'തിരക്കിൽ മറന്നു.'), ('V', 'V', 'അവസാന ദിവസത്തെ ചെക്ക്ലിസ്റ്റ് വേണം: ലാപ്ടോപ്പ്, ഫയലുകൾ, എല്ലാ അക്കൗണ്ട് പാസ്\u200cവേഡും മാറ്റുക. പിന്നെ റിലീവിംഗ് ലെറ്റർ.'), ('A', 'wide', 'പോകുന്ന ദിവസം തന്നെ.'), ('V', 'wide', 'അതെ.')],
 'അവസാന ദിവസത്തെ\nചെക്ക്ലിസ്റ്റ്', topics.CTA_EXIT, theme='faq',
 cap_ml='സ്റ്റാഫ് പോകുന്ന ദിവസം തന്നെ: ലാപ്ടോപ്പും ഫയലുകളും തിരികെ, എല്ലാ അക്കൗണ്ട് ആക്സസും മാറ്റുക, ബാക്കി ശമ്പളം രണ്ട് പ്രവൃത്തി ദിവസത്തിനകം, റിലീവിംഗ് ലെറ്റർ. നിങ്ങൾക്ക് ഒരു എക്സിറ്റ് ചെക്ക്ലിസ്റ്റ് ഉണ്ടോ?',
 cap_en="On an employee's last day: get the laptop and files back, change every account's access, pay wages due within two working days, and give the relieving letter. Do you have an exit checklist?",
 cap_mg='Staff pokunna divasam thanne: laptop-um file-ukalum thirike, ella account access-um maattuka, baakki shambalam randu pravrthi divasathinakam, relieving letter. Ningalkku oru exit checklist undo?')
