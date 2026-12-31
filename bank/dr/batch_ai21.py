# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd137', 'investor_asked', 'B', 'library', 'ഇൻവെസ്റ്റർ ആവശ്യപ്പെട്ട രേഖകൾ\nഫോൾഡറിൽ ഇല്ലെങ്കിൽ?', [('A', 'wide', 'അനൂപേ, ഡാറ്റ റൂം ലിങ്ക് അയച്ചപ്പോൾ ഇൻവെസ്റ്റർ ഒരു കാര്യം ചൂണ്ടിക്കാണിച്ചു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പ്രധാനപ്പെട്ട ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റ് അതിൽ കാണുന്നില്ലെന്ന്.'), ('A', 'A', 'പെൻഡിങ് ഫയലുകളും തെറ്റായ ക്യാപ് ടേബിളും വലിയ പ്രശ്നമാകും.'), ('V', 'wide', 'നൽകും മുൻപ് എല്ലാ രേഖകളും കൃത്യമാണെന്ന് ഉറപ്പാക്കുക.')],
 'രേഖകൾ കൃത്യം\nഇൻവെസ്റ്റർ സേഫ്', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ഡാറ്റ റൂമിൽ രേഖകൾ വിട്ടുപോയാൽ അത് ഇൻവെസ്റ്റർമാരിൽ സംശയമുണ്ടാക്കും. എല്ലാ ഫയലുകളും കൃത്യമായി സൂക്ഷിക്കുക.',
 cap_en='Missing documents in your data room raise red flags for investors. Keep everything updated.',
 cap_mg='Data roomil rekhaikal vittupoyal athu investorsil samshayamundakkum. Ella filesum krithyamayi sookshikkuka.')

duo('drd142', 'raising_first', 'B', 'home', 'ആദ്യ ഫണ്ടിംഗിനായി ഡാറ്റ റൂം\nഈ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'അരുണേ, പുതിയതായി സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന സുഹൃത്തുക്കൾ പലപ്പോഴും വിഷമിക്കാറുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഇൻവെസ്റ്റർമാർക്കായി ഡാറ്റ റൂം എങ്ങനെ തയാറാക്കുമെന്ന് അറിയാതെ.'), ('A', 'A', 'ആവശ്യമായ എല്ലാ ഫോൾഡറുകളും കൃത്യമായി ക്രമീകരിക്കാൻ ഇത് സഹായിക്കും.'), ('V', 'wide', 'ഈ വിവരം ഫണ്ടിംഗ് തേടുന്ന സുഹൃത്തുക്കൾക്ക് പങ്കുവെക്കൂ.')],
 'ഫണ്ടിംഗ് തേടുന്ന\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['dr'][0], theme='new',
 cap_ml='പുതിയതായി ഫണ്ടിംഗ് തേടുന്ന നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to your friend who is preparing for their first funding round.',
 cap_mg='Puthiyayi funding theyunna ningalude suhruthukalkku ee reel ayachu kodukku.')

