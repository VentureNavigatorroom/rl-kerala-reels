# inc tips 01 (28 Nov night), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_INCUBATION, CTA_SCHEME = topics.CTA_INCUBATION, topics.CTA_SCHEME

duo('ibt001', 'grant_hunt', 'B', 'metro', 'സ്റ്റാർട്ടപ്പ് ഫണ്ട്:\nഗ്രാന്റോ ലോണോ\nഇക്വിറ്റിയോ?', [('A', 'wide', 'കിരണേ, എല്ലാ സ്റ്റാർട്ടപ്പ് ഫണ്ടും ഗ്രാന്റ് ആണോ?'), ('V', 'V', 'അഞ്ജലീ, അല്ല. മൂന്ന് തരം. ഗ്രാന്റ്, ലോൺ, ഇക്വിറ്റി.'), ('A', 'A', 'വ്യത്യാസം?'), ('V', 'V', 'ഗ്രാന്റ് നിബന്ധനകളോടെ. ലോൺ തിരിച്ചടയ്ക്കണം. ഇക്വിറ്റി എന്നാൽ ഷെയർ കൊടുക്കണം.'), ('A', 'wide', 'അപേക്ഷിക്കും മുമ്പ് ഏത് തരം, ഇപ്പോൾ തുറന്നിട്ടുണ്ടോ എന്ന് ഔദ്യോഗിക പേജിൽ നോക്കുക.'), ('V', 'wide', 'പേര് അല്ല, തരം നോക്കുക.')],
 'പേര് അല്ല,\nതരം നോക്കുക', CTA_SCHEME, theme='tip',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഫണ്ട് മൂന്ന് തരം: നിബന്ധനകളുള്ള ഗ്രാന്റ്, തിരിച്ചടയ്ക്കേണ്ട ലോൺ, ഷെയർ കൊടുക്കേണ്ട ഇക്വിറ്റി. അപേക്ഷിക്കും മുമ്പ് തരവും സ്കീം ഇപ്പോൾ തുറന്നിട്ടുണ്ടോ എന്നും ഔദ്യോഗിക പേജിൽ നോക്കൂ. നിങ്ങൾ ഏതാണ് നോക്കുന്നത്?',
 cap_en='Startup money comes in three kinds: grants with conditions, loans you repay, and equity where you give shares. Before applying, check which kind it is and whether the scheme is open on the official page. Which are you looking at?',
 cap_mg='Startup fund moonnu tharam: nibandhanakalulla grant, thiricchadaykkenda loan, share kodukkenda equity. Apekshikkum mumpu tharavum scheme ippol thurannittundo ennum official page-il nokku. Ningal ethaanu nokkunnathu?')

