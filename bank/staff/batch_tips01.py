# staff tips 01 (28 Nov night), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_STAFF, CTA_OFFERLETTER = topics.CTA_STAFF, topics.CTA_OFFERLETTER

duo('sat001', 'first_hire', 'B', 'metro', 'അപ്പോയിന്റ്മെന്റ്\nലെറ്റർ: 7\nകാര്യം', [('A', 'wide', 'കിരണേ, ആദ്യ ജീവനക്കാരനെ എടുക്കുന്നു. അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ എന്തൊക്കെ?'), ('V', 'V', 'അഞ്ജലീ, റോൾ, ശമ്പളം, ജോലി സമയവും ലീവും, പ്രൊബേഷൻ.'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'രണ്ട് പക്ഷത്തിനും നോട്ടീസ് പീരിയഡ്, രഹസ്യസ്വഭാവം, IP കമ്പനിക്ക്.'), ('A', 'wide', 'പോകുമ്പോൾ ലാപ്ടോപ്പും ഡാറ്റയും തിരികെ. ലേബർ കോഡ് പ്രകാരം ലെറ്റർ നിർബന്ധമാണ്.'), ('V', 'wide', 'ഏഴ് കാര്യം, ഒരു ലെറ്റർ.')],
 'ഏഴ് കാര്യം,\nഒരു ലെറ്റർ', CTA_STAFF, theme='tip',
 cap_ml='അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ 7 കാര്യം: റോൾ, ശമ്പളം, സമയവും ലീവും, പ്രൊബേഷൻ, നോട്ടീസ് പീരിയഡ്, രഹസ്യസ്വഭാവം, IP കമ്പനിക്ക്. ലേബർ കോഡ് പ്രകാരം ലെറ്റർ നിർബന്ധം. നിങ്ങളുടെ സ്റ്റാഫിന് ലെറ്റർ ഉണ്ടോ?',
 cap_en='Seven things in every appointment letter: role, pay, hours and leave, probation, notice period, confidentiality and IP for the company. Appointment letters are required under the Labour Codes. Do your staff have one?',
 cap_mg='Appointment letter-il 7 kaaryam: role, shambalam, samayavum leave-um, probation, notice period, confidentiality, IP company-kku. Labour Code prakaaram letter nirbandham. Ningalude staff-inu letter undo?')

