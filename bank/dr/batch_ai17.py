# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd118', 'raising_first', 'B', 'rooftop', 'ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂമിൽ\nഎന്തൊക്കെ വേണം?', [('A', 'wide', 'ശ്യാമേ, ആദ്യമായി ഫണ്ടിംഗ് ചോദിക്കുമ്പോൾ ഡാറ്റ റൂം വേണം.'), ('V', 'V', 'ആര്യേ, എന്തൊക്കെ രേഖകളാണ് ഇതിൽ പ്രധാനമായി വെക്കേണ്ടത്?'), ('A', 'A', 'എംഒഎ, പ്രൊജക്ഷൻ, ക്യാപ് ടേബിൾ എന്നിവ നിർബന്ധമാണ്.'), ('V', 'wide', 'പിച്ച് ഡെക്കും ഒപ്പം വെക്കാൻ മറക്കരുത്.')],
 'ആദ്യ ഫണ്ടിംഗിന്\nഈ രേഖകൾ നിർബന്ധം.', topics.CTAS['dr'][0], theme='new',
 cap_ml='ആദ്യ ഫണ്ടിംഗിനായി ഡാറ്റ റൂമിൽ എന്തൊക്കെ രേഖകൾ വെക്കണം? കൃത്യമായ വിവരങ്ങൾ ചേർക്കുക. ഈ വീഡിയോ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='What documents to keep in a data room for first funding? Add accurate details. Send this video to a friend.',
 cap_mg='Adhya funding aayi data roomil enthandokke rekakal vekkanam? Krithyamaaya vivarangal cherakku.')

duo('drd120', 'selling_business', 'B', 'metro', 'ബിസിനസ് വിൽക്കാൻ നോക്കുമ്പോൾ ഡാറ്റ\nറൂം വേണം', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ ഒരു ഓഹരി വിൽക്കാൻ തീരുമാനിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, വാങ്ങുന്നയാൾ ആദ്യം പരിശോധിക്കുന്നത് എന്താണ്?'), ('A', 'A', 'കമ്പനിയുടെ ഓഹരി രേഖകളും ടാക്സ് ഫയലിംഗും.'), ('V', 'wide', 'എല്ലാ കംപ്ലയൻസ് രേഖകളും കൃത്യമായിരിക്കണം.')],
 'ബിസിനസ് കൈമാറാൻ\nരേഖകൾ കൃത്യമാക്കുക.', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ബിസിനസ് വിൽക്കുമ്പോൾ ഡാറ്റ റൂം എങ്ങനെ സഹായിക്കും? എല്ലാ രേഖകളും ഒപ്പമുണ്ടെന്ന് ഉറപ്പാക്കുക. ഈ വീഡിയോ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How does a data room help when selling a business? Ensure all documents are ready. Send this video to a friend.',
 cap_mg='Business vilkkumbol data room engane sahajikkum? Ella rekakalum oppamundennu urappakku.')
