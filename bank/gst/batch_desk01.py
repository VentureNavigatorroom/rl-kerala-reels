# gst: desk reels (2D, two humans at a desk), hand-written 10 Dec as the first examples of the format. Facts only from topics.FACTS_GST.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
desk, S, C, T, topics = _h.desk, _h.S, _h.C, _h.T, _h.topics

desk('gk001', 'online_seller', 'A', 'GST ഇല്ലാതെ ഓൺലൈനിൽ വിറ്റാൽ\nകട പൂട്ടേണ്ടി വരുമോ?', [
  ('W', 'wide', 'സത്യം പറ. GST കാരണം എന്റെ ഓൺലൈൻ കച്ചവടം പൂട്ടേണ്ടി വരുമോ?'),
  ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നിയമം അറിയാതെ വിറ്റാൽ നീ തന്നെ അത് പൂട്ടും.'),
  ('W', 'close', 'ഞാനോ? ഞാൻ കേരളത്തിനുള്ളിൽ മാത്രമാണ് വിൽക്കുന്നത്.'),
  ('K', 'panel:split', 'രാഹുലിനെ നോക്ക്. അവനും ആദ്യം ഇതേ പേടിയായിരുന്നു.'),
  ('K', 'panel:laptop', 'കേരളത്തിൽ മാത്രം വിൽക്കുന്ന, പരിധിക്ക് താഴെയുള്ളവർക്ക് PAN വെച്ചുള്ള എൻറോൾമെന്റ് നമ്പർ മതിയാകും.'),
  ('K', 'close', 'പക്ഷേ ആ പ്ലാറ്റ്ഫോം അത് സ്വീകരിക്കണം എന്ന് മാത്രം.'),
  ('W', 'think:delivery', 'അപ്പോ പുറം സംസ്ഥാനത്ത് നിന്ന് ഒരു ഓർഡർ വന്നാലോ?'),
  ('K', 'panel:cross', 'മറ്റ് സംസ്ഥാനത്തേക്ക് സാധനം അയച്ചാൽ ആദ്യ വിൽപ്പനയ്ക്ക് തന്നെ GST വേണം.'),
  ('K', 'panel:growth', 'സാധനങ്ങളുടെ വർഷ വിറ്റുവരവ് 40 ലക്ഷം കടന്നാലും GST എടുക്കണം.'),
  ('W', 'gag:papers', 'അയ്യോ, ഇത്രയും നിയമങ്ങളോ! എന്റെ തല കറങ്ങുന്നു.'),
  ('K', 'wide', 'പേടിക്കണ്ട. എവിടേക്ക് വിൽക്കുന്നു എന്ന് ആദ്യം നോക്ക്.'),
  ('W', 'close', 'ശരി! ഇന്ന് തന്നെ എന്റെ ഓർഡറുകൾ നോക്കട്ടെ.')],
 'എവിടേക്ക് വിൽക്കുന്നു\nഎന്നതാണ് ആദ്യ ചോദ്യം', topics.CTAS['gst'][0], example='രാഹുൽ', theme='faq', opener='phone',
 cap_ml='ഓൺലൈനിൽ വിൽക്കുന്ന എല്ലാവർക്കും ആദ്യ ദിവസം തന്നെ GST വേണോ? കേരളത്തിൽ മാത്രം വിൽക്കുന്ന, പരിധിക്ക് താഴെയുള്ളവർക്ക് പ്ലാറ്റ്ഫോം സ്വീകരിച്ചാൽ PAN വെച്ചുള്ള എൻറോൾമെന്റ് നമ്പർ മതി. മറ്റ് സംസ്ഥാനത്തേക്ക് സാധനം അയച്ചാൽ ആദ്യ വിൽപ്പനയ്ക്ക് തന്നെ GST വേണം. നിങ്ങൾ എവിടേക്കാണ് വിൽക്കുന്നത്?',
 cap_en='Does every online seller need GST from day one? A seller below the limit who sells only within Kerala can use a PAN-based enrolment number if the marketplace supports it. Ship goods to another state and GST is needed from the first sale. Where do you sell?',
 cap_mg='Online vilkkunna ellavarkkum aadya divasam thanne GST veno? Keralathil mathram vilkkunna, paridhikku thazheyullavarkku platform sweekarichal PAN vechulla enrolment number mathi. Mattu samsthanathekku sadhanam ayachal aadya vilpanakku thanne GST venam. Ningal evidekkanu vilkkunnathu?')
