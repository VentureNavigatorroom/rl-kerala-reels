# nri batch 07 (1 Dec, 08:17 slot): 3D duo reels, curriculum angle 10 (fix-it). Facts only from topics.FACTS_NRI.
# Never promise a loan or subsidy; never say when a subsidy is released; banks decide. Invented names and places.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_PRAVASI, CTA_NORKA = topics.CTA_PRAVASI, topics.CTA_NORKA

# fix-it: shares issued to a cousin abroad, FC-GPR not filed, 30 days long gone
duo('pvd023', 'nri_investing', 'A', 'gulfoffice', 'കസിന് ഷെയർ\nകൊടുത്തിട്ട്\nനാല് മാസം', [
 ('V', 'V', 'ഷഹാനേ, നാട്ടിലെ കമ്പനിയിൽ നീ ഷെയർ വാങ്ങിയിട്ട് നാല് മാസമായി. എഫ്സി-ജിപിആർ ഫയൽ ചെയ്തോ എന്ന് ഓഡിറ്റർ ചോദിക്കുന്നു.'),
 ('A', 'A', 'ആസിഫേ, അതെന്താ?'),
 ('V', 'V', 'വിദേശത്തുള്ളവർക്ക് ഷെയർ കൊടുത്താൽ മുപ്പത് ദിവസത്തിനകം ആർബിഐയെ അറിയിക്കുന്ന ഫോം. നമ്മൾ വൈകി.'),
 ('A', 'A', 'ഇനി ഒളിപ്പിക്കരുത്. ഫെമ അറിയുന്ന ഒരു പ്രൊഫഷണലിനെ ഇപ്പോൾ തന്നെ കാണ്. വൈകിയത് ശരിയാക്കാനുള്ള വഴി അവർ പറയും.'),
 ('V', 'wide', 'അടുത്ത തവണ ഷെയർ കൊടുക്കും മുമ്പ് ചോദിക്കാം.'),
 ('A', 'wide', 'വൈകിയാൽ ഉടനെ.')],
 'വൈകിയാൽ\nഉടനെ ശരിയാക്കൂ', CTA_PRAVASI, theme='faq',
 cap_ml='വിദേശത്തുള്ള ആൾക്ക് ഷെയർ കൊടുത്താൽ 30 ദിവസത്തിനകം എഫ്സി-ജിപിആർ (ആർബിഐയെ അറിയിക്കുന്ന ഫോം) ഫയൽ ചെയ്യണം; ഇത് ഫെമ (വിദേശ നാണയ നിയമം) പ്രകാരമാണ്. വൈകിയെങ്കിൽ ഒളിപ്പിക്കാതെ ഉടനെ ഒരു പ്രൊഫഷണലിനെ കാണൂ. നിങ്ങളുടെ കമ്പനിയിൽ പ്രവാസി ഷെയർഹോൾഡർ ഉണ്ടോ?',
 cap_en='Issue shares to someone abroad and FC-GPR (the RBI filing) is due within 30 days under FEMA (the foreign exchange law). If you missed it, do not hide it: see a professional now. Does your company have a shareholder abroad?',
 cap_mg='Videshathulla aalkku share koduthaal 30 divasathinakam FC-GPR (RBI-ye ariyikkunna form) file cheyyanam; ithu FEMA (videsha naanaya niyamam) prakaaramaanu. Vaikiyenkil olippikkaathe udane oru professional-ine kaanu. Ningalude company-il pravaasi shareholder undo?')

# fix-it: the bank said no to the returnee's loan
duo('pvd024', 'returnee_loan', 'B', 'bank', 'ബാങ്ക് പറഞ്ഞു:\nഇപ്പോൾ\nപറ്റില്ല', [
 ('A', 'wide', 'മനോജേ, ഗൾഫിൽ നിന്ന് വന്ന ബന്ധു ലോണിന് ചെന്നു. ബാങ്ക് പറ്റില്ല എന്ന്. ഇനി ഒരു വഴിയും ഇല്ലെന്നാ അവൻ.'),
 ('V', 'V', 'ശ്രുതീ, കാരണം എഴുതി ചോദിച്ചോ? പ്രോജക്റ്റ് റിപ്പോർട്ട്, രേഖകൾ, സ്വന്തം വിഹിതം, ഇതിൽ എന്താ കുറവ്?'),
 ('A', 'A', 'കാരണം ചോദിച്ചില്ല.'),
 ('V', 'V', 'ആദ്യം കാരണം. കുറവ് ശരിയാക്കി വീണ്ടും നോക്കാം. പക്ഷേ ലോൺ തീരുമാനിക്കുന്നത് ബാങ്ക് തന്നെ, ആർക്കും ഉറപ്പ് തരാൻ പറ്റില്ല.'),
 ('A', 'wide', 'ഇല്ല എന്നത് അവസാന വാക്കല്ല, ഒരു വിവരമാണ്.'),
 ('V', 'wide', 'കാരണം അറിയൂ.')],
 'ആദ്യം\nകാരണം അറിയൂ', CTA_NORKA, theme='faq',
 cap_ml='ബാങ്ക് ലോൺ പറ്റില്ല എന്ന് പറഞ്ഞാൽ ആദ്യം കാരണം ചോദിക്കൂ: പ്രോജക്റ്റ് റിപ്പോർട്ട്, രേഖകൾ, സ്വന്തം വിഹിതം. കുറവ് ശരിയാക്കി വീണ്ടും നോക്കാം. ലോൺ തീരുമാനിക്കുന്നത് ബാങ്ക് ആണ്; ആർക്കും ഉറപ്പ് തരാനാകില്ല. നിങ്ങളോട് ബാങ്ക് കാരണം പറഞ്ഞോ?',
 cap_en="If the bank says no to a loan, first ask why: the project report, documents or your own share. Fix the gap and try again. The bank decides; nobody can promise a loan. Did your bank give a reason?",
 cap_mg='Bank loan pattilla ennu paranjaal aadyam kaaranam chodikku: project report, rekhakal, swantham vihitham. Kuravu shariyaakki veendum nokkaam. Loan theerumaanikkunnathu bank aanu; aarkkum urappu tharaanaakilla. Ningalodu bank kaaranam paranjo?')
