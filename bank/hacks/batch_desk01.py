# hacks: desk reels (2D, two humans at a desk), hand-written 10 Dec as the first examples of the format. Facts only from topics.FACTS_HACKS.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
desk, S, C, T, topics = _h.desk, _h.S, _h.C, _h.T, _h.topics

desk('hkk001', 'proprietor', 'A', 'ആളുകൾ ചോദിക്കുന്നു,\nആരും വാങ്ങുന്നില്ലേ?', [
  ('W', 'wide', 'സത്യം പറ. എന്റെ ബിസിനസ് പൊളിയാൻ പോവുകയാണോ? ചോദിക്കുന്നവർ ആരും വാങ്ങുന്നില്ല.'),
  ('K', 'react:mouth', 'പൊളിയുന്നില്ല. നീ മറുപടി അയക്കാൻ എടുക്കുന്ന സമയമാണ് കച്ചവടം കളയുന്നത്.'),
  ('W', 'close', 'ഞാൻ രാത്രി എല്ലാവർക്കും ഒന്നിച്ച് മറുപടി അയക്കും. അതിൽ എന്താ കുഴപ്പം?'),
  ('K', 'panel:split', 'ദിവ്യ ആദ്യം അങ്ങനെയായിരുന്നു. പിന്നെ ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി കൊടുത്തു തുടങ്ങി.'),
  ('K', 'panel:growth', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം: ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി കൊടുത്തവർക്ക് ഏകദേശം ഏഴ് മടങ്ങ് സാധ്യത.'),
  ('W', 'think:clock', 'ഒരു മണിക്കൂറോ? ഞാൻ ഉറങ്ങുമ്പോഴോ?'),
  ('K', 'panel:calendar', 'ഒരു ദിവസം കഴിഞ്ഞ് മറുപടി കൊടുക്കുന്നവരെക്കാൾ അറുപത് മടങ്ങിലധികം.'),
  ('K', 'panel:chat', 'ചെറിയ ഒരു മറുപടി മതി. കിട്ടി, ഇപ്പോൾ നോക്കാം എന്ന് മാത്രം.'),
  ('W', 'gag:shake', 'അപ്പോ എന്റെ രാത്രി മറുപടി കാരണമാണോ ഇത്രയും ആളുകൾ പോയത്!'),
  ('K', 'react:laugh', 'പോട്ടെ. നാളെ മുതൽ ആദ്യം മറുപടി, പിന്നെ ചായ.'),
  ('W', 'close', 'ശരി, ഇനി ഫോൺ എന്റെ അടുത്ത് തന്നെ.')],
 'വേഗത്തിലുള്ള മറുപടി\nആണ് ആദ്യ വിൽപ്പന', topics.CTAS['hacks'][0], example='ദിവ്യ', theme='new', opener='chat',
 cap_ml='ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം (2011, 12.5 ലക്ഷം ലീഡുകൾ): ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി കൊടുത്ത സ്ഥാപനങ്ങൾക്ക് ഏകദേശം ഏഴ് മടങ്ങ് സാധ്യത; 24 മണിക്കൂർ കാത്തിരുന്നവരെക്കാൾ അറുപത് മടങ്ങിലധികം. നിങ്ങൾ എത്ര വേഗം മറുപടി കൊടുക്കും?',
 cap_en='Harvard Business Review study (2011, 1.25 million leads): firms that replied within an hour were nearly 7 times as likely to qualify the lead, and over 60 times as likely as those that waited 24 hours. How fast do you reply?',
 cap_mg='Harvard Business Review padanam (2011, 12.5 laksham leadukal): oru manikkoorinullil marupadi koduthavarkku ekadesham ezhu madangu sadhyatha; 24 manikkoor kaathirunnavarekkal arupathu madangiladhikam. Ningal ethra vegam marupadi kodukkum?')
