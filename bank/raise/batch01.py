# raise batch 01 (28 Nov night): seed 3D reels. Facts only from topics.FACTS_RAISE. No prices, no promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PRESEED, CTA_RAISE = topics.CTA_PRESEED, topics.CTA_RAISE

duo('rzd001', 'preseed_mvp', 'A', 'office', 'ഡെക്കിൽ ഒരു തുക.\nകോളിൽ വേറെ\nതുക', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്ററോട് ഇപ്പോൾ ചെറിയ തുക മതി എന്ന് പറഞ്ഞു. പക്ഷേ ഡെക്കിൽ മൂന്നിരട്ടി എഴുതിയിട്ടുണ്ട്.'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്റർ ഏതാണ് വിശ്വസിക്കേണ്ടത്?'), ('A', 'A', 'ഘട്ടം ഘട്ടമായാണ് വേണ്ടത്.'), ('V', 'V', 'എങ്കിൽ ഡെക്കിൽ തന്നെ കാണിക്കണം: ആദ്യ ഘട്ടം എത്ര, ഏത് മൈൽസ്റ്റോണിന്, പിന്നെ അടുത്തത്.'), ('A', 'wide', 'ഡെക്കിലും പ്രൊജക്ഷനിലും സംസാരത്തിലും ഒരേ തുക.'), ('V', 'wide', 'ഒരു കഥ, ഒരു തുക.')],
 'ഒരു കഥ,\nഒരു തുക', CTA_RAISE, theme='crm',
 cap_ml='ഡെക്കിലും കോളിലും വേറെ തുക പറഞ്ഞാൽ ഇൻവെസ്റ്റർക്ക് സംശയമാകും. ഘട്ടം ഘട്ടമായി റെയ്സ് ചെയ്യുന്നുണ്ടെങ്കിൽ ഓരോ ഘട്ടവും അതിന്റെ മൈൽസ്റ്റോണും ഡെക്കിൽ തന്നെ കാണിക്കൂ. നിങ്ങളുടെ ഡെക്കിലെ തുകയും പറയുന്ന തുകയും ഒന്നാണോ?',
 cap_en='He told the investor he needed a smaller amount now, but the deck asked for three times that. If you raise in stages, show each stage and the milestone it reaches in the deck itself, and keep one figure everywhere. Do your deck and your pitch say the same number?',
 cap_mg='Deck-ilum call-ilum vere thuka paranjaal investor-kku samshayamaakum. Ghattam ghattamaayi raise cheyyunnundenkil oro ghattavum athinte milestone-um deck-il thanne kaanikku. Ningalude deck-ile thukayum parayunna thukayum onnaano?')

duo('rzd002', 'angel_round', 'B', 'library', 'നിശ്ചിത ലാഭം\nഉറപ്പ് എന്ന്\nവാഗ്ദാനം', [('A', 'wide', 'അനൂപേ, ഇൻവെസ്റ്ററോട് പറഞ്ഞു: ഇപ്പോൾ തന്നാൽ രണ്ട് വർഷത്തിൽ നിശ്ചിത ലാഭം ഉറപ്പായി തിരിച്ചുതരാം.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് ഇക്വിറ്റി അല്ല. ഉറപ്പുള്ള റിട്ടേൺ വാഗ്ദാനം ചെയ്താൽ അത് മറ്റൊരു തരം ഇടപാടാകും.'), ('A', 'A', 'പിന്നെ ഇക്വിറ്റി എന്താണ്?'), ('V', 'V', 'ഇൻവെസ്റ്റർ കമ്പനിയുടെ ഷെയർ വാങ്ങി നിങ്ങളോടൊപ്പം റിസ്ക് എടുക്കുന്നു. റിട്ടേൺ ഉറപ്പില്ല.'), ('A', 'wide', 'ഉറപ്പുകൾ കൊടുക്കും മുമ്പ് ശരിയായ ഉപദേശം തേടുക.'), ('V', 'wide', 'വാഗ്ദാനം അല്ല, പങ്കാളിത്തം.')],
 'വാഗ്ദാനം അല്ല,\nപങ്കാളിത്തം', CTA_PRESEED, theme='faq',
 cap_ml='ഇക്വിറ്റി ഇൻവെസ്റ്റർക്ക് ഉറപ്പുള്ള റിട്ടേണോ ഉറപ്പുള്ള എക്സിറ്റോ വാഗ്ദാനം ചെയ്യരുത്; അത് മറ്റൊരു തരം ഇടപാടാക്കും, വേറെ രേഖകളും ഉപദേശവും വേണം. ഇൻവെസ്റ്റർ ഷെയർ വാങ്ങി റിസ്ക് പങ്കിടുന്നു. നിങ്ങൾ എന്താണ് വാഗ്ദാനം ചെയ്തത്?',
 cap_en='He promised the investor a fixed profit within two years. Equity investors buy a share and share the risk; promising a fixed return or guaranteed exit turns it into a different kind of deal that needs other paperwork and advice. What have you promised?',
 cap_mg='Equity investor-kku urappulla return-o urappulla exit-o vaagdaanam cheyyaruthu; athu mattoru tharam idapaadaakkum, vere rekhakalum upadeshavum venam. Ningal enthaanu vaagdaanam cheythathu?')

duo('rzd003', 'community_first', 'A', 'rooftop', 'കമ്മ്യൂണിറ്റിയിൽ\nനിന്ന് പണം\nപിരിക്കാമോ?', [('A', 'wide', 'ശ്യാമേ, നമ്മുടെ കമ്മ്യൂണിറ്റിയിൽ ഒരുപാട് പേർ ഉണ്ട്. എല്ലാവരിൽ നിന്നും കുറച്ച് കുറച്ച് പണം വാങ്ങി ഷെയർ കൊടുത്താലോ?'), ('V', 'V', 'ആര്യേ, സൂക്ഷിക്കണം. പ്രൈവറ്റ് കമ്പനിക്ക് ഒരു വർഷം പരമാവധി ഇരുനൂറ് പേർക്ക് മാത്രമേ പ്രൈവറ്റ് പ്ലേസ്മെന്റ് ഓഫർ ചെയ്യാൻ പറ്റൂ.'), ('A', 'A', 'അതിനും നടപടി ഉണ്ടോ?'), ('V', 'V', 'ബോർഡ് തിരഞ്ഞെടുത്ത ആളുകൾ, സ്പെഷ്യൽ റെസല്യൂഷൻ, ഓഫർ ലെറ്റർ. അതിനപ്പുറം പബ്ലിക് ഓഫർ ആകും.'), ('A', 'wide', 'കമ്മ്യൂണിറ്റിയെ ആദ്യം ഉപഭോക്താക്കളാക്കുക. പണം ശരിയായ വഴിയിൽ.'), ('V', 'wide', 'കമ്മ്യൂണിറ്റി കസ്റ്റമർ, ഇൻവെസ്റ്റർ അല്ല.')],
 'കമ്മ്യൂണിറ്റി കസ്റ്റമർ,\nഇൻവെസ്റ്റർ അല്ല', CTA_RAISE, theme='new',
 cap_ml='പ്രൈവറ്റ് പ്ലേസ്മെന്റ് ഓഫർ ഒരു സാമ്പത്തിക വർഷം പരമാവധി 200 പേർക്ക് മാത്രം; ബോർഡ് തിരഞ്ഞെടുക്കണം, സ്പെഷ്യൽ റെസല്യൂഷനും ഓഫർ ലെറ്ററും വേണം. കമ്മ്യൂണിറ്റിയിൽ നിന്ന് പണം പിരിക്കും മുമ്പ് ശരിയായ വഴി അറിയൂ. നിങ്ങൾ ആരിൽ നിന്നാണ് പണം തേടുന്നത്?',
 cap_en="He wanted to collect small amounts from his whole community for shares. A company's private placement offer can go to at most 200 persons in a financial year, chosen by the board, with a special resolution and offer letter; beyond that it becomes a public offer. Who are you raising from?",
 cap_mg='Private placement offer oru financial year paramaavadhi 200 perkku maathram; board thiranjedukkanam, special resolution-um offer letter-um venam. Community-yil ninnu panam pirikkum mumpu shariyaaya vazhi ariyu. Ningal aaril ninnaanu panam thedunnathu?')

