# fssai: desk reels (2D, two humans at a desk), hand-written 10 Dec as the first examples of the format. Facts only from topics.FACTS_FSSAI.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
desk, S, C, T, topics = _h.desk, _h.S, _h.C, _h.T, _h.topics

desk('fsk001', 'home_baker', 'A', 'വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിറ്റാൽ\nകേസ് വരുമോ?', [
  ('W', 'wide', 'സത്യം പറ. വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിറ്റതിന് എനിക്ക് കേസ് വരുമോ?'),
  ('K', 'react:mouth', 'കേക്ക് കാരണം വരില്ല. ഒരു നമ്പർ ഇല്ലാത്തത് കാരണം വരാം.'),
  ('W', 'close', 'നമ്പറോ? ഞാൻ ചെറിയ തോതിൽ അല്ലേ വിൽക്കുന്നത്?'),
  ('K', 'panel:bakery', 'അനുവും ഇത് തന്നെ പറഞ്ഞു. പിന്നെ അവൾ FSSAI രജിസ്ട്രേഷൻ എടുത്തു.'),
  ('K', 'panel:certificate', 'വർഷം ഒന്നര കോടി വരെ വിറ്റുവരവുള്ളവർക്ക് സാധാരണ രജിസ്ട്രേഷൻ മതി. വീട്ടിലെ ബേക്കർമാർക്കും.'),
  ('W', 'think:food', 'അപ്പോ ഫുഡ് ഡെലിവറി ആപ്പിൽ ഇടാനോ?'),
  ('K', 'panel:phone', 'ഡെലിവറി ആപ്പുകളും ആ 14 അക്ക നമ്പർ ചോദിക്കും.'),
  ('K', 'panel:docs', 'പാക്ക് ചെയ്ത ഭക്ഷണത്തിന്റെ ലേബലിൽ ആ നമ്പർ അച്ചടിക്കണം.'),
  ('K', 'panel:warning', 'നമ്പർ ഇല്ലാതെ വിറ്റാൽ അഞ്ച് ലക്ഷം വരെ പിഴയും ആറ് മാസം വരെ തടവും കിട്ടാം.'),
  ('W', 'gag:shake', 'ആറ് മാസമോ! ഇനി കേക്കിന്റെ മുകളിൽ പോലും ഞാൻ ആ നമ്പർ എഴുതും!'),
  ('K', 'wide', 'അത്രയൊന്നും വേണ്ട. രജിസ്ട്രേഷൻ എടുത്ത് സമാധാനമായി ബേക്ക് ചെയ്യ്.')],
 'നമ്പർ ആദ്യം,\nകേക്ക് പിന്നെ', topics.CTAS['fssai'][0], example='അനു', theme='faq', opener='bakery',
 cap_ml='വീട്ടിൽ ഉണ്ടാക്കി വിൽക്കുന്ന കേക്കിനും FSSAI വേണം. വർഷം ഒന്നര കോടി വരെ വിറ്റുവരവുള്ളവർക്ക് സാധാരണ രജിസ്ട്രേഷൻ മതി; 14 അക്ക നമ്പർ ലേബലിൽ അച്ചടിക്കണം. ഡെലിവറി ആപ്പുകളും ഈ നമ്പർ ചോദിക്കും. നിങ്ങൾക്ക് ഈ നമ്പർ ഉണ്ടോ?',
 cap_en='Home bakers need FSSAI too. Up to Rs 1.5 crore turnover a year, basic registration is enough; the 14-digit number must be printed on the label, and delivery apps ask for it. Do you have yours?',
 cap_mg='Veettil undakki vilkkunna cakeinum FSSAI venam. Varsham onnara kodi vare turnover ullavarkku basic registration mathi; 14 akka number labelil achadikkanam. Delivery appukalum ee number chodikkum. Ningalkku ee number undo?')
