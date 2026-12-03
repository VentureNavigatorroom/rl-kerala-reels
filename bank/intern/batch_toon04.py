# intern toon series ep 7 (4 Dec, 04:17 refill), SHORT format (4 dialogue lines). Remote internship: confidentiality in the
# letter, files in a shared folder, daily check-in, access back on the last day. Facts only from topics.FACTS_INTERN.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon('ixx07', 'intern_ip', 'B', {'A': 'ലക്ഷ്മി', 'B': 'അമ്മൂമ്മ'}, 'വീട്ടിലെ ലാപ്ടോപ്പിൽ\nക്ലയന്റ് ഫയലുകൾ', [
 ('A', 'അമ്മൂമ്മേ, വീട്ടിലിരുന്ന് ചെയ്യുന്ന ഇന്റേണിന് ക്ലയന്റ് ഫയലുകൾ മെയിലിൽ അയച്ചു.'),
 ('B', 'ലെറ്ററിൽ രഹസ്യസ്വഭാവം എഴുതിയോ? ഫയൽ എവിടെ വെക്കണം, ആർക്ക് അയക്കരുത് എന്ന്?'),
 ('A', 'ഇല്ല. ആഴ്ചയിൽ ഒരു വീഡിയോ കോൾ പോരേ?'),
 ('B', 'ദിവസവും ഒരു ചെറിയ ചെക്ക്-ഇൻ. ഇന്റേൺഷിപ്പ് തീരുമ്പോൾ ആക്സസ് തിരിച്ചെടുക്ക്.')],
 {'title': 'വീട്ടിലിരുന്ന് ഇന്റേൺഷിപ്പ്', 'rows': [('രഹസ്യസ്വഭാവം', 'ലെറ്ററിൽ'), ('ഫയലുകൾ', 'ഒരു ഷെയേർഡ് ഫോൾഡറിൽ'), ('ചെക്ക്-ഇൻ', 'ദിവസവും')], 'total': ('അവസാന ദിവസം', 'ആക്സസ് തിരികെ')},
 ['ഫയൽ കൊടുക്കും മുമ്പ് ലെറ്റർ.', 'ദൂരെയാണെങ്കിലും മെന്റർ ദിവസവും.'], 'സ്ക്രീൻ ദൂരെ,\nഫയൽ സുരക്ഷിതം', topics.CTA_INTERNSHIP,
 mentor='B', series='ലക്ഷ്മിയുടെ ഇന്റേണുകൾ', ep=7, next='ഇന്റേൺ ചോദിച്ച ശുപാർശ കത്ത്', scene='home', theme='faq',
 cap_ml='വീട്ടിലിരുന്ന് ഇന്റേൺഷിപ്പ് ചെയ്യുന്നവർക്ക് ക്ലയന്റ് ഫയലുകൾ കൊടുക്കും മുമ്പ് ഇന്റേൺഷിപ്പ് ലെറ്ററിൽ രഹസ്യസ്വഭാവവും ജോലിയുടെ ഉടമസ്ഥതയും എഴുതുക. ഫയലുകൾ ഒരു ഷെയേർഡ് ഫോൾഡറിൽ, ദിവസവും മെന്ററുമായി ഒരു ചെറിയ ചെക്ക്-ഇൻ, അവസാന ദിവസം ആക്സസ് തിരികെ. ഓൺലൈൻ ഇന്റേൺസുള്ള ഒരാൾക്ക് അയക്കൂ.',
 cap_en='Before you share client files with a remote intern, put confidentiality and ownership of the work in the internship letter. Keep files in one shared folder, do a short daily check-in with the mentor, and take access back on the last day. Send this to someone with remote interns.',
 cap_mg='Veettilirunnu internship cheyyunnavarkku client files kodukkum mumbu internship letter-il rahasyaswabhaavavum joliyude udamasthathayum ezhuthuka. Files oru shared folder-il, divasavum mentor-umaayi oru cheriya check-in, avasaana divasam access thirike. Online interns-ulla oraalkku ayakkoo.')
