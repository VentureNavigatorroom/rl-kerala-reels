# pay: desk reels (2D, two humans at a desk), hand-written 10 Dec as the first examples of the format. Facts only from topics.FACTS_PAY.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
desk, S, C, T, topics = _h.desk, _h.S, _h.C, _h.T, _h.topics

desk('pyk001', 'ten_staff', 'A', 'പത്താമത്തെ ആളെ എടുത്താൽ\nനിനക്ക് പണിയാകുമോ?', [
  ('W', 'wide', 'സത്യം പറ. ഒരാളെ കൂടി ജോലിക്ക് എടുത്താൽ എന്റെ കട നിയമക്കുരുക്കിൽ പെടുമോ?'),
  ('K', 'react:shock', 'കുരുക്ക് ആ പുതിയ ആളല്ല. നീ ഒന്നും അറിയാതെ ഇരിക്കുന്നതാണ്.'),
  ('W', 'close', 'ഇപ്പോൾ ഒമ്പത് പേരുണ്ട്. പത്താമത്തെ ആൾ അടുത്ത ആഴ്ച വരും.'),
  ('K', 'panel:team', 'പത്തോ അതിൽ കൂടുതലോ ജോലിക്കാരുള്ള സ്ഥാപനത്തിന് ESIC ബാധകമാണ്.'),
  ('K', 'panel:office', 'ഫൈസൽ പത്താമത്തെ ആളെ എടുക്കും മുമ്പേ ESIC രജിസ്ട്രേഷൻ ശരിയാക്കി.'),
  ('W', 'think:docs', 'അപ്പോ എല്ലാ ജോലിക്കാർക്കും ഇത് വേണോ?'),
  ('K', 'panel:certificate', 'മാസം 21,000 വരെ ശമ്പളമുള്ളവരാണ് ESIC പരിധിയിൽ വരുന്നത്.'),
  ('K', 'panel:calendar', 'ഓരോ മാസവും കഴിഞ്ഞ് 15 ദിവസത്തിനുള്ളിൽ വിഹിതം അടയ്ക്കണം.'),
  ('W', 'gag:papers', 'അയ്യോ, ഇനി എന്റെ മേശ മുഴുവൻ കടലാസ് ആകുമല്ലോ!'),
  ('K', 'react:laugh', 'പേടിക്കണ്ട. ഒരിക്കൽ ശരിയാക്കിയാൽ എല്ലാ മാസവും ഒരേ പണിയാണ്.'),
  ('W', 'close', 'എങ്കിൽ പത്താമത്തെ ആൾ വരും മുമ്പ് ഞാൻ ഇത് ചെയ്യും.')],
 'പത്താമത്തെ ആൾക്ക് മുമ്പ്\nESIC നോക്കുക', topics.CTAS['pay'][0], example='ഫൈസൽ', theme='faq', opener='team',
 cap_ml='പത്തോ അതിൽ കൂടുതലോ ജോലിക്കാരുള്ള സ്ഥാപനങ്ങൾക്ക് ESIC ബാധകമാണ്. മാസം 21,000 വരെ ശമ്പളമുള്ളവർ ഇതിൽ വരും; വിഹിതം ഓരോ മാസവും കഴിഞ്ഞ് 15 ദിവസത്തിനുള്ളിൽ അടയ്ക്കണം. നിങ്ങളുടെ സ്ഥാപനത്തിൽ എത്ര പേരുണ്ട്?',
 cap_en='ESIC applies once you have 10 or more employees. Staff earning up to Rs 21,000 a month are covered, and contributions are due within 15 days of the end of each month. How many people work with you?',
 cap_mg='Pathu allenkil athil kooduthal jolikkarulla sthapanangalkku ESIC badhakamanu. Masam 21,000 vare shambalam ullavar ithil varum; vihitham oro masavum kazhinju 15 divasathinullil adaykkanam. Ningalude sthapanathil ethra perundu?')
