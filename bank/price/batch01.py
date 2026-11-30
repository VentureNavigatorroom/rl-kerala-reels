# price batch 01 (30 Nov): 3 3D reels. Facts only from topics.FACTS_PRICE; percentages only, never a rupee price, never our fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('pzd001', 'service_pricing', 'A', 'office', 'മണിക്കൂറിന്\nചാർജ് ചെയ്താൽ\nനഷ്ടമോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ ഡിസൈൻ സർവീസിന് മണിക്കൂർ കണക്കിലാണ് ചാർജ്. വേഗം ചെയ്താൽ കുറവ് കിട്ടും.'), ('V', 'V', 'നേഹ, ക്ലയന്റിന് കിട്ടുന്ന ഫലത്തിന് എന്ത് മൂല്യം ഉണ്ട്?'), ('A', 'A', 'ഒരു നല്ല ലോഗോ അവരുടെ ബ്രാൻഡിന്റെ മുഖമാണ്.'), ('V', 'V', 'അപ്പോൾ ഫലം നോക്കി വിലയിടാം. പ്രോജക്റ്റിന് ഒരു വില, എന്തൊക്കെ ഉൾപ്പെടും എന്ന് വ്യക്തമായി.'), ('A', 'wide', 'സമയമല്ല, ഫലമാണ് വിൽക്കുന്നത്.'), ('V', 'wide', 'അതെ.')],
 'സമയമല്ല,\nഫലം', topics.CTA_PRICING, theme='faq',
 cap_ml='സർവീസിന് മണിക്കൂർ കണക്കിൽ മാത്രം ചാർജ് ചെയ്താൽ വേഗത്തിൽ ചെയ്യുന്നവർക്ക് നഷ്ടം. ക്ലയന്റിന് കിട്ടുന്ന ഫലത്തിന്റെ മൂല്യം നോക്കി പ്രോജക്റ്റിന് വിലയിടാം, എന്തൊക്കെ ഉൾപ്പെടും എന്ന് വ്യക്തമാക്കി. നിങ്ങൾ എങ്ങനെയാണ് ചാർജ് ചെയ്യുന്നത്?',
 cap_en="Charging only by the hour punishes you for working fast. You can price the project by the value of the result to the client, with a clear list of what's included. How do you charge now?",
 cap_mg='Service-inu manikkoor kanakkil maathram charge cheythaal vegathil cheyyunnavarkku nashtam. Client-inu kittunna phalathinte moolyam nokki project-inu vilayidaam, enthokke ulppedum ennu vyakthamaakki. Ningal engane charge cheyyunnu?')

duo('pzd002', 'discount_trap', 'B', 'metro', 'എല്ലാ ആഴ്ചയും\nഡിസ്കൗണ്ട്.\nലാഭം കാണാനില്ല', [('A', 'wide', 'കിരണേ, എല്ലാ ആഴ്ചയും 20% ഡിസ്കൗണ്ട് ഇട്ടു. വിൽപ്പന കൂടി, പക്ഷേ ലാഭം ഇല്ല.'), ('V', 'V', 'അഞ്ജലീ, നിന്റെ മാർജിൻ എത്ര ശതമാനമാണ്?'), ('A', 'A', 'ഏകദേശം 25%.'), ('V', 'V', 'എങ്കിൽ 20% ഡിസ്കൗണ്ട് കഴിഞ്ഞ് ചെലവുകൾ കൂടി വന്നാൽ നഷ്ടം. എപ്പോഴും ഡിസ്കൗണ്ട് ആയാൽ ആളുകൾ സാധാരണ വിലയ്ക്ക് വാങ്ങില്ല.'), ('A', 'wide', 'ഡിസ്കൗണ്ട് മാർജിനേക്കാൾ കുറവ്, ഇടയ്ക്ക് മാത്രം.'), ('V', 'wide', 'കണക്ക് നോക്കി.')],
 'ഡിസ്കൗണ്ട്\nകണക്ക് നോക്കി', topics.CTA_MARGIN, theme='faq',
 cap_ml='ഡിസ്കൗണ്ട് മാർജിനിൽ നിന്നാണ് പോകുന്നത്. 25% മാർജിനിൽ 20% ഡിസ്കൗണ്ട് കൊടുത്താൽ ചെലവുകൾ കൂടി വരുമ്പോൾ നഷ്ടം. എപ്പോഴും ഡിസ്കൗണ്ട് ആയാൽ ആളുകൾ സാധാരണ വിലയ്ക്ക് വാങ്ങാതാകും. നിങ്ങളുടെ മാർജിൻ എത്രയാണ്?',
 cap_en="A discount comes out of your margin. A 20% discount on a 25% margin can mean a loss once other costs come in, and constant discounts teach people not to pay the normal price. What's your margin?",
 cap_mg='Discount margin-il ninnaanu pokunnathu. 25% margin-il 20% discount koduthaal chelavukal koodi varumpol nashtam. Eppozhum discount aayaal aalukal saadhaarana vilaykku vaangaathaakum. Ningalude margin ethrayaanu?')

duo('pzd003', 'new_product_price', 'A', 'office', 'GST ഉൾപ്പെടെയോ\nഅല്ലാതെയോ?', [('A', 'wide', 'രാഹുലേ, ഒരു കമ്പനി ക്ലയന്റ് പറഞ്ഞു: നിങ്ങളുടെ വിലയിൽ GST ഉണ്ടോ എന്ന് പറഞ്ഞില്ല.'), ('V', 'V', 'നേഹ, നീ GST രജിസ്റ്റർ ചെയ്തതാണോ?'), ('A', 'A', 'അതെ.'), ('V', 'V', 'എങ്കിൽ ക്വോട്ടിൽ വ്യക്തമാക്കണം: GST ഉൾപ്പെടെയോ, അതോ GST അധികമോ. അല്ലെങ്കിൽ ഇൻവോയ്സ് ചെയ്യുമ്പോൾ തർക്കം.'), ('A', 'wide', 'ഇൻവോയ്സിൽ GST വേറെ കാണിക്കണം.'), ('V', 'wide', 'വ്യക്തമായ ക്വോട്ട്.')],
 'GST ഉണ്ടോ ഇല്ലയോ,\nവ്യക്തമാക്കൂ', topics.CTA_PRICING, theme='faq',
 cap_ml='ക്വോട്ട് ചെയ്യുമ്പോൾ വിലയിൽ GST ഉൾപ്പെടുമോ അതോ അധികമാണോ എന്ന് വ്യക്തമായി പറയൂ. GST രജിസ്ട്രേഷൻ ഉള്ളവരുടെ ഇൻവോയ്സിൽ GST വേറെ കാണിക്കണം. അല്ലെങ്കിൽ ഇൻവോയ്സ് ചെയ്യുമ്പോൾ തർക്കമാകും. നിങ്ങളുടെ ക്വോട്ടിൽ ഇത് ഉണ്ടോ?',
 cap_en="When you quote, say clearly whether the price includes GST or GST is extra. A GST-registered business's invoice must show the GST separately; otherwise it turns into a dispute at billing. Does your quote say this?",
 cap_mg='Quote cheyyumpol vilayil GST ulppedumo atho adhikamaano ennu vyakthamaayi parayu. GST registration ullavarude invoice-il GST vere kaanikkanam. Allenkil invoice cheyyumpol tharkkamaakum. Ningalude quote-il ithu undo?')
