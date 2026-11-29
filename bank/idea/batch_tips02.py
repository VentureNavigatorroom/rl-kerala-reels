# idea tips 02 (30 Nov, 04:17 slot), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_VALIDATE, CTA_IDEA = topics.CTA_VALIDATE, topics.CTA_IDEA

duo('ivt004', 'build_first', 'A', 'library', 'ഒരു നിഷ്:\n3 ചോദ്യം', [('A', 'wide', 'അനൂപേ, എല്ലാവർക്കും വേണ്ടി ഉണ്ടാക്കിയാൽ എന്താ കുഴപ്പം?'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാവരോടും സംസാരിക്കാൻ പറ്റില്ല. ഒരു നിഷ്, അതായത് ഒരു ചെറിയ കൂട്ടം. മൂന്ന് ചോദ്യം.'), ('A', 'A', 'എന്തൊക്കെ?'), ('V', 'V', 'ആര്, ഏത് പ്രശ്നം, അവരെ എവിടെ കണ്ടെത്തും. മൂന്നിനും ഒരു വരിയിൽ ഉത്തരം വേണം.'), ('A', 'wide', 'കൊച്ചിയിലെ ഹോം ബേക്കർമാർ, പാക്കിംഗ്, ഇൻസ്റ്റഗ്രാം.'), ('V', 'wide', 'ചെറുതായി തുടങ്ങിയാൽ വ്യക്തമായി കാണും.')],
 'ചെറുതായി തുടങ്ങിയാൽ\nവ്യക്തമായി കാണും', CTA_VALIDATE, theme='tip',
 cap_ml='നിഷ് എന്നാൽ ഒരു ചെറിയ, വ്യക്തമായ കസ്റ്റമർ കൂട്ടം. 3 ചോദ്യം: ആര്, ഏത് പ്രശ്നം, അവരെ എവിടെ കണ്ടെത്തും. ഓരോന്നിനും ഒരു വരിയിൽ ഉത്തരം എഴുതുക. നിങ്ങളുടെ നിഷ് ഏതാണ്?',
 cap_en='A niche is one small, clear group of customers. Three questions: who, which problem, and where you find them. Answer each in one line. What is your niche?',
 cap_mg='Niche ennaal oru cheriya, vyakthamaaya customer koottam. 3 chodyam: aaru, ethu prashnam, avare evide kandetthum. Oronninum oru variyil uttharam ezhuthuka. Ningalude niche ethaanu?')

duo('ivt005', 'career_switch', 'B', 'metro', 'വരുമാനമില്ലാത്ത\nവാല്യുവേഷൻ:\n3 അടിസ്ഥാനം', [('A', 'wide', 'കിരണേ, വരുമാനം ഇല്ലാതെ എങ്ങനെയാണ് വാല്യുവേഷൻ?'), ('V', 'V', 'അഞ്ജലീ, മൂന്ന് കാര്യങ്ങൾ നോക്കും. ഒന്ന്, പ്രൊജക്ഷൻ.'), ('A', 'A', 'രണ്ടും മൂന്നും?'), ('V', 'V', 'മാർക്കറ്റ് എത്ര വലുതാണ്, ബിസിനസ് മോഡൽ എങ്ങനെ പണം ഉണ്ടാക്കും. മൂന്നിനും തെളിവ് വേണം.'), ('A', 'wide', 'അപ്പോൾ ആദ്യ ഓർഡറുകൾ തന്നെ നല്ല തെളിവ്.'), ('V', 'wide', 'സ്വപ്നമല്ല, തെളിവ്.')],
 'സ്വപ്നമല്ല,\nതെളിവ്', CTA_IDEA, theme='tip',
 cap_ml='വരുമാനമില്ലാത്ത ഘട്ടത്തിൽ വാല്യുവേഷൻ 3 അടിസ്ഥാനത്തിലാണ്: പ്രൊജക്ഷൻ, മാർക്കറ്റ്, ബിസിനസ് മോഡൽ. ആദ്യ ഓർഡറുകൾ പോലുള്ള തെളിവുകൾ മൂന്നിനെയും ബലപ്പെടുത്തും. നിങ്ങൾക്ക് ഏത് തെളിവുണ്ട്?',
 cap_en='Before revenue, a valuation rests on three things: projections, the market and the business model. Evidence such as first orders makes all three stronger. What evidence do you have?',
 cap_mg='Varumaanamillaattha ghattatthil valuation 3 adisthaanatthilaanu: projection, market, business model. Aadya orderukal polulla thelivukal moonnineyum balappedutthum. Ningalkku ethu thelivundu?')
