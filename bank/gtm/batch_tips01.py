# gtm tips 01 (29 Nov evening), theme="tip". Facts only from topics.FACTS_GTM.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics

duo('jmt001', 'first_customers', 'A', 'office', 'ആദ്യ കസ്റ്റമറെ\nഒറ്റ വാക്യത്തിൽ', [('A', 'wide', 'രാഹുലേ, എന്റെ കസ്റ്റമറെ എങ്ങനെ ചുരുക്കി പറയും?'), ('V', 'V', 'നേഹ, ഈ വാക്യം പൂരിപ്പിക്ക്: ഞാൻ ഈ ആളുകളുടെ ഈ പ്രശ്നം ഇങ്ങനെ തീർക്കുന്നു.'), ('A', 'A', 'കൊച്ചിയിലെ ജോലിക്കാരായ അമ്മമാർക്ക് വൈകുന്നേരം വീട്ടിൽ ഭക്ഷണം എത്തിക്കുന്നു.'), ('V', 'V', 'ഇപ്പോൾ വ്യക്തം. ഇനി അവർ എവിടെ ഉണ്ട് എന്ന് നോക്കാം.'), ('A', 'wide', 'ഒരു വാക്യം, ഒരു കസ്റ്റമർ.'), ('V', 'wide', 'അതാണ് തുടക്കം.')],
 'ഒരു വാക്യം,\nഒരു കസ്റ്റമർ', topics.CTA_GTM, theme='tip',
 cap_ml='ടിപ്പ്: ആദ്യ കസ്റ്റമറെ ഒറ്റ വാക്യത്തിൽ എഴുതൂ: "ഞാൻ ഈ ആളുകളുടെ ഈ പ്രശ്നം ഇങ്ങനെ തീർക്കുന്നു." വാക്യം വ്യക്തമാണെങ്കിൽ ചാനലും മെസ്സേജും എളുപ്പം. നിങ്ങളുടെ വാക്യം എന്താണ്?',
 cap_en="Tip: write your first customer in one sentence: 'I solve this problem for these people, this way.' Once that's clear, the channel and the message get easier. What's your sentence?",
 cap_mg='Tip: aadya customer-e otta vaakyathil ezhuthu: "Njan ee aalukalude ee prashnam ingane theerkkunnu." Vaakyam vyakthamaanenkil channel-um message-um eluppam. Ningalude vaakyam enthaanu?')

duo('jmt002', 'distributor_route', 'B', 'metro', 'MRP ഇടും മുമ്പ്\nമാർജിൻ\nകണക്കാക്കൂ', [('A', 'wide', 'കിരണേ, MRP എങ്ങനെ തീരുമാനിക്കും?'), ('V', 'V', 'അഞ്ജലീ, കടയിലൂടെ വിൽക്കുകയാണെങ്കിൽ കടയ്ക്കും ഡിസ്ട്രിബ്യൂട്ടർക്കും അവരുടെ മാർജിൻ വേണം.'), ('A', 'A', 'അപ്പോൾ എനിക്കോ?'), ('V', 'V', 'MRP-യിൽ നിന്ന് അവരുടെ മാർജിനും ചെലവും കുറച്ചാൽ ബാക്കിയാണ് നിന്റേത്. അത് പോരെങ്കിൽ MRP-യോ ചാനലോ മാറ്റണം.'), ('A', 'wide', 'ആദ്യം കണക്ക്, പിന്നെ MRP.'), ('V', 'wide', 'അതെ.')],
 'ആദ്യം കണക്ക്,\nപിന്നെ MRP', topics.CTA_GTM, theme='tip',
 cap_ml='ടിപ്പ്: കടകളിലൂടെ വിൽക്കുമ്പോൾ കടയ്ക്കും ഡിസ്ട്രിബ്യൂട്ടർക്കും മാർജിൻ വേണം. MRP-യിൽ നിന്ന് അവരുടെ മാർജിനും നിങ്ങളുടെ ചെലവും കുറച്ച് ബാക്കി നോക്കൂ. പോരെങ്കിൽ MRP-യോ ചാനലോ മാറ്റൂ. നിങ്ങൾ ഇത് കണക്കാക്കിയോ?',
 cap_en="Tip: selling through shops means the shop and the distributor each need a margin. Take their margins and your costs away from the MRP and see what's left; if it isn't enough, change the MRP or the channel. Have you done this sum?",
 cap_mg='Tip: kadakaliloode vilkkumpol kadaykkum distributor-kkum margin venam. MRP-yil ninnu avarude margin-um ningalude chelavum kurachu baakki nokku. Porenkil MRP-yo channel-o maattu. Ningal ithu kanakkaakkiyo?')

duo('jmt003', 'local_shop_gtm', 'A', 'office', 'ഗൂഗിളിൽ\nനിങ്ങളുടെ കട\nഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈലിൽ എന്താ വേണ്ടത്?'), ('V', 'V', 'നേഹ, ശരിയായ പേര്, സ്ഥലം, ഫോൺ, സമയം, യഥാർത്ഥ ഫോട്ടോകൾ.'), ('A', 'A', 'റിവ്യൂവോ?'), ('V', 'V', 'സന്തോഷമുള്ള കസ്റ്റമർമാരോട് ചോദിക്കാം. എല്ലാ റിവ്യൂവിനും മാന്യമായി മറുപടി കൊടുക്കൂ.'), ('A', 'wide', 'ആളുകൾ തിരയുമ്പോൾ കാണണം.'), ('V', 'wide', 'അതാണ് ആദ്യ പടി.')],
 'തിരയുമ്പോൾ\nകാണണം', topics.CTA_GTM, theme='tip',
 cap_ml='ടിപ്പ്: നാട്ടിലെ കടയ്ക്കും സർവീസിനും ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ: ശരിയായ പേര്, സ്ഥലം, ഫോൺ, സമയം, യഥാർത്ഥ ഫോട്ടോ. സന്തോഷമുള്ള കസ്റ്റമർമാരോട് റിവ്യൂ ചോദിക്കൂ, എല്ലാറ്റിനും മറുപടി കൊടുക്കൂ. നിങ്ങളുടെ പ്രൊഫൈൽ റെഡിയാണോ?',
 cap_en='Tip: a local shop or service needs a Google Business Profile with the right name, location, phone, hours and real photos. Ask happy customers for reviews and reply to every one. Is your profile ready?',
 cap_mg='Tip: naattile kadaykkum service-inum Google Business Profile: shariyaaya peru, sthalam, phone, samayam, real photo. Santhoshamulla customers-inodu review chodikku, ellaattinum marupadi kodukku. Ningalude profile ready aano?')

duo('jmt004', 'b2b_service_gtm', 'B', 'metro', 'കസ്റ്റമറുടെ\nചോദ്യങ്ങൾ\nഎഴുതി വെക്കൂ', [('A', 'wide', 'കിരണേ, ഓരോ കോളിലും കസ്റ്റമർ ഒരേ സംശയങ്ങൾ ചോദിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, അത് എഴുതി വെക്കുന്നുണ്ടോ?'), ('A', 'A', 'ഇല്ല.'), ('V', 'V', 'എല്ലാ ചോദ്യവും മടിയും എഴുതൂ. അതിനുള്ള ഉത്തരങ്ങൾ ചേർത്താൽ നിന്റെ സെയിൽസ് സ്ക്രിപ്റ്റ് റെഡി.'), ('A', 'wide', 'പിന്നെ ആര് വിറ്റാലും ഒരേ ഉത്തരം.'), ('V', 'wide', 'അതെ.')],
 'ചോദ്യങ്ങളാണ്\nസ്ക്രിപ്റ്റ്', topics.CTA_FIRSTSALE, theme='tip',
 cap_ml='ടിപ്പ്: ആദ്യ സെയിൽസ് കോളുകളിൽ കസ്റ്റമർ ചോദിക്കുന്ന എല്ലാ ചോദ്യവും മടിയും എഴുതി വെക്കൂ. അവയുടെ ഉത്തരങ്ങൾ ചേർത്താൽ സെയിൽസ് സ്ക്രിപ്റ്റ് റെഡി; പിന്നെ ടീമിനും അത് ഉപയോഗിക്കാം. നിങ്ങൾ ഇത് എഴുതി വെക്കുന്നുണ്ടോ?',
 cap_en='Tip: on your first sales calls, write down every question and doubt customers raise. Add your answers and you have a sales script your team can use later. Are you writing them down?',
 cap_mg='Tip: aadya sales call-ukalil customer chodikkunna ella chodyavum madiyum ezhuthi vekku. Avayude utharangal cherthaal sales script ready; pinne team-inum athu upayogikkaam. Ningal ithu ezhuthi vekkunnundo?')
