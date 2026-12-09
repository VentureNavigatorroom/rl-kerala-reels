# fssai: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd076', 'packaged_food', 'B', 'metro', 'പാക്കറ്റ് ഫുഡ് ലേബലിൽ\nഈ ഒരു കാര്യം\nഉണ്ടോന്ന് നോക്കിയോ?', [('A', 'wide', 'കിരണേ, ഈ അച്ചാർ പാക്കറ്റിൽ ബ്രാൻഡ് ഉടമയുടെ അഡ്രസ്സ് മാത്രമേ ഉള്ളൂ.'), ('V', 'V', 'അഞ്ജലീ, അത് പോരേ? വേറെ എന്തെങ്കിലും വേണോ?'), ('A', 'A', 'ഇത് ഉണ്ടാക്കിയ യൂണിറ്റിന്റെ FSSAI നമ്പറും കൂടി ഇതിൽ വേണം.'), ('V', 'wide', 'രണ്ട് പേരുടെയും നമ്പർ ലേബലിൽ വരണമെന്ന് ചുരുക്കം.')],
 'ബ്രാൻഡ് ഉടമയും യൂണിറ്റും\nവേറെയാണെങ്കിൽ ശ്രദ്ധിക്കുക', topics.CTAS['fssai'][1], theme='new',
 cap_ml='നിങ്ങളുടെ പാക്കറ്റ് ഫുഡ് ലേബലിൽ ബ്രാൻഡ് ഉടമയുടെ വിവരങ്ങൾ മാത്രം പോരാ. അത് നിർമ്മിച്ച യൂണിറ്റിന്റെ FSSAI നമ്പറും കൂടി ചേർക്കേണ്ടതുണ്ട്. നിയമപരമായ ഈ മാറ്റങ്ങൾ ശ്രദ്ധിച്ചോ?',
 cap_en='Your food label needs more than just the brand name. If someone else manufactures for you, their FSSAI number must also be on the pack. Have you checked your labels lately?',
 cap_mg='Ningalude packet food label-il brand owner-ude details mathram pora. Athu undakkiya unit-inte FSSAI number koodi venam. Ee kaaryam sradhichirunno?')

duo('fsd079', 'cafe_owner', 'A', 'office', 'ഓരോ ബ്രാഞ്ചിനും\nവേറെ വേറെ FSSAI\nഎടുക്കേണ്ടി വരുമോ?', [('A', 'wide', 'രാഹുലേ, ഞാൻ രണ്ടാമതൊരു കഫേ കൂടി തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്നു.'), ('V', 'V', 'നേഹ, ഓരോ പുതിയ സ്ഥലത്തിനും പ്രത്യേകം രജിസ്ട്രേഷൻ എടുക്കണം.'), ('A', 'A', 'പഴയ നമ്പറിൽ തന്നെ ഇത് ചെയ്യാൻ പറ്റില്ലേ?'), ('V', 'wide', 'ഇല്ല, ഒരു അഡ്രസ്സിൽ ഒരു ലൈസൻസ് എന്ന രീതിയിലാണ് FoSCoS നിയമം.')],
 'ഒരു അഡ്രസ്സിന്\nഒരു ലൈസൻസ് മാത്രം', topics.CTAS['fssai'][0], theme='new',
 cap_ml='നിങ്ങൾ പുതിയൊരു ഔട്ട്ലെറ്റ് തുടങ്ങുകയാണെങ്കിൽ അതിനായി പ്രത്യേകം FSSAI രജിസ്ട്രേഷൻ എടുക്കണം. ഒരു ലൈസൻസ് കൊണ്ട് ഒന്നിലധികം സ്ഥലങ്ങളിൽ ബിസിനസ് ചെയ്യാൻ കഴിയില്ല. ഇത് ശ്രദ്ധിച്ചോ?',
 cap_en='Opening a second outlet? You need a separate FSSAI registration for each premises. One license cannot be used for multiple locations as per FoSCoS rules. Are you expanding?',
 cap_mg='Puthiya outlet thudangumbol prathyekam FSSAI registration venam. Oru license pala sthalangalil upayogikkan pattilla. Expansion plan undo?')

duo('fsd082', 'cloud_kitchen', 'B', 'beach', 'ഓൺലൈൻ വഴി\nമാത്രം വിൽപ്പനയാണോ?\nഇത് ശ്രദ്ധിക്കൂ', [('A', 'wide', 'നിഖിലേ, ഞാൻ സ്വന്തം വെബ്സൈറ്റിലൂടെയാണ് പലഹാരങ്ങൾ വിൽക്കുന്നത്.'), ('V', 'V', 'ദിവ്യേ, എങ്കിൽ നിങ്ങൾ ഇ-കൊമേഴ്സ് കാറ്റഗറിയിൽ FSSAI എടുക്കണം.'), ('A', 'A', 'സാധാരണ രജിസ്ട്രേഷൻ പോരേ ഇതിന്?'), ('V', 'wide', 'പോരാ, ഓൺലൈൻ ലിസ്റ്റിംഗിന് ഇ-കൊമേഴ്സ് ലൈസൻസ് നിർബന്ധമാണ്.')],
 'ഓൺലൈൻ ബിസിനസ്സിന്\nഇ-കൊമേഴ്സ് ലൈസൻസ് വേണം', topics.CTAS['fssai'][1], theme='new',
 cap_ml='നിങ്ങളുടെ സ്വന്തം വെബ്സൈറ്റ് വഴിയാണ് ഭക്ഷണം വിൽക്കുന്നതെങ്കിൽ FSSAI-ൽ ഇ-കൊമേഴ്സ് കാറ്റഗറി കൂടി ഉൾപ്പെടുത്തണം. ഓൺലൈൻ പ്ലാറ്റ്\u200cഫോമുകൾക്ക് ഇത് നിർബന്ധമാണ്. ഈ വിവരം അറിഞ്ഞിരുന്നോ?',
 cap_en='Selling food through your own website? You need to be registered under the e-commerce category in FSSAI. Listing platforms require this compliance. Is your online kitchen ready?',
 cap_mg='Sowntham website vazhi food vilkkunnenkil e-commerce category-il FSSAI venam. Online business thudangunnavar ithu sradhikkuka. Send this to a friend starting an online food store.')
