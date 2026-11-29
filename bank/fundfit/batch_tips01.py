# fundfit tips 01 (28 Nov night), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_FUNDFIT, CTA_WORKINGCAP = topics.CTA_FUNDFIT, topics.CTA_WORKINGCAP

duo('fft001', 'profitable_shop', 'B', 'metro', 'ലോണോ\nഇൻവെസ്റ്ററോ:\n3 ചോദ്യം', [('A', 'wide', 'കിരണേ, ലോൺ വേണോ ഇൻവെസ്റ്റർ വേണോ എന്ന് എങ്ങനെ തീരുമാനിക്കും?'), ('V', 'V', 'അഞ്ജലീ, ഒന്ന്: ബിസിനസ് ഇപ്പോൾ ലാഭത്തിലാണോ, തിരിച്ചടയ്ക്കാൻ പറ്റുമോ?'), ('A', 'A', 'രണ്ട്?'), ('V', 'V', 'പല മടങ്ങ് വളരാൻ പറ്റുന്ന ബിസിനസാണോ? ഇൻവെസ്റ്റർ നോക്കുന്നത് അതാണ്.'), ('A', 'wide', 'മൂന്ന്: ലാഭത്തിന്റെ പങ്ക് എന്നും കൊടുക്കാൻ തയ്യാറാണോ?'), ('V', 'wide', 'മൂന്ന് ചോദ്യം, ശരിയായ പണം.')],
 'മൂന്ന് ചോദ്യം,\nശരിയായ പണം', CTA_FUNDFIT, theme='tip',
 cap_ml='ലോണോ ഇൻവെസ്റ്ററോ എന്ന് തീരുമാനിക്കാൻ 3 ചോദ്യം: ബിസിനസ് ലാഭത്തിലാണോ, തിരിച്ചടയ്ക്കാൻ പറ്റുമോ; പല മടങ്ങ് വളരാൻ പറ്റുമോ; ലാഭത്തിന്റെ പങ്ക് എന്നും കൊടുക്കാൻ തയ്യാറാണോ. നിങ്ങളുടെ ഉത്തരം എന്താണ്?',
 cap_en='Three questions for loan or investor: is the business profitable enough to repay, can it grow many times over (what investors look for), and are you ready to give a share of profit for good? What are your answers?',
 cap_mg='Loan-o investor-o ennu theerumaanikkaan 3 chodyam: business laabhathilaano, thiricchadaykkaan pattumo; pala madangu valaraan pattumo; laabhathinte panku ennum kodukkaan thayyaaraano. Ningalude utharam enthaanu?')

