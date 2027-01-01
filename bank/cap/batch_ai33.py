# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd270', 'pre_round', 'B', 'office', 'ആര്ക്ക് എത്ര ഓഹരി എന്ന് രജിസ്റ്ററിൽ\nഇല്ലേ?', [('A', 'wide', 'രാഹുലേ, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് കൃത്യമായി സൂക്ഷിക്കണം.'), ('V', 'V', 'നേഹ, അത് കമ്പനിയുടെ ഒഫിഷ്യൽ ഓഹരി ഉടമകളുടെ ലിസ്റ്റ് ആണ്.'), ('A', 'A', 'ക്യാപ് ടേബിൾ ഇതിനോട് ഒത്തുപോകണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായാൽ ആശയക്കുഴപ്പം ഒഴിവാക്കാം.')],
 'രേഖകൾ കൃത്യമാക്കുക\nവിശ്വാസ്യത നിലനിർത്തുക', topics.CTAS['cap'][1], theme='crm',
 cap_ml='കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ക്യാപ് ടേബിളും ഒത്തുപോകണം. ഇത് എങ്ങനെ പരിശോധിക്കാം എന്ന് അറിയാമോ? വിശദമായി അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='The register of members and the cap table must match. Do you know how to check this? Comment to know in detail.',
 cap_mg='Kampaniyude register of members-um cap table-um ottupokanam. Ithu engane parisodhikkam ennu ariyamo? Vivaram ariyan comment cheyyu.')

duo('ctd271', 'messy_shares', 'B', 'home', 'വാക്കുകൊടുത്ത ഓഹരികൾ രേഖകളിൽ ഇല്ലേ?', [('A', 'wide', 'അരുണേ, ആദ്യകാല സഹായികൾക്ക് വാക്കാൽ ഓഹരികൾ നൽകിയോ?'), ('V', 'V', 'സ്നേഹേ, അത് രേഖകളിൽ ഇല്ലെങ്കിൽ പ്രശ്നമാകും.'), ('A', 'A', 'എഴുതി തയ്യാറാക്കി അപ്പൂവൽ എടുക്കണം.'), ('V', 'wide', 'വ്യക്തത ഇല്ലെങ്കിൽ പിന്നീട് ബുദ്ധിമുട്ടാകും.')],
 'വാക്കുകൾ പോരാ\nരേഖകൾ വേണം', topics.CTAS['cap'][0], theme='faq',
 cap_ml='ആദ്യകാല സഹായികൾക്ക് നൽകിയ വാഗ്ദാനങ്ങൾ രേഖകളിൽ വരുത്തേണ്ടത് എങ്ങനെയെന്ന് നോക്കൂ. ക്യാപ് ടേബിൾ വ്യക്തതയ്ക്ക് ഇത് ചെയ്യുക.',
 cap_en='See how to record promises made to early helpers in documents. Do this for cap table clarity.',
 cap_mg='Aadhyakaala sahayikalukku nalkiya vagdanamkal rekakhalkil varuthendathu enganeyennu nokku. Cap table vyakthathakkithu cheyyu.')
