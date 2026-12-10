# tm: desk reels (2D, two humans at a desk), hand-written 10 Dec as the first examples of the format. Facts only from topics.FACTS_TM.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
desk, S, C, T, topics = _h.desk, _h.S, _h.C, _h.T, _h.topics

desk('tmk001', 'd2c_brand', 'A', 'നിന്റെ ബ്രാൻഡ് പേര്\nനാളെ വേറെ ആരുടേതാകുമോ?', [
  ('W', 'wide', 'സത്യം പറ. ഞാൻ ഇട്ട ബ്രാൻഡ് പേര് വേറെ ആരെങ്കിലും കൊണ്ടുപോകുമോ?'),
  ('K', 'react:shock', 'അവർ കൊണ്ടുപോകില്ല. നീ തന്നെ വിട്ടുകൊടുക്കും.'),
  ('W', 'close', 'ഞാനോ? എന്റെ കമ്പനി പേര് അംഗീകരിച്ചു കിട്ടിയല്ലോ.'),
  ('K', 'panel:cross', 'കമ്പനി പേര് കിട്ടിയാൽ ബ്രാൻഡിന് സംരക്ഷണം കിട്ടില്ല. അത് രണ്ടും വേറെ കാര്യമാണ്.'),
  ('K', 'panel:brand', 'നിഖിൽ ചെയ്തത് നോക്ക്. ലേബൽ അടിക്കും മുമ്പ് അവൻ ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തു.'),
  ('W', 'think:search', 'അതിന് ഏത് വിഭാഗത്തിലാണ് കൊടുക്കേണ്ടത്?'),
  ('K', 'panel:docs', '45 ക്ലാസ്സുകൾ ഉണ്ട്. നീ കച്ചവടം ചെയ്യുന്ന ക്ലാസ്സുകളിൽ ഫയൽ ചെയ്യണം.'),
  ('K', 'panel:tick', 'ഫയൽ ചെയ്ത ശേഷം TM ചിഹ്നം ഇടാം. ആർ ചിഹ്നം രജിസ്ട്രേഷൻ കഴിഞ്ഞ് മാത്രം.'),
  ('W', 'gag:papers', 'അയ്യോ, ഞാൻ ആയിരം ലേബലിൽ ആർ ചിഹ്നം അടിച്ചുവെച്ചു!'),
  ('K', 'react:laugh', 'പേടിക്കണ്ട. ഇനി ശരിയായി ചെയ്താൽ മതി. ആദ്യം ഫയൽ ചെയ്യ്.'),
  ('W', 'close', 'ശരി. ആദ്യം ഫയലിങ്, പിന്നെ ലേബൽ.')],
 'കമ്പനി പേര് കിട്ടിയാൽ\nബ്രാൻഡ് സുരക്ഷിതമല്ല', topics.CTAS['tm'][0], example='നിഖിൽ', theme='faq', opener='brand',
 cap_ml='കമ്പനി പേര് അംഗീകരിച്ചാൽ ബ്രാൻഡിന് സംരക്ഷണം കിട്ടില്ല. ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്താൽ TM ചിഹ്നം ഇടാം; R ചിഹ്നം രജിസ്ട്രേഷന് ശേഷം മാത്രം. 45 ക്ലാസ്സുകളിൽ നിങ്ങൾ കച്ചവടം ചെയ്യുന്നവയിൽ ഫയൽ ചെയ്യുക. നിങ്ങളുടെ ബ്രാൻഡ് ഫയൽ ചെയ്തോ?',
 cap_en='A company name approval does not protect your brand. After filing a trademark you may use TM; the R symbol only after registration. File in the classes you trade in (there are 45). Have you filed yours?',
 cap_mg='Company peru approve aayal brandinu samrakshanam kittilla. Trademark file cheythal TM chihnam idam; R chihnam registrationu shesham mathram. 45 classukalil ningal kachavadam cheyyunnavayil file cheyyuka. Ningalude brand file cheytho?')
