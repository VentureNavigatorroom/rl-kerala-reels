# Co-founder agreements batch 09 (1 Dec, 04:17 run). "What is X?" explainers: leaver / buy-back of unvested shares,
# articles of association (mirror the agreement), non-solicit vs non-compete. Facts only from topics.FACTS_CFA. Never decide the split.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_COFOUNDER, CTA_VESTING = topics.CTA_COFOUNDER, topics.CTA_VESTING

duo("cfd012", "friends_cofounders", "A", "rooftop", "\"ലീവർ ക്ലോസ്?\nപോകുന്നവനെ\nപിടിച്ചു നിർത്താനാണോ?\"", [
 ("A","wide","ശ്യാമേ, കോ-ഫൗണ്ടർ എഗ്രിമെന്റിൽ ലീവർ ക്ലോസ് എന്ന് കണ്ടു. പോകാൻ സമ്മതിക്കില്ലെന്നാണോ?"),
 ("V","V","ആര്യേ, അല്ല. ഒരാൾ ഇടയ്ക്ക് പോയാൽ അയാളുടെ ഷെയറിന് എന്ത് സംഭവിക്കും എന്ന് പറയുന്ന ഭാഗമാണ്."),
 ("A","A","അപ്പോ എല്ലാ ഷെയറും തിരിച്ചെടുക്കുമോ?"),
 ("V","V","സാധാരണ ഇനിയും വെസ്റ്റ് ആകാത്ത, അതായത് സമ്പാദിക്കാത്ത ഷെയർ കമ്പനിക്ക് തിരിച്ചു വാങ്ങാം. ബൈ-ബാക്ക് എന്ന് പറയും."),
 ("A","wide","അപ്പോ ഇത് ആളെ പൂട്ടാനല്ല, കമ്പനിയെ കാക്കാനാ."),
 ("V","wide","പോകാം, പക്ഷേ ചെയ്യാത്ത പണിയുടെ ഷെയർ ഇല്ല.")],
 "പോകാം, ചെയ്യാത്ത\nപണിയുടെ ഷെയർ ഇല്ല", CTA_VESTING, theme="faq",
 cap_ml="ലീവർ ക്ലോസ് എന്നാൽ ഒരു കോ-ഫൗണ്ടർ ഇടയ്ക്ക് പോയാൽ ഷെയറിന് എന്ത് സംഭവിക്കും എന്ന് പറയുന്ന ഭാഗം. സാധാരണ ഇനിയും വെസ്റ്റ് ആകാത്ത ഷെയർ കമ്പനി തിരിച്ചു വാങ്ങും (ബൈ-ബാക്ക്). നിങ്ങളുടെ എഗ്രിമെന്റിൽ ഇതുണ്ടോ?",
 cap_en="A leaver clause says what happens to a co-founder's shares if they leave early. Usually the company can buy back the shares that have not vested yet. Does your agreement have one?",
 cap_mg="Leaver clause ennaal oru co-founder idaykku poyaal share-nu enthu sambhavikkum ennu parayunna bhaagam. Saadhaarana vest aakaatha share company thirichu vaangum (buy-back). Ningalude agreement-il ithundo?")

duo("cfd013", "tech_nontech", "B", "balcony", "\"എഗ്രിമെന്റ്\nഒപ്പിട്ടു. ആർട്ടിക്കിൾസ്\nഎന്തിന് മാറ്റണം?\"", [
 ("A","wide","വിവേകേ, കോ-ഫൗണ്ടർ എഗ്രിമെന്റ് ഒപ്പിട്ടു. ഇനി ആർട്ടിക്കിൾസും മാറ്റണം എന്ന്. അതെന്താ?"),
 ("V","V","അമ്മൂ, ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷൻ എന്നാൽ കമ്പനിയുടെ സ്വന്തം നിയമപുസ്തകം. റജിസ്ട്രേഷനോടൊപ്പം ഫയൽ ചെയ്തത്."),
 ("A","A","എഗ്രിമെന്റ് ഉണ്ടല്ലോ, പോരേ?"),
 ("V","V","ഷെയർ അവകാശങ്ങൾ എഗ്രിമെന്റിലും ഷെയർഹോൾഡേഴ്സ് എഗ്രിമെന്റിലും ആർട്ടിക്കിൾസിലും ഒരുപോലെ വേണം. രണ്ടും തമ്മിൽ ചേരാതിരുന്നാൽ തർക്കം."),
 ("A","wide","അപ്പോ ഒരു വാഗ്ദാനം, മൂന്ന് പേപ്പറിൽ ഒരേ വാക്ക്."),
 ("V","wide","എഗ്രിമെന്റ് പറയുന്നത് ആർട്ടിക്കിൾസും പറയണം.")],
 "എഗ്രിമെന്റ് പറയുന്നത്\nആർട്ടിക്കിൾസും പറയണം", CTA_COFOUNDER, theme="faq",
 cap_ml="ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷൻ എന്നാൽ കമ്പനിയുടെ സ്വന്തം നിയമപുസ്തകം. കോ-ഫൗണ്ടർ എഗ്രിമെന്റിലെ ഷെയർ അവകാശങ്ങൾ ഷെയർഹോൾഡേഴ്സ് എഗ്രിമെന്റിലും ആർട്ടിക്കിൾസിലും ഒരുപോലെ ആയിരിക്കണം. നിങ്ങളുടേത് ചേരുന്നുണ്ടോ?",
 cap_en="The articles of association are the company's own rulebook. The share rights in your co-founder agreement should be mirrored in the shareholders' agreement and the articles. Do yours match?",
 cap_mg="Articles of association ennaal company-yude swantham niyamapusthakam. Co-founder agreement-ile share avakaashangal shareholders agreement-ilum articles-ilum orupole aayirikkanam. Ningaludethu cherunnundo?")

duo("cfd014", "friends_cofounders", "A", "park", "\"പിരിഞ്ഞാൽ\nഅവൻ ഒരിക്കലും\nഈ ബിസിനസ് ചെയ്യരുത്\"", [
 ("A","wide","അനന്തൂ, കോ-ഫൗണ്ടർ പോയാൽ ജീവിതകാലം ഈ ബിസിനസ് ചെയ്യരുതെന്ന് എഗ്രിമെന്റിൽ എഴുതാം."),
 ("V","V","ഗായത്രീ, പോയ ശേഷമുള്ള അത്തരം നോൺ-കോംപീറ്റ് ഇന്ത്യയിൽ സാധാരണ നടപ്പാക്കാൻ പറ്റില്ല."),
 ("A","A","അപ്പോ നമ്മുടെ കസ്റ്റമർമാരെയും സ്റ്റാഫിനെയും കൊണ്ടുപോയാലോ?"),
 ("V","V","അതിനാണ് നോൺ-സോളിസിറ്റ്: നമ്മുടെ ആളുകളെ വിളിച്ചുകൊണ്ടുപോകരുത് എന്ന വ്യവസ്ഥ. രഹസ്യം കാക്കാനുള്ള കോൺഫിഡൻഷ്യാലിറ്റിയും."),
 ("A","wide","അപ്പോ ആളെ കെട്ടാനല്ല, രഹസ്യവും ആളുകളെയും കാക്കാൻ."),
 ("V","wide","ബിസിനസ് തടയാനാവില്ല, രഹസ്യം കാക്കാം.")],
 "ബിസിനസ് തടയാനാവില്ല,\nരഹസ്യം കാക്കാം", CTA_COFOUNDER, theme="faq",
 cap_ml="പിരിഞ്ഞ ശേഷം ഒരിക്കലും അതേ ബിസിനസ് ചെയ്യരുത് എന്ന നോൺ-കോംപീറ്റ് ഇന്ത്യയിൽ സാധാരണ നടപ്പാക്കാനാവില്ല. പക്ഷേ നോൺ-സോളിസിറ്റ് (സ്റ്റാഫിനെയും കസ്റ്റമറെയും വിളിച്ചുകൊണ്ടുപോകരുത്), കോൺഫിഡൻഷ്യാലിറ്റി വ്യവസ്ഥകൾ ചേർക്കാം. പൊതുവായ വിവരം മാത്രം. നിങ്ങളുടെ എഗ്രിമെന്റിൽ ഏതാണ്?",
 cap_en="A post-exit non-compete is generally not enforceable in India. Non-solicit (don't take our staff or customers) and confidentiality clauses can be. General information only. Which does your agreement have?",
 cap_mg="Pirinja shesham orikkalum athe business cheyyaruthu enna non-compete India-yil saadhaarana nadappaakkaanaavilla. Pakshe non-solicit, confidentiality vyavasthakal cherkkaam. Pothuvaaya vivaram maathram. Ningalude agreement-il ethaanu?")
